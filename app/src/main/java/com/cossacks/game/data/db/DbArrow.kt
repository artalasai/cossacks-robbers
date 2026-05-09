package com.cossacks.game.data.db

data class DbArrow(
    val id: String = "",
    val gameId: String = "",
    val playerId: String = "",
    val lat: Double = 0.0,
    val lng: Double = 0.0,
    val bearing: Float = 0f,
    val isFake: Boolean = false,
    val createdAt: Long = 0L,
    val expiresAt: Long = 0L
)
