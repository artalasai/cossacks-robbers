package com.cossacks.game.presentation.torture

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.hilt.navigation.compose.hiltViewModel
import androidx.navigation.NavController

@Composable
fun TortureScreen(
    navController: NavController,
    gameId: String,
    tortureId: String,
    viewModel: TortureViewModel = hiltViewModel()
) {
    Box(modifier = Modifier.fillMaxSize(), contentAlignment = Alignment.Center) {
        Text("Пытка $tortureId", style = MaterialTheme.typography.headlineMedium)
    }
}
