package com.cossacks.game.data.cloud

import com.google.firebase.functions.FirebaseFunctions
import kotlinx.coroutines.tasks.await
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class FirebaseFunctionDataSource @Inject constructor(
    private val functions: FirebaseFunctions
) {
    suspend fun call(name: String, data: Map<String, Any?>): Map<String, Any?>? {
        val result = functions.getHttpsCallable(name).call(data).await()
        return result.getData() as? Map<String, Any?>
    }
}
