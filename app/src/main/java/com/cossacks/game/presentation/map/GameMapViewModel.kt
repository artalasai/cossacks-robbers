package com.cossacks.game.presentation.map

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.repository.PlayerRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class MapUiState(
    val playerCount: Int = 0,
    val isLoading: Boolean = false
)

@HiltViewModel
class GameMapViewModel @Inject constructor(
    private val playerRepository: PlayerRepository
) : ViewModel() {
    private val _uiState = MutableStateFlow(MapUiState())
    val uiState: StateFlow<MapUiState> = _uiState.asStateFlow()

    fun init(gameId: String) {
        viewModelScope.launch {
            playerRepository.observePlayers(gameId).collect { players ->
                _uiState.update { it.copy(playerCount = players.size) }
            }
        }
    }
}
