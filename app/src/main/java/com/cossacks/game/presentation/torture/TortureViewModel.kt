package com.cossacks.game.presentation.torture

import androidx.lifecycle.ViewModel
import com.cossacks.game.domain.repository.TortureRepository
import dagger.hilt.android.lifecycle.HiltViewModel
import kotlinx.coroutines.flow.MutableStateFlow
import kotlinx.coroutines.flow.StateFlow
import kotlinx.coroutines.flow.asStateFlow
import javax.inject.Inject

data class TortureUiState(
    val sessionId: String = "",
    val currentState: String = ""
)

@HiltViewModel
class TortureViewModel @Inject constructor(
    private val tortureRepository: TortureRepository
) : ViewModel() {
    private val _uiState = MutableStateFlow(TortureUiState())
    val uiState: StateFlow<TortureUiState> = _uiState.asStateFlow()
}
