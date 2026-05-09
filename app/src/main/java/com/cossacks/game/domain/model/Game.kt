package com.cossacks.game.domain.model

data class Game(
    val id: String,
    val name: String,
    val code: String,
    val status: GameStatus = GameStatus.CREATED,
    val mode: GameMode = GameMode.STANDARD,
    val maxPlayers: Int = 10,
    val captureRadiusMeters: Double = 50.0,
    val gameDurationMinutes: Int = 60,
    val teamAssignment: Boolean = true,
    val hostId: String = "",
    val teamCossacks: List<String> = emptyList(),
    val teamRobbers: List<String> = emptyList(),
    val createdAt: Long = 0L,
    val updatedAt: Long = 0L
)
