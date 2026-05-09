package com.cossacks.game.data.repository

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
