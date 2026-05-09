import * as functions from 'firebase-functions';
import * as admin from 'firebase-admin';
import * as bcrypt from 'bcrypt';

admin.initializeApp();

const db = admin.database();

// ============================================================
// Types
// ============================================================

interface CaptureValidation {
  valid: boolean;
  message: string;
}

interface TortureSession {
  gameId: string;
  cossackId: string;
  robberId: string;
  letterIndex: number;
  correctLetter: string;
  createdAt: number;
  robberAnswer: string | null;
  isCorrect: boolean | null;
}

interface GameData {
  passwordHash?: string;
  status?: string;
  winner?: string;
  wordLength?: number;
  attempts?: number;
  attemptsRemaining?: number;
  timeLimit?: number;       // unix ms when game expires
  startTime?: number;
  cossacks?: string[];
  robbers?: string[];
  robberWord?: string;      // robber's chosen password word
}

interface Location {
  lat: number;
  lng: number;
  timestamp: number;
}

const CAPTURE_RADII = {
  walk: 15,   // meters
  bike: 30,
};

const MAX_TORTURE_ATTEMPTS = 3;

// ============================================================
// Helper: distance between two coordinates (Haversine)
// ============================================================

function haversineDistance(
  lat1: number, lng1: number,
  lat2: number, lng2: number
): number {
  const R = 6371000; // Earth radius in meters
  const toRad = (deg: number) => (deg * Math.PI) / 180;
  const dLat = toRad(lat2 - lat1);
  const dLng = toRad(lng2 - lng1);
  const a =
    Math.sin(dLat / 2) ** 2 +
    Math.cos(toRad(lat1)) * Math.cos(toRad(lat2)) * Math.sin(dLng / 2) ** 2;
  return R * 2 * Math.atan2(Math.sqrt(a), Math.sqrt(1 - a));
}

// ============================================================
// verifyPassword — казак угадывает пароль разбойников
// ============================================================

export const verifyPassword = functions.https.onCall(async (data, context) => {
  const { gameId, guess } = data;
  if (!context.auth) {
    throw new functions.https.HttpsError('unauthenticated', 'Must be logged in');
  }
  if (!gameId || typeof guess !== 'string') {
    throw new functions.https.HttpsError('invalid-argument', 'gameId and guess required');
  }

  const gameRef = db.ref(`games/${gameId}`);
  const snapshot = await gameRef.once('value');
  const game: GameData = snapshot.val();

  if (!game) {
    throw new functions.https.HttpsError('not-found', 'Game not found');
  }
  if (game.status !== 'PLAYING') {
    return { correct: false, attemptsRemaining: 0 };
  }

  // Read protected passwordHash (not readable by clients)
  const passwordHash = game.passwordHash;
  if (!passwordHash) {
    throw new functions.https.HttpsError('failed-precondition', 'No password set');
  }

  // Compare guess against hash
  const correct = await bcrypt.compare(guess.toUpperCase(), passwordHash);

  // Decrement attempts
  const attemptsRemaining = (game.attemptsRemaining ?? game.attempts ?? 10) - 1;
  const updates: Record<string, any> = {
    attemptsRemaining,
  };

  if (correct) {
    updates.status = 'FINISHED';
    updates.winner = 'COSSACKS';
  }

  await gameRef.update(updates);

  // If correct, also trigger cleanup
  if (correct) {
    await copyToReplay(gameId);
  }

  return { correct, attemptsRemaining };
});

// ============================================================
// startTorture — казак начинает «пытку» пленного разбойника
// ============================================================

export const startTorture = functions.https.onCall(async (data, context) => {
  const { gameId, cossackId, robberId, letterIndex } = data;
  if (!context.auth) {
    throw new functions.https.HttpsError('unauthenticated', 'Must be logged in');
  }
  if (!gameId || !cossackId || !robberId || letterIndex === undefined) {
    throw new functions.https.HttpsError('invalid-argument', 'Missing required fields');
  }

  // Verify game exists and is PLAYING
  const gameSnap = await db.ref(`games/${gameId}`).once('value');
  const game: GameData = gameSnap.val();
  if (!game || game.status !== 'PLAYING') {
    throw new functions.https.HttpsError('failed-precondition', 'Game is not active');
  }

  // Check torture limit for this robber in this game
  const tortureRef = db.ref(`torture/${gameId}`);
  const tortureSnap = await tortureRef.once('value');
  const existingSessions: Record<string, TortureSession> = tortureSnap.val() ?? {};

  const robberSessions = Object.values(existingSessions).filter(
    (s) => s.robberId === robberId && s.cossackId === cossackId
  );
  if (robberSessions.length >= MAX_TORTURE_ATTEMPTS) {
    throw new functions.https.HttpsError(
      'failed-precondition',
      `Torture limit reached for this robber (max ${MAX_TORTURE_ATTEMPTS})`
    );
  }

  // Read the robber's password word to get the correct letter
  const robberWord = game.robberWord;
  if (!robberWord || letterIndex < 0 || letterIndex >= robberWord.length) {
    throw new functions.https.HttpsError(
      'invalid-argument',
      'Invalid letterIndex for this game'
    );
  }

  const correctLetter = robberWord[letterIndex].toUpperCase();

  // Create the torture session
  const sessionRef = tortureRef.push();
  const sessionId = sessionRef.key!;
  const session: TortureSession = {
    gameId,
    cossackId,
    robberId,
    letterIndex,
    correctLetter,    // hidden from cossacks by security rules
    createdAt: Date.now(),
    robberAnswer: null,
    isCorrect: null,
  };

  await sessionRef.set(session);

  return { sessionId, letterIndex };
});

// ============================================================
// answerTorture — разбойник отвечает на пытку
// ============================================================

export const answerTorture = functions.https.onCall(async (data, context) => {
  const { gameId, sessionId, robberAnswer } = data;
  if (!context.auth) {
    throw new functions.https.HttpsError('unauthenticated', 'Must be logged in');
  }
  if (!gameId || !sessionId || typeof robberAnswer !== 'string') {
    throw new functions.https.HttpsError('invalid-argument', 'Missing required fields');
  }

  const sessionRef = db.ref(`torture/${gameId}/${sessionId}`);
  const snap = await sessionRef.once('value');
  const session: TortureSession = snap.val();

  if (!session) {
    throw new functions.https.HttpsError('not-found', 'Torture session not found');
  }

  // Only the robber (the prisoner) can answer
  if (context.auth.uid !== session.robberId) {
    throw new functions.https.HttpsError(
      'permission-denied',
      'Only the prisoner can answer the torture'
    );
  }

  if (session.robberAnswer !== null) {
    throw new functions.https.HttpsError(
      'failed-precondition',
      'Torture already answered'
    );
  }

  const isCorrect = robberAnswer.toUpperCase() === session.correctLetter.toUpperCase();

  // Write: robberAnswer is visible to cossacks (realtime),
  //        isCorrect is written but hidden by security rules
  await sessionRef.update({
    robberAnswer,
    isCorrect,
  });

  return { answered: true };
});

// ============================================================
// validateCapture — античит: проверка дистанции между игроками
// ============================================================

export const validateCapture = functions.https.onCall(async (data, context) => {
  const { gameId, cossackId, robberId } = data;
  if (!context.auth) {
    throw new functions.https.HttpsError('unauthenticated', 'Must be logged in');
  }
  if (!gameId || !cossackId || !robberId) {
    throw new functions.https.HttpsError('invalid-argument', 'Missing required fields');
  }

  // Read latest locations for both players
  const locationsRef = db.ref(`locations/${gameId}`);
  const locSnap = await locationsRef.once('value');
  const locations: Record<string, Location> = locSnap.val() ?? {};

  const cossackLoc = locations[cossackId];
  const robberLoc = locations[robberId];

  if (!cossackLoc || !robberLoc) {
    return {
      valid: false,
      message: 'Location data missing for one or both players — capture denied',
    } as CaptureValidation;
  }

  const distance = haversineDistance(
    cossackLoc.lat, cossackLoc.lng,
    robberLoc.lat, robberLoc.lng
  );

  // Determine allowed radius: default to walk (15m), bike maybe 30m
  const gameSnap = await db.ref(`games/${gameId}/transportMode`).once('value');
  const transportMode: string | null = gameSnap.val();
  const maxDistance = transportMode === 'bike' ? CAPTURE_RADII.bike : CAPTURE_RADII.walk;

  if (distance > maxDistance) {
    return {
      valid: false,
      message: `Players too far apart (${Math.round(distance)}m, max ${maxDistance}m) — capture denied`,
    } as CaptureValidation;
  }

  // Capture validated — trigger the actual capture logic
  // (Mark the robber as captured)
  await db.ref(`games/${gameId}/captured/${robberId}`).set({
    capturedBy: cossackId,
    capturedAt: Date.now(),
  });

  return {
    valid: true,
    message: 'Capture validated',
  } as CaptureValidation;
});

// ============================================================
// gameTimeout — проверяет игры с истёкшим таймером
// ============================================================

export const gameTimeout = functions.pubsub
  .schedule('* * * * *')
  .onRun(async () => {
    const now = Date.now();

    const gamesSnap = await db
      .ref('games')
      .orderByChild('status')
      .equalTo('PLAYING')
      .once('value');

    const games: Record<string, GameData> = gamesSnap.val() ?? {};

    const updates: Record<string, any> = {};
    let timedOut = 0;

    for (const [gameId, game] of Object.entries(games)) {
      if (game.timeLimit && now >= game.timeLimit) {
        updates[`${gameId}/status`] = 'FINISHED';
        updates[`${gameId}/winner`] = 'ROBBERS';
        timedOut++;
      }
    }

    if (timedOut > 0) {
      await db.ref('games').update(updates);
      // Cleanup timed-out games
      for (const gameId of Object.keys(games)) {
        const game = games[gameId];
        if (game.timeLimit && now >= game.timeLimit) {
          await copyToReplay(gameId);
        }
      }
    }

    functions.logger.info(`Game timeout check: ${timedOut} game(s) timed out`);
  });

// ============================================================
// cleanupGame — финальная уборка после завершения игры
// ============================================================

export const cleanupGame = functions.https.onCall(async (data, context) => {
  const { gameId } = data;
  if (!context.auth) {
    throw new functions.https.HttpsError('unauthenticated', 'Must be logged in');
  }
  if (!gameId) {
    throw new functions.https.HttpsError('invalid-argument', 'gameId required');
  }

  const gameSnap = await db.ref(`games/${gameId}`).once('value');
  const game: GameData = gameSnap.val();

  if (!game || game.status !== 'FINISHED') {
    throw new functions.https.HttpsError('failed-precondition', 'Game is not finished');
  }

  await copyToReplay(gameId);

  // Clean up transient data
  const cleanups = [
    db.ref(`locations/${gameId}`).remove(),
    db.ref(`arrows/${gameId}`).remove(),
    db.ref(`torture/${gameId}`).remove(),
  ];

  await Promise.all(cleanups);

  return { cleaned: true };
});

// ============================================================
// Helper: copy game data to replay (preserve history)
// ============================================================

async function copyToReplay(gameId: string): Promise<void> {
  const gameSnap = await db.ref(`games/${gameId}`).once('value');
  const game = gameSnap.val();
  if (!game) return;

  // Copy to replay, stripping sensitive fields
  const replayData = {
    ...game,
  };
  // Strip password hash from replay
  delete replayData.passwordHash;
  delete replayData.robberWord;

  // Also copy captures, torture sessions for the replay
  const [capturesSnap, tortureSnap] = await Promise.all([
    db.ref(`games/${gameId}/captured`).once('value'),
    db.ref(`torture/${gameId}`).once('value'),
  ]);

  const replayRef = db.ref(`replay/${gameId}`);
  const existingReplay = (await replayRef.once('value')).val();

  if (existingReplay) {
    // Replay already exists — update but don't overwrite
    return;
  }

  await replayRef.set({
    ...replayData,
    captures: capturesSnap.val() ?? {},
    torture: tortureSnap.val() ?? {},
    endedAt: Date.now(),
  });
}
