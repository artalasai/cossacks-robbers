package com.cossacks.game.presentation.navigation

sealed class Routes(val route: String) {
    object Home : Routes("home")
    object CreateGame : Routes("create_game")
    object JoinGame : Routes("join_game")
    object Lobby : Routes("lobby/{gameId}") {
        fun createRoute(gameId: String) = "lobby/$gameId"
    }
    object GameMap : Routes("map/{gameId}") {
        fun createRoute(gameId: String) = "map/$gameId"
    }
    object Torture : Routes("torture/{gameId}/{tortureId}") {
        fun createRoute(gameId: String, tortureId: String) = "torture/$gameId/$tortureId"
    }
    object Password : Routes("password/{gameId}/{playerId}") {
        fun createRoute(gameId: String, playerId: String) = "password/$gameId/$playerId"
    }
    object Results : Routes("results/{gameId}") {
        fun createRoute(gameId: String) = "results/$gameId"
    }
    object Spectator : Routes("spectator/{gameId}") {
        fun createRoute(gameId: String) = "spectator/$gameId"
    }
    object Test : Routes("test")
}
