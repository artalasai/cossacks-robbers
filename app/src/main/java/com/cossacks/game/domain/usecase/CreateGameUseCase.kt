package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.model.GameSettings
import com.cossacks.game.domain.repository.GameRepository
import javax.inject.Inject

class CreateGameUseCase @Inject constructor(
    private val gameRepository: GameRepository
) {
    suspend operator fun invoke(hostId: String, name: String, settings: GameSettings = GameSettings()): Game {
        return gameRepository.createGame(hostId, name, settings)
    }
}
