package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.TortureSession
import com.cossacks.game.domain.repository.TortureRepository
import javax.inject.Inject

class AnswerTortureUseCase @Inject constructor(
    private val tortureRepository: TortureRepository
) {
    suspend operator fun invoke(gameId: String, tortureId: String, letter: String): TortureSession {
        return tortureRepository.answerTorture(gameId, tortureId, letter)
    }
}
