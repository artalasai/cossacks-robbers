package com.cossacks.game.domain.usecase

import android.location.Location
import com.cossacks.game.data.location.LocationDataSource
import javax.inject.Inject

class GetLocationUseCase @Inject constructor(
    private val locationDataSource: LocationDataSource
) {
    suspend operator fun invoke(): Location? = locationDataSource.getCurrentLocation()
}
