package com.cossacks.game.presentation.lobby

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController
import com.cossacks.game.presentation.navigation.Routes

@Composable
fun LobbyScreen(
    navController: NavController,
    gameId: String,
    viewModel: LobbyViewModel = hiltViewModel()
) {
    LaunchedEffect(gameId) { viewModel.init(gameId) }
    val uiState by viewModel.uiState.collectAsState()

    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally
    ) {
        Text("Лобби", style = MaterialTheme.typography.headlineMedium)
        Spacer(Modifier.height(16.dp))
        Text("ID игры: $gameId")
        Spacer(Modifier.height(16.dp))
        uiState.players.forEach { player ->
            Text("- $player")
        }
        Spacer(Modifier.height(24.dp))
        Button(onClick = { navController.navigate(Routes.GameMap.createRoute(gameId)) }) {
            Text("Начать игру")
        }
    }
}
