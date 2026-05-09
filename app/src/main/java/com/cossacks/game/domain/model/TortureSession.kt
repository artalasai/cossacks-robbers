package com.cossacks.game.domain.model

data class TortureSession(
    val id: String,
    val gameId: String,
    val robberId: String,
    val targetLetter: Char = '?',
    val currentState: String = "",
    val attempts: Int = 0,
    val maxAttempts: Int = 6,
    val status: TortureStatus = TortureStatus.ACTIVE
)
