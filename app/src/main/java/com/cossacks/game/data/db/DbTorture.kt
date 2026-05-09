package com.cossacks.game.data.db

data class DbTorture(
    val id: String = "",
    val gameId: String = "",
    val robberId: String = "",
    val targetLetter: String = "",
    val currentState: String = "",
    val attempts: Int = 0,
    val maxAttempts: Int = 6,
    val status: String = "ACTIVE"
)
