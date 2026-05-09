package com.cossacks.game.domain.repository

import com.cossacks.game.domain.model.Password

interface PasswordRepository {
    suspend fun setPassword(gameId: String, playerId: String, password: String): Password
    suspend fun getPassword(gameId: String, playerId: String): Password?
    suspend fun verifyPassword(gameId: String, playerId: String, password: String): Boolean
}
