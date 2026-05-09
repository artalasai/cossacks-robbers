package com.cossacks.game.data.db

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
