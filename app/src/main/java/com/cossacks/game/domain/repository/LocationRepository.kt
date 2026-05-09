package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.PlayerLocation
import kotlinx.coroutines.flow.Flow

interface LocationRepository {
    suspend fun startTracking(gameId: String, playerId: String)
    suspend fun stopTracking()
    suspend fun updateLocation(gameId: String, playerId: String, lat: Double, lng: Double, accuracy: Float)
    fun observeNearbyPlayers(gameId: String, lat: Double, lng: Double, radiusMeters: Double): Flow<List<PlayerLocation>>
    suspend fun sendLocation(location: PlayerLocation)
}
