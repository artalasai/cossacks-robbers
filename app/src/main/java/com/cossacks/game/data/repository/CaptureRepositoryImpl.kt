package com.cossacks.game.data.repository

import com.cossacks.game.data.db.DbMapper.toDb
import com.cossacks.game.data.db.DbMapper.toDomain
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.db.DbCapture
import com.cossacks.game.domain.model.Capture
import com.cossacks.game.domain.model.CaptureStatus
import com.cossacks.game.domain.repository.CaptureRepository
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.map
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class CaptureRepositoryImpl @Inject constructor(
    private val db: FirebaseDbDataSource
) : CaptureRepository {

    override suspend fun initiateCapture(gameId: String, captorId: String, targetId: String): Capture {
        val id = db.pushValue("captures/$gameId", emptyMap<String, Any>())
        val capture = Capture(id = id, gameId = gameId, captorId = captorId, targetId = targetId)
        db.setValue("captures/$gameId/$id", capture.toDb())
        return capture
    }

    override suspend fun confirmCapture(captureId: String) {
        // db.setValue("captures/$captureId/status", CaptureStatus.CONFIRMED.name)
    }

    override suspend fun escapeCapture(captureId: String) { }

    override fun observeCaptures(gameId: String): Flow<List<Capture>> {
        return db.observeList("captures/$gameId", DbCapture::class.java).map { list ->
            list.map { it.toDomain() }
        }
    }
}
