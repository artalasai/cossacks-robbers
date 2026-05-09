package com.cossacks.game.domain.model

data class Password(
    val id: String,
    val gameId: String,
    val playerId: String,
    val password: String = "",
    val createdAt: Long = 0L
)
