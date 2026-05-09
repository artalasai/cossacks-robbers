package com.cossacks.game.domain.model

data class Player(
    val id: String,
    val name: String,
    val team: Team = Team.SPECTATOR,
    val status: PlayerStatus = PlayerStatus.ALIVE,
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
