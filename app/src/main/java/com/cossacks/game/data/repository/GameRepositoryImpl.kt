package com.cossacks.game.data.repository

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
