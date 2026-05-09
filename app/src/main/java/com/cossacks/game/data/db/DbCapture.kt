package com.cossacks.game.data.db

data class DbCapture(
    val id: String = "",
    val gameId: String = "",
    val captorId: String = "",
    val targetId: String = "",
    val status: String = "INITIATED",
    val timestamp: Long = 0L
)
