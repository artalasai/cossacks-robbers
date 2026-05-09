package com.cossacks.game.data.db

data class DbLocation(
    val id: String = "",
    val gameId: String = "",
    val playerId: String = "",
    val lat: Double = 0.0,
    val lng: Double = 0.0,
    val accuracy: Float = 0f,
    val timestamp: Long = 0L
)
