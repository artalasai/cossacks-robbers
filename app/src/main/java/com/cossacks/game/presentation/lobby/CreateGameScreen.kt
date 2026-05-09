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
fun CreateGameScreen(
    navController: NavController,
    viewModel: CreateGameViewModel = hiltViewModel()
) {
    val uiState by viewModel.uiState.collectAsState()

    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Создать игру", style = MaterialTheme.typography.headlineMedium)
        Spacer(Modifier.height(24.dp))
        OutlinedTextField(
            value = uiState.gameName,
            onValueChange = viewModel::onNameChanged,
            label = { Text("Название игры") },
            singleLine = true,
            modifier = Modifier.fillMaxWidth()
        )
        Spacer(Modifier.height(24.dp))
        Button(
            onClick = { viewModel.createGame("host_placeholder") { gameId ->
                navController.navigate(Routes.Lobby.createRoute(gameId))
            }},
            enabled = !uiState.isLoading
        ) {
            Text(if (uiState.isLoading) "..." else "Создать")
        }
    }
}
