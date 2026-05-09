package com.cossacks.game.data.repository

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
