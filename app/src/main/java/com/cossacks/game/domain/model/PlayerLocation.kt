package com.cossacks.game.domain.model

data class PlayerLocation(
    val id: String,
    val gameId: String,
    val playerId: String,
    val lat: Double,
    val lng: Double,
    val accuracy: Float = 0f,
    val timestamp: Long = 0L
)
