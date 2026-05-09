package com.cossacks.game.presentation.results

import androidx.compose.foundation.layout.*
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.navigation.NavController
import com.cossacks.game.presentation.navigation.Routes

@Composable
fun ResultsScreen(navController: NavController, gameId: String) {
    Column(
        modifier = Modifier.fillMaxSize().padding(24.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
        verticalArrangement = Arrangement.Center
    ) {
        Text("Результаты", style = MaterialTheme.typography.headlineLarge)
        Spacer(Modifier.height(24.dp))
        Button(onClick = { navController.navigate(Routes.Home.route) { popUpTo(Routes.Home.route) } }) {
            Text("На главную")
        }
    }
}
