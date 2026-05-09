package com.cossacks.game.domain.usecase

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
