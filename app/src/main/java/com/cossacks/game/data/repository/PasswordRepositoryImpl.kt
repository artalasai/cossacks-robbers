package com.cossacks.game.data.repository

import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbPassword
import com.cossacks.game.domain.model.Password
import com.cossacks.game.domain.repository.PasswordRepository
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class PasswordRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : PasswordRepository {

    override suspend fun setPassword(gameId: String, playerId: String, password: String): Password {
        val pwd = Password(id = "$gameId:$playerId", gameId = gameId, playerId = playerId, password = password, createdAt = System.currentTimeMillis())
        db.setValue("passwords/$gameId/$playerId", pwd)
        return pwd
    }

    override suspend fun getPassword(gameId: String, playerId: String): Password? {
        return db.getValue("passwords/$gameId/$playerId", DbPassword::class.java)?.let {
            Password(id = it.id, gameId = it.gameId, playerId = it.playerId, password = it.password, createdAt = it.createdAt)
        }
    }

    override suspend fun verifyPassword(gameId: String, playerId: String, password: String): Boolean {
        val saved = getPassword(gameId, playerId)
        return saved?.password == password
    }
}
