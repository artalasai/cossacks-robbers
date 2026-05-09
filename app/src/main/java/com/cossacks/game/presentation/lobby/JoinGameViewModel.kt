package com.cossacks.game.presentation.lobby

import androidx.lifecycle.ViewModel
import androidx.lifecycle.viewModelScope
import com.cossacks.game.domain.usecase.JoinGameUseCase
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import kotlinx.coroutines.flow.update
import kotlinx.coroutines.launch
import javax.inject.Inject

data class JoinGameUiState(
    val code: String = "",
    val isLoading: Boolean = false
)

@HiltViewModel
class JoinGameViewModel @Inject constructor(
    private val joinGameUseCase: JoinGameUseCase
) : ViewModel() {
    private val _uiState = MutableStateFlow(JoinGameUiState())
    val uiState: StateFlow<JoinGameUiState> = _uiState.asStateFlow()

    fun onCodeChanged(code: String) { _uiState.update { it.copy(code = code) } }

    fun joinGame(playerId: String, onSuccess: (String) -> Unit) {
        viewModelScope.launch {
            _uiState.update { it.copy(isLoading = true) }
            try {
                val game = joinGameUseCase(_uiState.value.code, playerId)
                if (game != null) onSuccess(game.id)
            } catch (_: Exception) { }
            _uiState.update { it.copy(isLoading = false) }
        }
    }
}
