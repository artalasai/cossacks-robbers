package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.TortureSession
import com.cossacks.game.domain.model.TortureStatus
import kotlinx.coroutines.flow.Flow

interface TortureRepository {
    suspend fun startTorture(gameId: String, robberId: String, letterIndex: Int): TortureSession
    suspend fun answerTorture(gameId: String, tortureId: String, letter: String): TortureSession
    fun observePlayerTorture(gameId: String, playerId: String): Flow<TortureSession?>
}
