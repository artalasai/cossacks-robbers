package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Arrow
import kotlinx.coroutines.flow.Flow

interface ArrowRepository {
    suspend fun placeArrow(gameId: String, playerId: String, lat: Double, lng: Double, bearing: Float, isFake: Boolean): Arrow
    fun observeArrows(gameId: String): Flow<List<Arrow>>
    suspend fun clearArrows(gameId: String)
}
