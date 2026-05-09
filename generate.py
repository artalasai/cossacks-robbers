#!/usr/bin/env python3
"""Generate ALL Kotlin source files for cossacks-robbers from one specification."""
import os

BASE = r"C:\home\node\.openclaw\workspace\projects\cossacks-robbers\app\src\main\java\com\cossacks\game"
PKG = "com.cossacks.game"

def write(path, content):
    full = os.path.join(BASE, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content.strip() + "\n")
    print(f"  OK {path}")

# ============================================================
# ENUMS
# ============================================================
ENUMS = """package com.cossacks.game.domain.model

enum class Team { COSSACKS, ROBBERS, SPECTATOR }
enum class GameStatus { CREATED, IN_PROGRESS, FINISHED, CANCELLED }
enum class GameMode { STANDARD, CAPTURE_THE_FLAG }
enum class CaptureStatus { INITIATED, CONFIRMED, ESCAPED }
enum class TortureStatus { ACTIVE, COMPLETED, FAILED }
enum class PlayerStatus { ALIVE, CAPTURED, ESCAPED }
"""
write("domain/model/Enums.kt", ENUMS)

# ============================================================
# DOMAIN MODELS
# ============================================================
MODELS = {
    "GameSettings.kt": """package com.cossacks.game.domain.model

data class GameSettings(
    val mode: GameMode = GameMode.STANDARD,
    val maxPlayers: Int = 10,
    val captureRadiusMeters: Double = 50.0,
    val gameDurationMinutes: Int = 60,
    val teamAssignment: Boolean = true
)
""",
    "Game.kt": """package com.cossacks.game.domain.model

data class Game(
    val id: String,
    val name: String,
    val code: String,
    val status: GameStatus = GameStatus.CREATED,
    val mode: GameMode = GameMode.STANDARD,
    val maxPlayers: Int = 10,
    val captureRadiusMeters: Double = 50.0,
    val gameDurationMinutes: Int = 60,
    val teamAssignment: Boolean = true,
    val hostId: String = "",
    val teamCossacks: List<String> = emptyList(),
    val teamRobbers: List<String> = emptyList(),
    val createdAt: Long = 0L,
    val updatedAt: Long = 0L
)
""",
    "Player.kt": """package com.cossacks.game.domain.model

data class Player(
    val id: String,
    val name: String,
    val team: Team = Team.SPECTATOR,
    val status: PlayerStatus = PlayerStatus.ALIVE,
    val isAlive: Boolean = true,
    val isCaptured: Boolean = false,
    val capturedBy: String = "",
    val gameId: String = "",
    val lat: Double = 0.0,
    val lng: Double = 0.0,
    val accuracy: Float = 0f,
    val lastUpdated: Long = 0L,
    val joinedAt: Long = 0L
)
""",
    "PlayerLocation.kt": """package com.cossacks.game.domain.model

data class PlayerLocation(
    val id: String,
    val gameId: String,
    val playerId: String,
    val lat: Double,
    val lng: Double,
    val accuracy: Float = 0f,
    val timestamp: Long = 0L
)
""",
    "Capture.kt": """package com.cossacks.game.domain.model

data class Capture(
    val id: String,
    val gameId: String,
    val captorId: String,
    val targetId: String,
    val status: CaptureStatus = CaptureStatus.INITIATED,
    val timestamp: Long = 0L
)
""",
    "Arrow.kt": """package com.cossacks.game.domain.model

data class Arrow(
    val id: String,
    val gameId: String,
    val playerId: String,
    val lat: Double,
    val lng: Double,
    val bearing: Float = 0f,
    val isFake: Boolean = false,
    val createdAt: Long = 0L,
    val expiresAt: Long = 0L
)
""",
    "TortureSession.kt": """package com.cossacks.game.domain.model

data class TortureSession(
    val id: String,
    val gameId: String,
    val robberId: String,
    val targetLetter: Char = '?',
    val currentState: String = "",
    val attempts: Int = 0,
    val maxAttempts: Int = 6,
    val status: TortureStatus = TortureStatus.ACTIVE
)
""",
    "Password.kt": """package com.cossacks.game.domain.model

data class Password(
    val id: String,
    val gameId: String,
    val playerId: String,
    val password: String = "",
    val createdAt: Long = 0L
)
""",
}
for fname, body in MODELS.items():
    write(f"domain/model/{fname}", body)

# ============================================================
# REPOSITORY INTERFACES
# ============================================================
REPOS = {
    "GameRepository.kt": """package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.model.GameSettings
import com.cossacks.game.domain.model.GameStatus
import kotlinx.coroutines.flow.Flow

interface GameRepository {
    suspend fun createGame(hostId: String, name: String, settings: GameSettings): Game
    suspend fun joinGame(gameCode: String, playerId: String): Game?
    suspend fun leaveGame(gameId: String, playerId: String)
    suspend fun getGame(gameId: String): Game?
    fun observeGame(gameId: String): Flow<Game?>
    suspend fun getGameByLobbyCode(code: String): Game?
    suspend fun updateGameStatus(gameId: String, status: GameStatus)
}
""",
    "PlayerRepository.kt": """package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Player
import com.cossacks.game.domain.model.Team
import kotlinx.coroutines.flow.Flow

interface PlayerRepository {
    suspend fun registerPlayer(name: String): Player
    suspend fun getPlayer(playerId: String): Player?
    fun observePlayers(gameId: String): Flow<List<Player>>
    suspend fun updatePlayerTeam(gameId: String, playerId: String, team: Team)
    suspend fun setPlayerReady(gameId: String, playerId: String, ready: Boolean)
    suspend fun removePlayer(gameId: String, playerId: String)
}
""",
    "LocationRepository.kt": """package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.PlayerLocation
import kotlinx.coroutines.flow.Flow

interface LocationRepository {
    suspend fun startTracking(gameId: String, playerId: String)
    suspend fun stopTracking()
    suspend fun updateLocation(gameId: String, playerId: String, lat: Double, lng: Double, accuracy: Float)
    fun observeNearbyPlayers(gameId: String, lat: Double, lng: Double, radiusMeters: Double): Flow<List<PlayerLocation>>
    suspend fun sendLocation(location: PlayerLocation)
}
""",
    "CaptureRepository.kt": """package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Capture
import com.cossacks.game.domain.model.CaptureStatus
import kotlinx.coroutines.flow.Flow

interface CaptureRepository {
    suspend fun initiateCapture(gameId: String, captorId: String, targetId: String): Capture
    suspend fun confirmCapture(captureId: String)
    suspend fun escapeCapture(captureId: String)
    fun observeCaptures(gameId: String): Flow<List<Capture>>
}
""",
    "ArrowRepository.kt": """package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Arrow
import kotlinx.coroutines.flow.Flow

interface ArrowRepository {
    suspend fun placeArrow(gameId: String, playerId: String, lat: Double, lng: Double, bearing: Float, isFake: Boolean): Arrow
    fun observeArrows(gameId: String): Flow<List<Arrow>>
    suspend fun clearArrows(gameId: String)
}
""",
    "TortureRepository.kt": """package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.TortureSession
import com.cossacks.game.domain.model.TortureStatus
import kotlinx.coroutines.flow.Flow

interface TortureRepository {
    suspend fun startTorture(gameId: String, robberId: String, letterIndex: Int): TortureSession
    suspend fun answerTorture(gameId: String, tortureId: String, letter: String): TortureSession
    fun observePlayerTorture(gameId: String, playerId: String): Flow<TortureSession?>
}
""",
    "PasswordRepository.kt": """package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Password

interface PasswordRepository {
    suspend fun setPassword(gameId: String, playerId: String, password: String): Password
    suspend fun getPassword(gameId: String, playerId: String): Password?
    suspend fun verifyPassword(gameId: String, playerId: String, password: String): Boolean
}
""",
}
for fname, body in REPOS.items():
    write(f"domain/repository/{fname}", body)

# ============================================================
# DATA SOURCES
# ============================================================
DATASOURCES = {
    "FirebaseAuthDataSource.kt": """package com.cossacks.game.data.auth

import com.google.firebase.auth.FirebaseAuth
import com.google.firebase.auth.FirebaseUser
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class FirebaseAuthDataSource @Inject constructor(
    private val firebaseAuth: FirebaseAuth
) {
    fun getCurrentUser(): FirebaseUser? = firebaseAuth.currentUser

    suspend fun signInAnonymously(): FirebaseUser? {
        val result = firebaseAuth.signInAnonymously().await()
        return result.user
    }

    fun isSignedIn(): Boolean = firebaseAuth.currentUser != null
}
""",
    "LocationDataSource.kt": """package com.cossacks.game.data.location

import android.content.Context
import com.google.android.gms.location.FusedLocationProviderClient
import com.google.android.gms.location.Priority
import dagger.hilt.android.qualifiers.ApplicationContext
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class LocationDataSource @Inject constructor(
    private val fusedLocationClient: FusedLocationProviderClient,
    @ApplicationContext private val context: Context
) {
    suspend fun getCurrentLocation(): android.location.Location? {
        val task = fusedLocationClient.getCurrentLocation(Priority.PRIORITY_HIGH_ACCURACY, null)
        return kotlinx.coroutines.tasks.await(task)
    }
}
""",
    "FirebaseDbDataSource.kt": """package com.cossacks.game.data.db

import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.database.DataSnapshot
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.getValue
import kotlinx.coroutines.channels.awaitClose
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.callbackFlow
import kotlinx.coroutines.tasks.await
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class FirebaseDbDataSource @Inject constructor(
    private val database: FirebaseDatabase
) {
    fun ref(path: String): DatabaseReference = database.getReference(path)

    suspend fun <T> setValue(path: String, value: T) {
        ref(path).setValue(value).await()
    }

    suspend fun <T> pushValue(path: String, value: T): String {
        val pushRef = ref(path).push()
        pushRef.setValue(value).await()
        return pushRef.key ?: ""
    }

    suspend fun removeValue(path: String) {
        ref(path).removeValue().await()
    }

    suspend fun <T> getValue(path: String, clazz: Class<T>): T? {
        val snapshot = ref(path).get().await()
        return snapshot.getValue(clazz)
    }

    fun <T> observeList(path: String, clazz: Class<T>): Flow<List<T>> = callbackFlow {
        val listener = ref(path).addValueEventListener(object : com.google.firebase.database.ValueEventListener {
            override fun onDataChange(snapshot: DataSnapshot) {
                val items = snapshot.children.mapNotNull { it.getValue(clazz) }
                trySend(items)
            }
            override fun onCancelled(error: com.google.firebase.database.DatabaseError) {
                close(error.toException())
            }
        })
        awaitClose { ref(path).removeEventListener(listener) }
    }
}
""",
    "FirebaseFunctionDataSource.kt": """package com.cossacks.game.data.cloud

import com.google.firebase.functions.FirebaseFunctions
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class FirebaseFunctionDataSource @Inject constructor(
    private val functions: FirebaseFunctions
) {
    suspend fun call(name: String, data: Map<String, Any?>): Map<String, Any?>? {
        val result = functions.getHttpsCallable(name).call(data).await()
        return result.data as? Map<String, Any?>
    }
}
""",
}
# Map source file names to their data layer subdirectory
DATASOURCE_DIRS = {
    "FirebaseAuthDataSource.kt": "auth",
    "FirebaseDbDataSource.kt": "db",
    "FirebaseFunctionDataSource.kt": "cloud",
    "LocationDataSource.kt": "location",
}
for fname, dirname in DATASOURCE_DIRS.items():
    body = DATASOURCES[fname]
    write(f"data/{dirname}/{fname}", body)

# ============================================================
# DB MODELS (Firebase-compatible data classes)
# ============================================================
DB_MODELS = {
    "DbGame.kt": """package com.cossacks.game.data.db

data class DbGame(
    val id: String = "",
    val name: String = "",
    val code: String = "",
    val status: String = "CREATED",
    val mode: String = "STANDARD",
    val maxPlayers: Int = 10,
    val captureRadiusMeters: Double = 50.0,
    val gameDurationMinutes: Int = 60,
    val teamAssignment: Boolean = true,
    val hostId: String = "",
    val teamCossacks: List<String> = emptyList(),
    val teamRobbers: List<String> = emptyList(),
    val createdAt: Long = 0L,
    val updatedAt: Long = 0L
)
""",
    "DbPlayer.kt": """package com.cossacks.game.data.db

data class DbPlayer(
    val id: String = "",
    val name: String = "",
    val team: String = "SPECTATOR",
    val status: String = "ALIVE",
    val isAlive: Boolean = true,
    val isCaptured: Boolean = false,
    val capturedBy: String = "",
    val gameId: String = "",
    val lat: Double = 0.0,
    val lng: Double = 0.0,
    val accuracy: Float = 0f,
    val lastUpdated: Long = 0L,
    val joinedAt: Long = 0L
)
""",
    "DbLocation.kt": """package com.cossacks.game.data.db

data class DbLocation(
    val id: String = "",
    val gameId: String = "",
    val playerId: String = "",
    val lat: Double = 0.0,
    val lng: Double = 0.0,
    val accuracy: Float = 0f,
    val timestamp: Long = 0L
)
""",
    "DbCapture.kt": """package com.cossacks.game.data.db

data class DbCapture(
    val id: String = "",
    val gameId: String = "",
    val captorId: String = "",
    val targetId: String = "",
    val status: String = "INITIATED",
    val timestamp: Long = 0L
)
""",
    "DbArrow.kt": """package com.cossacks.game.data.db

data class DbArrow(
    val id: String = "",
    val gameId: String = "",
    val playerId: String = "",
    val lat: Double = 0.0,
    val lng: Double = 0.0,
    val bearing: Float = 0f,
    val isFake: Boolean = false,
    val createdAt: Long = 0L,
    val expiresAt: Long = 0L
)
""",
    "DbTorture.kt": """package com.cossacks.game.data.db

data class DbTorture(
    val id: String = "",
    val gameId: String = "",
    val robberId: String = "",
    val targetLetter: String = "",
    val currentState: String = "",
    val attempts: Int = 0,
    val maxAttempts: Int = 6,
    val status: String = "ACTIVE"
)
""",
    "DbPassword.kt": """package com.cossacks.game.data.db

data class DbPassword(
    val id: String = "",
    val gameId: String = "",
    val playerId: String = "",
    val password: String = "",
    val createdAt: Long = 0L
)
""",
}
for fname, body in DB_MODELS.items():
    write(f"data/db/{fname}", body)

# ============================================================
# DATA MAPPERS
# ============================================================
write("data/db/DbMapper.kt", """package com.cossacks.game.data.db

import com.cossacks.game.domain.model.*

object DbMapper {

    // Game
    fun DbGame.toDomain(): Game = Game(
        id = id, name = name, code = code,
        status = try { GameStatus.valueOf(status) } catch (_: Exception) { GameStatus.CREATED },
        mode = try { GameMode.valueOf(mode) } catch (_: Exception) { GameMode.STANDARD },
        maxPlayers = maxPlayers, captureRadiusMeters = captureRadiusMeters,
        gameDurationMinutes = gameDurationMinutes, teamAssignment = teamAssignment,
        hostId = hostId, teamCossacks = teamCossacks, teamRobbers = teamRobbers,
        createdAt = createdAt, updatedAt = updatedAt
    )

    fun Game.toDb(): DbGame = DbGame(
        id = id, name = name, code = code,
        status = status.name, mode = mode.name,
        maxPlayers = maxPlayers, captureRadiusMeters = captureRadiusMeters,
        gameDurationMinutes = gameDurationMinutes, teamAssignment = teamAssignment,
        hostId = hostId, teamCossacks = teamCossacks, teamRobbers = teamRobbers,
        createdAt = createdAt, updatedAt = updatedAt
    )

    // Player
    fun DbPlayer.toDomain(): Player = Player(
        id = id, name = name,
        team = try { Team.valueOf(team) } catch (_: Exception) { Team.SPECTATOR },
        status = try { PlayerStatus.valueOf(status) } catch (_: Exception) { PlayerStatus.ALIVE },
        isAlive = isAlive, isCaptured = isCaptured, capturedBy = capturedBy,
        gameId = gameId, lat = lat, lng = lng, accuracy = accuracy,
        lastUpdated = lastUpdated, joinedAt = joinedAt
    )

    fun Player.toDb(): DbPlayer = DbPlayer(
        id = id, name = name, team = team.name, status = status.name,
        isAlive = isAlive, isCaptured = isCaptured, capturedBy = capturedBy,
        gameId = gameId, lat = lat, lng = lng, accuracy = accuracy,
        lastUpdated = lastUpdated, joinedAt = joinedAt
    )

    // Location
    fun DbLocation.toDomain(): PlayerLocation = PlayerLocation(
        id = id, gameId = gameId, playerId = playerId,
        lat = lat, lng = lng, accuracy = accuracy, timestamp = timestamp
    )

    fun PlayerLocation.toDb(): DbLocation = DbLocation(
        id = id, gameId = gameId, playerId = playerId,
        lat = lat, lng = lng, accuracy = accuracy, timestamp = timestamp
    )

    // Capture
    fun DbCapture.toDomain(): Capture = Capture(
        id = id, gameId = gameId, captorId = captorId, targetId = targetId,
        status = try { CaptureStatus.valueOf(status) } catch (_: Exception) { CaptureStatus.INITIATED },
        timestamp = timestamp
    )

    fun Capture.toDb(): DbCapture = DbCapture(
        id = id, gameId = gameId, captorId = captorId, targetId = targetId,
        status = status.name, timestamp = timestamp
    )

    // Arrow
    fun DbArrow.toDomain(): Arrow = Arrow(
        id = id, gameId = gameId, playerId = playerId,
        lat = lat, lng = lng, bearing = bearing, isFake = isFake,
        createdAt = createdAt, expiresAt = expiresAt
    )

    fun Arrow.toDb(): DbArrow = DbArrow(
        id = id, gameId = gameId, playerId = playerId,
        lat = lat, lng = lng, bearing = bearing, isFake = isFake,
        createdAt = createdAt, expiresAt = expiresAt
    )

    // Torture
    fun DbTorture.toDomain(): TortureSession = TortureSession(
        id = id, gameId = gameId, robberId = robberId,
        targetLetter = targetLetter.firstOrNull() ?: '?',
        currentState = currentState, attempts = attempts, maxAttempts = maxAttempts,
        status = try { TortureStatus.valueOf(status) } catch (_: Exception) { TortureStatus.ACTIVE }
    )

    fun TortureSession.toDb(): DbTorture = DbTorture(
        id = id, gameId = gameId, robberId = robberId,
        targetLetter = targetLetter.toString(),
        currentState = currentState, attempts = attempts, maxAttempts = maxAttempts,
        status = status.name
    )
}
""")

# ============================================================
# REPOSITORY IMPLEMENTATIONS
# ============================================================
IMPLS = {
    "GameRepositoryImpl.kt": """package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbGame
import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.model.GameSettings
import com.cossacks.game.domain.model.GameStatus
import com.cossacks.game.domain.repository.GameRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class GameRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : GameRepository {

    override suspend fun createGame(hostId: String, name: String, settings: GameSettings): Game {
        val code = (100000..999999).random().toString()
        val gameId = db.pushValue("games", emptyMap<String, Any>())
        val now = System.currentTimeMillis()
        val game = Game(
            id = gameId, name = name, code = code,
            mode = settings.mode, maxPlayers = settings.maxPlayers,
            captureRadiusMeters = settings.captureRadiusMeters,
            gameDurationMinutes = settings.gameDurationMinutes,
            teamAssignment = settings.teamAssignment,
            hostId = hostId, createdAt = now, updatedAt = now
        )
        db.setValue("games/$gameId", game.toDb())
        db.setValue("lobby_codes/$code", gameId)
        return game
    }

    override suspend fun joinGame(gameCode: String, playerId: String): Game? {
        val gameId = db.getValue<String>("lobby_codes/$gameCode", String::class.java) ?: return null
        return getGame(gameId)
    }

    override suspend fun leaveGame(gameId: String, playerId: String) { }

    override suspend fun getGame(gameId: String): Game? {
        return db.getValue("games/$gameId", DbGame::class.java)?.toDomain()
    }

    override fun observeGame(gameId: String): Flow<Game?> {
        return db.observeList("games", DbGame::class.java).map { list ->
            list.find { it.id == gameId }?.toDomain()
        }
    }

    override suspend fun getGameByLobbyCode(code: String): Game? {
        val gameId = db.getValue<String>("lobby_codes/$code", String::class.java) ?: return null
        return getGame(gameId)
    }

    override suspend fun updateGameStatus(gameId: String, status: GameStatus) {
        db.setValue("games/$gameId/status", status.name)
    }
}
""",
    "PlayerRepositoryImpl.kt": """package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbPlayer
import com.cossacks.game.domain.model.Player
import com.cossacks.game.domain.model.Team
import com.cossacks.game.domain.repository.PlayerRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class PlayerRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : PlayerRepository {

    override suspend fun registerPlayer(name: String): Player {
        val id = db.pushValue("players", emptyMap<String, Any>())
        val player = Player(id = id, name = name)
        db.setValue("players/$id", player.toDb())
        return player
    }

    override suspend fun getPlayer(playerId: String): Player? {
        return db.getValue("players/$playerId", DbPlayer::class.java)?.toDomain()
    }

    override fun observePlayers(gameId: String): Flow<List<Player>> {
        return db.observeList("players", DbPlayer::class.java).map { list ->
            list.filter { it.gameId == gameId }.map { it.toDomain() }
        }
    }

    override suspend fun updatePlayerTeam(gameId: String, playerId: String, team: Team) {
        db.setValue("players/$playerId/team", team.name)
        db.setValue("players/$playerId/gameId", gameId)
    }

    override suspend fun setPlayerReady(gameId: String, playerId: String, ready: Boolean) { }

    override suspend fun removePlayer(gameId: String, playerId: String) { }
}
""",
    "LocationRepositoryImpl.kt": """package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbLocation
import com.cossacks.game.domain.model.PlayerLocation
import com.cossacks.game.domain.repository.LocationRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class LocationRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : LocationRepository {

    override suspend fun startTracking(gameId: String, playerId: String) { }

    override suspend fun stopTracking() { }

    override suspend fun updateLocation(gameId: String, playerId: String, lat: Double, lng: Double, accuracy: Float) {
        val loc = PlayerLocation(id = "", gameId = gameId, playerId = playerId, lat = lat, lng = lng, accuracy = accuracy, timestamp = System.currentTimeMillis())
        db.pushValue("locations/$gameId", loc.toDb())
    }

    override fun observeNearbyPlayers(gameId: String, lat: Double, lng: Double, radiusMeters: Double): Flow<List<PlayerLocation>> {
        return db.observeList("locations/$gameId", DbLocation::class.java).map { list ->
            list.map { it.toDomain() }
        }
    }

    override suspend fun sendLocation(location: PlayerLocation) {
        db.pushValue("locations/${location.gameId}", location.toDb())
    }
}
""",
    "CaptureRepositoryImpl.kt": """package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbCapture
import com.cossacks.game.domain.model.Capture
import com.cossacks.game.domain.model.CaptureStatus
import com.cossacks.game.domain.repository.CaptureRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class CaptureRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : CaptureRepository {

    override suspend fun initiateCapture(gameId: String, captorId: String, targetId: String): Capture {
        val id = db.pushValue("captures/$gameId", emptyMap<String, Any>())
        val capture = Capture(id = id, gameId = gameId, captorId = captorId, targetId = targetId)
        db.setValue("captures/$gameId/$id", capture.toDb())
        return capture
    }

    override suspend fun confirmCapture(captureId: String) {
        // db.setValue("captures/$captureId/status", CaptureStatus.CONFIRMED.name)
    }

    override suspend fun escapeCapture(captureId: String) { }

    override fun observeCaptures(gameId: String): Flow<List<Capture>> {
        return db.observeList("captures/$gameId", DbCapture::class.java).map { list ->
            list.map { it.toDomain() }
        }
    }
}
""",
    "ArrowRepositoryImpl.kt": """package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbArrow
import com.cossacks.game.domain.model.Arrow
import com.cossacks.game.domain.repository.ArrowRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class ArrowRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : ArrowRepository {

    override suspend fun placeArrow(gameId: String, playerId: String, lat: Double, lng: Double, bearing: Float, isFake: Boolean): Arrow {
        val id = db.pushValue("arrows/$gameId", emptyMap<String, Any>())
        val now = System.currentTimeMillis()
        val arrow = Arrow(id = id, gameId = gameId, playerId = playerId, lat = lat, lng = lng, bearing = bearing, isFake = isFake, createdAt = now, expiresAt = now + 60000)
        db.setValue("arrows/$gameId/$id", arrow.toDb())
        return arrow
    }

    override fun observeArrows(gameId: String): Flow<List<Arrow>> {
        return db.observeList("arrows/$gameId", DbArrow::class.java).map { list ->
            list.map { it.toDomain() }
        }
    }

    override suspend fun clearArrows(gameId: String) { }
}
""",
    "TortureRepositoryImpl.kt": """package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbTorture
import com.cossacks.game.domain.model.TortureSession
import com.cossacks.game.domain.model.TortureStatus
import com.cossacks.game.domain.repository.TortureRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class TortureRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : TortureRepository {

    override suspend fun startTorture(gameId: String, robberId: String, letterIndex: Int): TortureSession {
        val id = db.pushValue("tortures/$gameId", emptyMap<String, Any>())
        val session = TortureSession(id = id, gameId = gameId, robberId = robberId, targetLetter = ('А' + (letterIndex % 33)))
        db.setValue("tortures/$gameId/$id", session.toDb())
        return session
    }

    override suspend fun answerTorture(gameId: String, tortureId: String, letter: String): TortureSession {
        val session = db.getValue("tortures/$gameId/$tortureId", DbTorture::class.java)?.toDomain()
            ?: return TortureSession(id = "", gameId = gameId, robberId = "")
        val updated = session.copy(attempts = session.attempts + 1)
        db.setValue("tortures/$gameId/$tortureId", updated.toDb())
        return updated
    }

    override fun observePlayerTorture(gameId: String, playerId: String): Flow<TortureSession?> {
        return db.observeList("tortures/$gameId", DbTorture::class.java).map { list ->
            list.find { it.robberId == playerId }?.toDomain()
        }
    }
}
""",
    "PasswordRepositoryImpl.kt": """package com.cossacks.game.data.repository

import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbPassword
import com.cossacks.game.domain.model.Password
import com.cossacks.game.domain.repository.PasswordRepository
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class PasswordRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : PasswordRepository {

    override suspend fun setPassword(gameId: String, playerId: String, password: String): Password {
        val pwd = Password(id = "$gameId:$playerId", gameId = gameId, playerId = playerId, password = password, createdAt = System.currentTimeMillis())
        db.setValue("passwords/$gameId/$playerId", pwd)
        return pwd
    }

    override suspend fun getPassword(gameId: String, playerId: String): Password? {
        return db.getValue("passwords/$gameId/$playerId", DbPassword::class.java)?.let {
            Password(id = it.id, gameId = it.gameId, playerId = it.playerId, password = it.password, createdAt = it.createdAt)
        }
    }

    override suspend fun verifyPassword(gameId: String, playerId: String, password: String): Boolean {
        val saved = getPassword(gameId, playerId)
        return saved?.password == password
    }
}
""",
}
for fname, body in IMPLS.items():
    write(f"data/repository/{fname}", body)

# ============================================================
# USE CASES
# ============================================================
USECASES = {
    "CreateGameUseCase.kt": """package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.model.GameSettings
import com.cossacks.game.domain.repository.GameRepository
import javax.inject.Inject

class CreateGameUseCase @Inject constructor(
    private val gameRepository: GameRepository
) {
    suspend operator fun invoke(hostId: String, name: String, settings: GameSettings = GameSettings()): Game {
        return gameRepository.createGame(hostId, name, settings)
    }
}
""",
    "JoinGameUseCase.kt": """package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.repository.GameRepository
import com.cossacks.game.domain.repository.PlayerRepository
import javax.inject.Inject

class JoinGameUseCase @Inject constructor(
    private val gameRepository: GameRepository,
    private val playerRepository: PlayerRepository
) {
    suspend operator fun invoke(gameCode: String, playerId: String): Game? {
        return gameRepository.joinGame(gameCode, playerId)
    }
}
""",
    "ObserveGameUseCase.kt": """package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.repository.GameRepository
import kotlinx.coroutines.flow.Flow
import javax.inject.Inject

class ObserveGameUseCase @Inject constructor(
    private val gameRepository: GameRepository
) {
    operator fun invoke(gameId: String): Flow<Game?> = gameRepository.observeGame(gameId)
}
""",
    "GetLocationUseCase.kt": """package com.cossacks.game.domain.usecase

import android.location.Location
import com.cossacks.game.data.location.LocationDataSource
import javax.inject.Inject

class GetLocationUseCase @Inject constructor(
    private val locationDataSource: LocationDataSource
) {
    suspend operator fun invoke(): Location? = locationDataSource.getCurrentLocation()
}
""",
    "SendLocationUseCase.kt": """package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.PlayerLocation
import com.cossacks.game.domain.repository.LocationRepository
import javax.inject.Inject

class SendLocationUseCase @Inject constructor(
    private val locationRepository: LocationRepository
) {
    suspend operator fun invoke(location: PlayerLocation) {
        locationRepository.sendLocation(location)
    }
}
""",
    "InitiateCaptureUseCase.kt": """package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Capture
import com.cossacks.game.domain.repository.CaptureRepository
import javax.inject.Inject

class InitiateCaptureUseCase @Inject constructor(
    private val captureRepository: CaptureRepository
) {
    suspend operator fun invoke(gameId: String, captorId: String, targetId: String): Capture {
        return captureRepository.initiateCapture(gameId, captorId, targetId)
    }
}
""",
    "ObserveNearbyPlayersUseCase.kt": """package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.PlayerLocation
import com.cossacks.game.domain.repository.LocationRepository
import kotlinx.coroutines.flow.Flow
import javax.inject.Inject

class ObserveNearbyPlayersUseCase @Inject constructor(
    private val locationRepository: LocationRepository
) {
    operator fun invoke(gameId: String, lat: Double, lng: Double, radiusMeters: Double = 100.0): Flow<List<PlayerLocation>> {
        return locationRepository.observeNearbyPlayers(gameId, lat, lng, radiusMeters)
    }
}
""",
    "AnswerTortureUseCase.kt": """package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.TortureSession
import com.cossacks.game.domain.repository.TortureRepository
import javax.inject.Inject

class AnswerTortureUseCase @Inject constructor(
    private val tortureRepository: TortureRepository
) {
    suspend operator fun invoke(gameId: String, tortureId: String, letter: String): TortureSession {
        return tortureRepository.answerTorture(gameId, tortureId, letter)
    }
}
""",
}
for fname, body in USECASES.items():
    write(f"domain/usecase/{fname}", body)

# ============================================================
# DI QUALIFIERS
# ============================================================
DI_FILES = {
    "DispatcherQualifiers.kt": """package com.cossacks.game.di

import javax.inject.Qualifier

@Qualifier @Retention(AnnotationRetention.BINARY) annotation class DefaultDispatcher
@Qualifier @Retention(AnnotationRetention.BINARY) annotation class IoDispatcher
@Qualifier @Retention(AnnotationRetention.BINARY) annotation class MainDispatcher
""",
    "AppModule.kt": """package com.cossacks.game.di

import com.google.gson.Gson
import com.google.gson.GsonBuilder
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton
import kotlinx.coroutines.CoroutineDispatcher
import kotlinx.coroutines.Dispatchers

@Module
@InstallIn(SingletonComponent::class)
object AppModule {

    @Provides @Singleton
    fun provideGson(): Gson = GsonBuilder().setLenient().create()

    @Provides @Singleton @DefaultDispatcher
    fun provideDefaultDispatcher(): CoroutineDispatcher = Dispatchers.Default

    @Provides @Singleton @IoDispatcher
    fun provideIoDispatcher(): CoroutineDispatcher = Dispatchers.IO

    @Provides @Singleton @MainDispatcher
    fun provideMainDispatcher(): CoroutineDispatcher = Dispatchers.Main
}
""",
    "FirebaseModule.kt": """package com.cossacks.game.di

import com.google.firebase.auth.FirebaseAuth
import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.functions.FirebaseFunctions
import com.google.firebase.messaging.FirebaseMessaging
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object FirebaseModule {

    @Provides @Singleton
    fun provideFirebaseAuth(): FirebaseAuth = FirebaseAuth.getInstance()

    @Provides @Singleton
    fun provideFirebaseDatabase(): FirebaseDatabase {
        val db = FirebaseDatabase.getInstance()
        db.setPersistenceEnabled(true)
        return db
    }

    @Provides @Singleton
    fun provideFirebaseFunctions(): FirebaseFunctions = FirebaseFunctions.getInstance()

    @Provides @Singleton
    fun provideFirebaseMessaging(): FirebaseMessaging = FirebaseMessaging.getInstance()
}
""",
    "LocationModule.kt": """package com.cossacks.game.di

import android.content.Context
import com.google.android.gms.location.FusedLocationProviderClient
import com.google.android.gms.location.LocationRequest
import com.google.android.gms.location.LocationServices
import com.google.android.gms.location.Priority
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object LocationModule {

    @Provides @Singleton
    fun provideFusedLocationProviderClient(@ApplicationContext context: Context): FusedLocationProviderClient =
        LocationServices.getFusedLocationProviderClient(context)

    @Provides @Singleton
    fun provideLocationRequest(): LocationRequest = LocationRequest.Builder(Priority.PRIORITY_HIGH_ACCURACY, 5000L)
        .setMinUpdateIntervalMillis(5000L)
        .setMinUpdateDistanceMeters(3f)
        .build()
}
""",
    "DataSourceModule.kt": """package com.cossacks.game.di

import android.content.Context
import com.cossacks.game.data.auth.FirebaseAuthDataSource
import com.cossacks.game.data.cloud.FirebaseFunctionDataSource
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.location.LocationDataSource
import com.google.android.gms.location.FusedLocationProviderClient
import com.google.firebase.auth.FirebaseAuth
import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.functions.FirebaseFunctions
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object DataSourceModule {

    @Provides @Singleton
    fun provideFirebaseAuthDataSource(firebaseAuth: FirebaseAuth): FirebaseAuthDataSource =
        FirebaseAuthDataSource(firebaseAuth)

    @Provides @Singleton
    fun provideLocationDataSource(fusedLocationClient: FusedLocationProviderClient, @ApplicationContext context: Context): LocationDataSource =
        LocationDataSource(fusedLocationClient, context)

    @Provides @Singleton
    fun provideFirebaseDbDataSource(database: FirebaseDatabase): FirebaseDbDataSource =
        FirebaseDbDataSource(database)

    @Provides @Singleton
    fun provideFirebaseFunctionDataSource(functions: FirebaseFunctions): FirebaseFunctionDataSource =
        FirebaseFunctionDataSource(functions)
}
""",
    "RepositoryModule.kt": """package com.cossacks.game.di

import com.cossacks.game.data.repository.*
import com.cossacks.game.domain.repository.*
import dagger.Binds
import dagger.Module
import dagger.hilt.InstallIn
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
abstract class RepositoryModule {

    @Binds @Singleton
    abstract fun bindGameRepository(impl: GameRepositoryImpl): GameRepository

    @Binds @Singleton
    abstract fun bindPlayerRepository(impl: PlayerRepositoryImpl): PlayerRepository

    @Binds @Singleton
    abstract fun bindLocationRepository(impl: LocationRepositoryImpl): LocationRepository

    @Binds @Singleton
    abstract fun bindCaptureRepository(impl: CaptureRepositoryImpl): CaptureRepository

    @Binds @Singleton
    abstract fun bindArrowRepository(impl: ArrowRepositoryImpl): ArrowRepository

    @Binds @Singleton
    abstract fun bindTortureRepository(impl: TortureRepositoryImpl): TortureRepository

    @Binds @Singleton
    abstract fun bindPasswordRepository(impl: PasswordRepositoryImpl): PasswordRepository
}
""",
}
for fname, body in DI_FILES.items():
    write(f"di/{fname}", body)

# ============================================================
# APPLICATION + ACTIVITY
# ============================================================
write("CossacksRobbersApplication.kt", """package com.cossacks.game

import android.app.Application
import dagger.hilt.android.HiltAndroidApp

@HiltAndroidApp
class CossacksRobbersApplication : Application()
""")

# ============================================================
# PRESENTATION — NAVIGATION
# ============================================================
write("presentation/navigation/Routes.kt", """package com.cossacks.game.presentation.navigation

sealed class Routes(val route: String) {
    object Home : Routes("home")
    object CreateGame : Routes("create_game")
    object JoinGame : Routes("join_game")
    object Lobby : Routes("lobby/{gameId}") {
        fun createRoute(gameId: String) = "lobby/$gameId"
    }
    object GameMap : Routes("map/{gameId}") {
        fun createRoute(gameId: String) = "map/$gameId"
    }
    object Torture : Routes("torture/{gameId}/{tortureId}") {
        fun createRoute(gameId: String, tortureId: String) = "torture/$gameId/$tortureId"
    }
    object Password : Routes("password/{gameId}/{playerId}") {
        fun createRoute(gameId: String, playerId: String) = "password/$gameId/$playerId"
    }
    object Results : Routes("results/{gameId}") {
        fun createRoute(gameId: String) = "results/$gameId"
    }
    object Spectator : Routes("spectator/{gameId}") {
        fun createRoute(gameId: String) = "spectator/$gameId"
    }
    object Test : Routes("test")
}
""")

write("presentation/navigation/NavGraph.kt", """package com.cossacks.game.presentation.navigation

import androidx.compose.runtime.Composable
import androidx.navigation.NavHostController
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.navArgument
import com.cossacks.game.presentation.home.HomeScreen
import com.cossacks.game.presentation.lobby.LobbyScreen
import com.cossacks.game.presentation.lobby.CreateGameScreen
import com.cossacks.game.presentation.lobby.JoinGameScreen
import com.cossacks.game.presentation.map.GameMapScreen
import com.cossacks.game.presentation.torture.TortureScreen
import com.cossacks.game.presentation.password.PasswordScreen
import com.cossacks.game.presentation.results.ResultsScreen
import com.cossacks.game.presentation.spectator.SpectatorScreen
import com.cossacks.game.presentation.test.TestScreen

@Composable
fun NavGraph(navController: NavHostController) {
    NavHost(navController = navController, startDestination = Routes.Home.route) {
        composable(Routes.Home.route) { HomeScreen(navController) }

        composable(Routes.CreateGame.route) { CreateGameScreen(navController) }

        composable(Routes.JoinGame.route) { JoinGameScreen(navController) }

        composable(
            route = Routes.Lobby.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            LobbyScreen(navController, gameId)
        }

        composable(
            route = Routes.GameMap.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            GameMapScreen(navController, gameId)
        }

        composable(
            route = Routes.Torture.route,
            arguments = listOf(
                navArgument("gameId") { type = NavType.StringType },
                navArgument("tortureId") { type = NavType.StringType }
            )
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            val tortureId = backStackEntry.arguments?.getString("tortureId") ?: return@composable
            TortureScreen(navController, gameId, tortureId)
        }

        composable(
            route = Routes.Password.route,
            arguments = listOf(
                navArgument("gameId") { type = NavType.StringType },
                navArgument("playerId") { type = NavType.StringType }
            )
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            val playerId = backStackEntry.arguments?.getString("playerId") ?: return@composable
            PasswordScreen(navController, gameId, playerId)
        }

        composable(
            route = Routes.Results.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            ResultsScreen(navController, gameId)
        }

        composable(
            route = Routes.Spectator.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            SpectatorScreen(navController, gameId)
        }

        composable(Routes.Test.route) { TestScreen(navController) }
    }
}
""")

write("presentation/navigation/MainActivity.kt", """package com.cossacks.game.presentation.navigation

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.navigation.compose.rememberNavController
import com.cossacks.game.presentation.common.AppTheme
import dagger.hilt.android.AndroidEntryPoint

@AndroidEntryPoint
class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()
        setContent {
            AppTheme {
                val navController = rememberNavController()
                NavGraph(navController = navController)
            }
        }
    }
}
""")

# ============================================================
# PRESENTATION — THEME
# ============================================================
write("presentation/common/AppTheme.kt", """package com.cossacks.game.presentation.common

import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.darkColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.ui.graphics.Color

private val DarkColors = darkColorScheme(
    primary = Color(0xFFBB86FC),
    secondary = Color(0xFF03DAC6),
    background = Color(0xFF121212),
    surface = Color(0xFF1E1E1E),
    onPrimary = Color.Black,
    onSecondary = Color.Black,
    onBackground = Color.White,
    onSurface = Color.White
)

@Composable
fun AppTheme(content: @Composable () -> Unit) {
    MaterialTheme(colorScheme = DarkColors) { content() }
}
""")

# ============================================================
# PRESENTATION — HOME
# ============================================================
write("presentation/home/HomeViewModel.kt", """package com.cossacks.game.presentation.home

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.repository.PlayerRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class HomeUiState(
    val nickname: String = "",
    val playerId: String = "",
    val isRegistered: Boolean = false,
    val isLoading: Boolean = false
)

@HiltViewModel
class HomeViewModel @Inject constructor(
    private val playerRepository: PlayerRepository
) : ViewModel() {
    private val _uiState = MutableStateFlow(HomeUiState())
    val uiState: StateFlow<HomeUiState> = _uiState.asStateFlow()

    fun onNicknameChanged(nickname: String) {
        _uiState.update { it.copy(nickname = nickname) }
    }

    fun registerUser(onSuccess: () -> Unit) {
        val nickname = _uiState.value.nickname.trim()
        if (nickname.isBlank()) return
        _uiState.update { it.copy(isLoading = true) }
        viewModelScope.launch {
            try {
                val player = playerRepository.registerPlayer(nickname)
                _uiState.update { it.copy(playerId = player.id, isRegistered = true, isLoading = false) }
                onSuccess()
            } catch (_: Exception) {
                _uiState.update { it.copy(isLoading = false) }
            }
        }
    }
}
""")

write("presentation/home/HomeScreen.kt", """package com.cossacks.game.presentation.home

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController
import com.cossacks.game.presentation.navigation.Routes

@Composable
fun HomeScreen(
    navController: NavController,
    viewModel: HomeViewModel = hiltViewModel()
) {
    val uiState by viewModel.uiState.collectAsState()

    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Казаки-Разбойники", style = MaterialTheme.typography.headlineLarge)
        Spacer(Modifier.height(32.dp))

        if (!uiState.isRegistered) {
            OutlinedTextField(
                value = uiState.nickname,
                onValueChange = viewModel::onNicknameChanged,
                label = { Text("Никнейм") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(Modifier.height(16.dp))
            Button(
                onClick = { viewModel.registerUser { } },
                enabled = uiState.nickname.isNotBlank() && !uiState.isLoading,
                modifier = Modifier.fillMaxWidth()
            ) {
                Text(if (uiState.isLoading) "..." else "Зарегистрироваться")
            }
        }

        Spacer(Modifier.height(24.dp))
        Button(onClick = { navController.navigate(Routes.CreateGame.route) }, modifier = Modifier.fillMaxWidth()) {
            Text("Создать игру")
        }
        Spacer(Modifier.height(8.dp))
        Button(onClick = { navController.navigate(Routes.JoinGame.route) }, modifier = Modifier.fillMaxWidth()) {
            Text("Присоединиться")
        }
        Spacer(Modifier.height(8.dp))
        OutlinedButton(onClick = { navController.navigate(Routes.Test.route) }, modifier = Modifier.fillMaxWidth()) {
            Text("Тест карты")
        }
    }
}
""")

# ============================================================
# PRESENTATION — LOBBY
# ============================================================
write("presentation/lobby/LobbyViewModel.kt", """package com.cossacks.game.presentation.lobby

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.repository.GameRepository
import com.cossacks.game.domain.repository.PlayerRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class LobbyUiState(
    val gameId: String = "",
    val players: List<String> = emptyList(),
    val isLoading: Boolean = false
)

@HiltViewModel
class LobbyViewModel @Inject constructor(
    private val gameRepository: GameRepository,
    private val playerRepository: PlayerRepository
) : ViewModel() {
    private val _uiState = MutableStateFlow(LobbyUiState())
    val uiState: StateFlow<LobbyUiState> = _uiState.asStateFlow()

    fun init(gameId: String) {
        _uiState.update { it.copy(gameId = gameId) }
        viewModelScope.launch {
            val game = gameRepository.getGame(gameId)
            if (game != null) {
                _uiState.update { it.copy(players = game.teamCossacks + game.teamRobbers) }
            }
        }
    }
}
""")

write("presentation/lobby/LobbyScreen.kt", """package com.cossacks.game.presentation.lobby

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController
import com.cossacks.game.presentation.navigation.Routes

@Composable
fun LobbyScreen(
    navController: NavController,
    gameId: String,
    viewModel: LobbyViewModel = hiltViewModel()
) {
    LaunchedEffect(gameId) { viewModel.init(gameId) }
    val uiState by viewModel.uiState.collectAsState()

    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Лобби", style = MaterialTheme.typography.headlineMedium)
        Spacer(Modifier.height(16.dp))
        Text("ID игры: $gameId")
        Spacer(Modifier.height(16.dp))
        uiState.players.forEach { player ->
            Text("- $player")
        }
        Spacer(Modifier.height(24.dp))
        Button(onClick = { navController.navigate(Routes.GameMap.createRoute(gameId)) }) {
            Text("Начать игру")
        }
    }
}
""")

write("presentation/lobby/CreateGameViewModel.kt", """package com.cossacks.game.presentation.lobby

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.model.GameSettings
import com.cossacks.game.domain.usecase.CreateGameUseCase
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class CreateGameUiState(
    val gameName: String = "",
    val isLoading: Boolean = false,
    val createdGameId: String = ""
)

@HiltViewModel
class CreateGameViewModel @Inject constructor(
    private val createGameUseCase: CreateGameUseCase
) : ViewModel() {
    private val _uiState = MutableStateFlow(CreateGameUiState())
    val uiState: StateFlow<CreateGameUiState> = _uiState.asStateFlow()

    fun onNameChanged(name: String) { _uiState.update { it.copy(gameName = name) } }

    fun createGame(hostId: String, onSuccess: (String) -> Unit) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true) }
            try {
                val game = createGameUseCase(hostId, _uiState.value.gameName.ifBlank { "Игра" })
                _uiState.update { it.copy(createdGameId = game.id, isLoading = false) }
                onSuccess(game.id)
            } catch (_: Exception) {
                _uiState.update { it.copy(isLoading = false) }
            }
        }
    }
}
""")

write("presentation/lobby/CreateGameScreen.kt", """package com.cossacks.game.presentation.lobby

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController
import com.cossacks.game.presentation.navigation.Routes

@Composable
fun CreateGameScreen(
    navController: NavController,
    viewModel: CreateGameViewModel = hiltViewModel()
) {
    val uiState by viewModel.uiState.collectAsState()

    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Создать игру", style = MaterialTheme.typography.headlineMedium)
        Spacer(Modifier.height(24.dp))
        OutlinedTextField(
            value = uiState.gameName,
            onValueChange = viewModel::onNameChanged,
            label = { Text("Название игры") },
            singleLine = true,
            modifier = Modifier.fillMaxWidth()
        )
        Spacer(Modifier.height(24.dp))
        Button(
            onClick = { viewModel.createGame("host_placeholder") { gameId ->
                navController.navigate(Routes.Lobby.createRoute(gameId))
            }},
            enabled = !uiState.isLoading
        ) {
            Text(if (uiState.isLoading) "..." else "Создать")
        }
    }
}
""")

write("presentation/lobby/JoinGameViewModel.kt", """package com.cossacks.game.presentation.lobby

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.usecase.JoinGameUseCase
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class JoinGameUiState(
    val code: String = "",
    val isLoading: Boolean = false
)

@HiltViewModel
class JoinGameViewModel @Inject constructor(
    private val joinGameUseCase: JoinGameUseCase
) : ViewModel() {
    private val _uiState = MutableStateFlow(JoinGameUiState())
    val uiState: StateFlow<JoinGameUiState> = _uiState.asStateFlow()

    fun onCodeChanged(code: String) { _uiState.update { it.copy(code = code) } }

    fun joinGame(playerId: String, onSuccess: (String) -> Unit) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true) }
            try {
                val game = joinGameUseCase(_uiState.value.code, playerId)
                if (game != null) onSuccess(game.id)
            } catch (_: Exception) { }
            _uiState.update { it.copy(isLoading = false) }
        }
    }
}
""")

write("presentation/lobby/JoinGameScreen.kt", """package com.cossacks.game.presentation.lobby

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController
import com.cossacks.game.presentation.navigation.Routes

@Composable
fun JoinGameScreen(
    navController: NavController,
    viewModel: JoinGameViewModel = hiltViewModel()
) {
    val uiState by viewModel.uiState.collectAsState()

    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Присоединиться", style = MaterialTheme.typography.headlineMedium)
        Spacer(Modifier.height(24.dp))
        OutlinedTextField(
            value = uiState.code,
            onValueChange = viewModel::onCodeChanged,
            label = { Text("Код игры") },
            singleLine = true,
            modifier = Modifier.fillMaxWidth()
        )
        Spacer(Modifier.height(24.dp))
        Button(
            onClick = { viewModel.joinGame("player_placeholder") { gameId ->
                navController.navigate(Routes.Lobby.createRoute(gameId))
            }},
            enabled = !uiState.isLoading
        ) {
            Text(if (uiState.isLoading) "..." else "Присоединиться")
        }
    }
}
""")

# ============================================================
# PRESENTATION — MAP
# ============================================================
write("presentation/map/GameMapViewModel.kt", """package com.cossacks.game.presentation.map

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.repository.PlayerRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class MapUiState(
    val playerCount: Int = 0,
    val isLoading: Boolean = false
)

@HiltViewModel
class GameMapViewModel @Inject constructor(
    private val playerRepository: PlayerRepository
) : ViewModel() {
    private val _uiState = MutableStateFlow(MapUiState())
    val uiState: StateFlow<MapUiState> = _uiState.asStateFlow()

    fun init(gameId: String) {
        viewModelScope.launch {
            playerRepository.observePlayers(gameId).collect { players ->
                _uiState.update { it.copy(playerCount = players.size) }
            }
        }
    }
}
""")

write("presentation/map/GameMapScreen.kt", """package com.cossacks.game.presentation.map

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController

@Composable
fun GameMapScreen(
    navController: NavController,
    gameId: String,
    viewModel: GameMapViewModel = hiltViewModel()
) {
    LaunchedEffect(gameId) { viewModel.init(gameId) }
    val uiState by viewModel.uiState.collectAsState()

    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text("Карта игры", style = MaterialTheme.typography.headlineMedium)
            Spacer(Modifier.height(16.dp))
            Text("Игроков на карте: ${uiState.playerCount}")
            Spacer(Modifier.height(16.dp))
            Text("(здесь будет osmdroid карта)")
        }
    }
}
""")

# ============================================================
# PRESENTATION — TORTURE
# ============================================================
write("presentation/torture/TortureViewModel.kt", """package com.cossacks.game.presentation.torture

import androidx.lifecycle.ViewModel
import com.cossacks.game.domain.repository.TortureRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import javax.inject.Inject

data class TortureUiState(
    val sessionId: String = "",
    val currentState: String = ""
)

@HiltViewModel
class TortureViewModel @Inject constructor(
    private val tortureRepository: TortureRepository
) : ViewModel() {
    private val _uiState = MutableStateFlow(TortureUiState())
    val uiState: StateFlow<TortureUiState> = _uiState.asStateFlow()
}
""")

write("presentation/torture/TortureScreen.kt", """package com.cossacks.game.presentation.torture

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController

@Composable
fun TortureScreen(
    navController: NavController,
    gameId: String,
    tortureId: String,
    viewModel: TortureViewModel = hiltViewModel()
) {
    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Text("Пытка $tortureId", style = MaterialTheme.typography.headlineMedium)
    }
}
""")

# ============================================================
# PRESENTATION — PASSWORD
# ============================================================
write("presentation/password/PasswordScreen.kt", """package com.cossacks.game.presentation.password

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController

@Composable
fun PasswordScreen(
    navController: NavController,
    gameId: String,
    playerId: String
) {
    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Пароль", style = MaterialTheme.typography.headlineMedium)
        Spacer(Modifier.height(16.dp))
        Text("Введите пароль для освобождения")
        Spacer(Modifier.height(16.dp))
        OutlinedTextField(value = "", onValueChange = {}, label = { Text("Пароль") })
        Spacer(Modifier.height(16.dp))
        Button(onClick = { }) { Text("Подтвердить") }
    }
}
""")

# ============================================================
# PRESENTATION — RESULTS
# ============================================================
write("presentation/results/ResultsScreen.kt", """package com.cossacks.game.presentation.results

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
import com.cossacks.game.presentation.navigation.Routes

@Composable
fun ResultsScreen(navController: NavController, gameId: String) {
    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Результаты", style = MaterialTheme.typography.headlineLarge)
        Spacer(Modifier.height(24.dp))
        Button(onClick = { navController.navigate(Routes.Home.route) { popUpTo(Routes.Home.route) } }) {
            Text("На главную")
        }
    }
}
""")

# ============================================================
# PRESENTATION — SPECTATOR
# ============================================================
write("presentation/spectator/SpectatorScreen.kt", """package com.cossacks.game.presentation.spectator

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController

@Composable
fun SpectatorScreen(navController: NavController, gameId: String) {
    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Text("Режим наблюдателя", style = MaterialTheme.typography.headlineMedium)
    }
}
""")

# ============================================================
# PRESENTATION — TEST
# ============================================================
write("presentation/test/TestViewModel.kt", """package com.cossacks.game.presentation.test

import androidx.lifecycle.ViewModel
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import javax.inject.Inject

data class TestUiState(
    val testStatus: String = "Ready"
)

@HiltViewModel
class TestViewModel @Inject constructor() : ViewModel() {
    private val _uiState = MutableStateFlow(TestUiState())
    val uiState: StateFlow<TestUiState> = _uiState.asStateFlow()
}
""")

write("presentation/test/TestScreen.kt", """package com.cossacks.game.presentation.test

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController

@Composable
fun TestScreen(
    navController: NavController,
    viewModel: TestViewModel = hiltViewModel()
) {
    val uiState by viewModel.uiState.collectAsState()

    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text("Тестовая страница", style = MaterialTheme.typography.headlineMedium)
            Spacer(Modifier.height(16.dp))
            Text("Статус: ${uiState.testStatus}")
        }
    }
}
""")

# ============================================================
# MESSAGING SERVICE
# ============================================================
write("data/messaging/CossacksFirebaseMessagingService.kt", """package com.cossacks.game.data.messaging

import com.google.firebase.messaging.FirebaseMessagingService
import com.google.firebase.messaging.RemoteMessage

class CossacksFirebaseMessagingService : FirebaseMessagingService() {
    override fun onMessageReceived(message: RemoteMessage) { }
    override fun onNewToken(token: String) { }
}
""")

# ============================================================
# location/BootReceiver
# ============================================================
write("data/location/BootReceiver.kt", """package com.cossacks.game.data.location

import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent

class BootReceiver : BroadcastReceiver() {
    override fun onReceive(context: Context?, intent: Intent?) { }
}
""")

# ============================================================
# resources — AndroidManifest.xml updates are not needed
# themes.xml already uses android theme
# ============================================================

print(f"\n{'='*50}")
print(f"Генерация завершена!")
print(f"{'='*50}")
