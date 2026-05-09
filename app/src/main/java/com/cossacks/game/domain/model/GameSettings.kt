package com.cossacks.game.domain.model

data class GameSettings(
    val mode: GameMode = GameMode.STANDARD,
    val maxPlayers: Int = 10,
    val captureRadiusMeters: Double = 50.0,
    val gameDurationMinutes: Int = 60,
    val teamAssignment: Boolean = true
)
