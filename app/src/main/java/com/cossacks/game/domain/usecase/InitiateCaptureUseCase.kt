package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Capture
import com.cossacks.game.domain.repository.CaptureRepository
import javax.inject.Inject

class InitiateCaptureUseCase @Inject constructor(
    private val captureRepository: CaptureRepository
) {
    suspend operator fun invoke(gameId: String, captorId: String, targetId: String): Capture {
        return captureRepository.initiateCapture(gameId, captorId, targetId)
    }
}
