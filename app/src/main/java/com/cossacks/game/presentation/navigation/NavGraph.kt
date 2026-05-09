package com.cossacks.game.presentation.navigation

import androidx.compose.runtime.Composable
import androidx.navigation.NavHostController
import androidx.navigation.NavType
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.navArgument
import com.cossacks.game.presentation.home.HomeScreen
import com.cossacks.game.presentation.lobby.LobbyScreen
import com.cossacks.game.presentation.lobby.CreateGameScreen
import com.cossacks.game.presentation.lobby.JoinGameScreen
import com.cossacks.game.presentation.map.GameMapScreen
import com.cossacks.game.presentation.torture.TortureScreen
import com.cossacks.game.presentation.password.PasswordScreen
import com.cossacks.game.presentation.results.ResultsScreen
import com.cossacks.game.presentation.spectator.SpectatorScreen
import com.cossacks.game.presentation.test.TestScreen

@Composable
fun NavGraph(navController: NavHostController) {
    NavHost(navController = navController, startDestination = Routes.Home.route) {
        composable(Routes.Home.route) { HomeScreen(navController) }

        composable(Routes.CreateGame.route) { CreateGameScreen(navController) }

        composable(Routes.JoinGame.route) { JoinGameScreen(navController) }

        composable(
            route = Routes.Lobby.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            LobbyScreen(navController, gameId)
        }

        composable(
            route = Routes.GameMap.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            GameMapScreen(navController, gameId)
        }

        composable(
            route = Routes.Torture.route,
            arguments = listOf(
                navArgument("gameId") { type = NavType.StringType },
                navArgument("tortureId") { type = NavType.StringType }
            )
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            val tortureId = backStackEntry.arguments?.getString("tortureId") ?: return@composable
            TortureScreen(navController, gameId, tortureId)
        }

        composable(
            route = Routes.Password.route,
            arguments = listOf(
                navArgument("gameId") { type = NavType.StringType },
                navArgument("playerId") { type = NavType.StringType }
            )
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            val playerId = backStackEntry.arguments?.getString("playerId") ?: return@composable
            PasswordScreen(navController, gameId, playerId)
        }

        composable(
            route = Routes.Results.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            ResultsScreen(navController, gameId)
        }

        composable(
            route = Routes.Spectator.route,
            arguments = listOf(navArgument("gameId") { type = NavType.StringType })
        ) { backStackEntry ->
            val gameId = backStackEntry.arguments?.getString("gameId") ?: return@composable
            SpectatorScreen(navController, gameId)
        }

        composable(Routes.Test.route) { TestScreen(navController) }
    }
}
