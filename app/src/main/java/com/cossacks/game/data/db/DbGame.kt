package com.cossacks.game.data.db

data class DbGame(
    val id: String = "",
    val name: String = "",
    val code: String = "",
    val status: String = "CREATED",
    val mode: String = "STANDARD",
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
