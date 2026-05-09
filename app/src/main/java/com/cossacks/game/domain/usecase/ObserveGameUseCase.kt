package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.repository.GameRepository
import kotlinx.coroutines.flow.Flow
import javax.inject.Inject

class ObserveGameUseCase @Inject constructor(
    private val gameRepository: GameRepository
) {
    operator fun invoke(gameId: String): Flow<Game?> = gameRepository.observeGame(gameId)
}
