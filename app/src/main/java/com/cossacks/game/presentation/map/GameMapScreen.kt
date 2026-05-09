package com.cossacks.game.presentation.map

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController

@Composable
fun GameMapScreen(
    navController: NavController,
    gameId: String,
    viewModel: GameMapViewModel = hiltViewModel()
) {
    LaunchedEffect(gameId) { viewModel.init(gameId) }
    val uiState by viewModel.uiState.collectAsState()

    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Column(horizontalAlignment = Alignment.CenterHorizontally) {
            Text("Карта игры", style = MaterialTheme.typography.headlineMedium)
            Spacer(Modifier.height(16.dp))
            Text("Игроков на карте: ${uiState.playerCount}")
            Spacer(Modifier.height(16.dp))
            Text("(здесь будет osmdroid карта)")
        }
    }
}
