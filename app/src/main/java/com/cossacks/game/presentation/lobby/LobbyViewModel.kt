package com.cossacks.game.presentation.lobby

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.repository.GameRepository
import com.cossacks.game.domain.repository.PlayerRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class LobbyUiState(
    val gameId: String = "",
    val players: List<String> = emptyList(),
    val isLoading: Boolean = false
)

@HiltViewModel
class LobbyViewModel @Inject constructor(
    private val gameRepository: GameRepository,
    private val playerRepository: PlayerRepository
) : ViewModel() {
    private val _uiState = MutableStateFlow(LobbyUiState())
    val uiState: StateFlow<LobbyUiState> = _uiState.asStateFlow()

    fun init(gameId: String) {
        _uiState.update { it.copy(gameId = gameId) }
        viewModelScope.launch {
            val game = gameRepository.getGame(gameId)
            if (game != null) {
                _uiState.update { it.copy(players = game.teamCossacks + game.teamRobbers) }
            }
        }
    }
}
