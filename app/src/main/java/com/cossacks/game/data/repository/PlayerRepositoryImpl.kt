package com.cossacks.game.data.repository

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
