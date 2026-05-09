package com.cossacks.game.presentation.home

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
fun HomeScreen(
    navController: NavController,
    viewModel: HomeViewModel = hiltViewModel()
) {
    val uiState by viewModel.uiState.collectAsState()

    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Казаки-Разбойники", style = MaterialTheme.typography.headlineLarge)
        Spacer(Modifier.height(32.dp))

        if (!uiState.isRegistered) {
            OutlinedTextField(
                value = uiState.nickname,
                onValueChange = viewModel::onNicknameChanged,
                label = { Text("Никнейм") },
                singleLine = true,
                modifier = Modifier.fillMaxWidth()
            )
            Spacer(Modifier.height(16.dp))
            Button(
                onClick = { viewModel.registerUser { } },
                enabled = uiState.nickname.isNotBlank() && !uiState.isLoading,
                modifier = Modifier.fillMaxWidth()
            ) {
                Text(if (uiState.isLoading) "..." else "Зарегистрироваться")
            }
        }

        Spacer(Modifier.height(24.dp))
        Button(onClick = { navController.navigate(Routes.CreateGame.route) }, modifier = Modifier.fillMaxWidth()) {
            Text("Создать игру")
        }
        Spacer(Modifier.height(8.dp))
        Button(onClick = { navController.navigate(Routes.JoinGame.route) }, modifier = Modifier.fillMaxWidth()) {
            Text("Присоединиться")
        }
        Spacer(Modifier.height(8.dp))
        OutlinedButton(onClick = { navController.navigate(Routes.Test.route) }, modifier = Modifier.fillMaxWidth()) {
            Text("Тест карты")
        }
    }
}
