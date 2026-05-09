package com.cossacks.game.domain.repository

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
