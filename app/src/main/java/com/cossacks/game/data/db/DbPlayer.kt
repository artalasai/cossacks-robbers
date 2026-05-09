package com.cossacks.game.data.db

data class DbPlayer(
    val id: String = "",
    val name: String = "",
    val team: String = "SPECTATOR",
    val status: String = "ALIVE",
    val isAlive: Boolean = true,
    val isCaptured: Boolean = false,
    val capturedBy: String = "",
    val gameId: String = "",
    val lat: Double = 0.0,
    val lng: Double = 0.0,
    val accuracy: Float = 0f,
    val lastUpdated: Long = 0L,
    val joinedAt: Long = 0L
)
