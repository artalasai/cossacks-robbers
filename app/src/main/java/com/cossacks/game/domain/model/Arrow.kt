package com.cossacks.game.domain.model

data class Arrow(
    val id: String,
    val gameId: String,
    val playerId: String,
    val lat: Double,
    val lng: Double,
    val bearing: Float = 0f,
    val isFake: Boolean = false,
    val createdAt: Long = 0L,
    val expiresAt: Long = 0L
)
