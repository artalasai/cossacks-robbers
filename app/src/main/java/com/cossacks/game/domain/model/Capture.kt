package com.cossacks.game.domain.model

data class Capture(
    val id: String,
    val gameId: String,
    val captorId: String,
    val targetId: String,
    val status: CaptureStatus = CaptureStatus.INITIATED,
    val timestamp: Long = 0L
)
