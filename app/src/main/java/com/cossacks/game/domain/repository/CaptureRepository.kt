package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Capture
import com.cossacks.game.domain.model.CaptureStatus
import kotlinx.coroutines.flow.Flow

interface CaptureRepository {
    suspend fun initiateCapture(gameId: String, captorId: String, targetId: String): Capture
    suspend fun confirmCapture(captureId: String)
    suspend fun escapeCapture(captureId: String)
    fun observeCaptures(gameId: String): Flow<List<Capture>>
}
