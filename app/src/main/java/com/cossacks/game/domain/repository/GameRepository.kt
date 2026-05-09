package com.cossacks.game.domain.repository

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
