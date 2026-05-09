package com.cossacks.game.domain.usecase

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
