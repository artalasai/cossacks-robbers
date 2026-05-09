package com.cossacks.game.data.auth

import com.google.firebase.auth.FirebaseAuth
import com.google.firebase.auth.FirebaseUser
import kotlinx.coroutines.tasks.await
import javax.inject.Inject
import javax.inject.Singleton

@Singleton
class FirebaseAuthDataSource @Inject constructor(
    private val firebaseAuth: FirebaseAuth
) {
    fun getCurrentUser(): FirebaseUser? = firebaseAuth.currentUser

    suspend fun signInAnonymously(): FirebaseUser? {
        val result = firebaseAuth.signInAnonymously().await()
        return result.user
    }

    fun isSignedIn(): Boolean = firebaseAuth.currentUser != null
}
