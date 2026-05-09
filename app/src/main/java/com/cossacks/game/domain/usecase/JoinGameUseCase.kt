package com.cossacks.game.domain.usecase

import com.cossacks.game.domain.model.Game
import com.cossacks.game.domain.repository.GameRepository
import com.cossacks.game.domain.repository.PlayerRepository
import javax.inject.Inject

class JoinGameUseCase @Inject constructor(
    private val gameRepository: GameRepository,
    private val playerRepository: PlayerRepository
) {
    suspend operator fun invoke(gameCode: String, playerId: String): Game? {
        return gameRepository.joinGame(gameCode, playerId)
    }
}
