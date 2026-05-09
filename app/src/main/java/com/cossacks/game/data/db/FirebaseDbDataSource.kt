package com.cossacks.game.data.db

import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.database.DataSnapshot
import com.google.firebase.database.DatabaseReference
import com.google.firebase.database.getValue
import kotlinx.coroutines.channels.awaitClose
import kotlinx.coroutines.flow.Flow
import kotlinx.coroutines.flow.callbackFlow
import kotlinx.coroutines.tasks.await
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class FirebaseDbDataSource @Inject constructor(
    private val database: FirebaseDatabase
) {
    fun ref(path: String): DatabaseReference = database.getReference(path)

    suspend fun <T> setValue(path: String, value: T) {
        ref(path).setValue(value).await()
    }

    suspend fun <T> pushValue(path: String, value: T): String {
        val pushRef = ref(path).push()
        pushRef.setValue(value).await()
        return pushRef.key ?: ""
    }

    suspend fun removeValue(path: String) {
        ref(path).removeValue().await()
    }

    suspend fun <T> getValue(path: String, clazz: Class<T>): T? {
        val snapshot = ref(path).get().await()
        return snapshot.getValue(clazz)
    }

    fun <T> observeList(path: String, clazz: Class<T>): Flow<List<T>> = callbackFlow {
        val listener = ref(path).addValueEventListener(object : com.google.firebase.database.ValueEventListener {
            override fun onDataChange(snapshot: DataSnapshot) {
                val items = snapshot.children.mapNotNull { it.getValue(clazz) }
                trySend(items)
            }
            override fun onCancelled(error: com.google.firebase.database.DatabaseError) {
                close(error.toException())
            }
        })
        awaitClose { ref(path).removeEventListener(listener) }
    }
}
