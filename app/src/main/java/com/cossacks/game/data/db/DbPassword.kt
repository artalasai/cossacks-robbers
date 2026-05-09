package com.cossacks.game.data.db

data class DbPassword(
    val id: String = "",
    val gameId: String = "",
    val playerId: String = "",
    val password: String = "",
    val createdAt: Long = 0L
)
