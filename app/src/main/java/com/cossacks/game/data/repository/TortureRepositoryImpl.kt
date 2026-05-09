package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbTorture
import com.cossacks.game.domain.model.TortureSession
import com.cossacks.game.domain.model.TortureStatus
import com.cossacks.game.domain.repository.TortureRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class TortureRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : TortureRepository {

    override suspend fun startTorture(gameId: String, robberId: String, letterIndex: Int): TortureSession {
        val id = db.pushValue("tortures/$gameId", emptyMap<String, Any>())
        val session = TortureSession(id = id, gameId = gameId, robberId = robberId, targetLetter = ('А' + (letterIndex % 33)))
        db.setValue("tortures/$gameId/$id", session.toDb())
        return session
    }

    override suspend fun answerTorture(gameId: String, tortureId: String, letter: String): TortureSession {
        val session = db.getValue("tortures/$gameId/$tortureId", DbTorture::class.java)?.toDomain()
            ?: return TortureSession(id = "", gameId = gameId, robberId = "")
        val updated = session.copy(attempts = session.attempts + 1)
        db.setValue("tortures/$gameId/$tortureId", updated.toDb())
        return updated
    }

    override fun observePlayerTorture(gameId: String, playerId: String): Flow<TortureSession?> {
        return db.observeList("tortures/$gameId", DbTorture::class.java).map { list ->
            list.find { it.robberId == playerId }?.toDomain()
        }
    }
}
