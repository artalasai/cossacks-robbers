package com.cossacks.game.di

import android.content.Context
import com.cossacks.game.data.auth.FirebaseAuthDataSource
import com.cossacks.game.data.cloud.FirebaseFunctionDataSource
import com.cossacks.game.data.db.FirebaseDbDataSource
import com.cossacks.game.data.location.LocationDataSource
import com.google.android.gms.location.FusedLocationProviderClient
import com.google.firebase.auth.FirebaseAuth
import com.google.firebase.database.FirebaseDatabase
import com.google.firebase.functions.FirebaseFunctions
import dagger.Module
import dagger.Provides
import dagger.hilt.InstallIn
import dagger.hilt.android.qualifiers.ApplicationContext
import dagger.hilt.components.SingletonComponent
import javax.inject.Singleton

@Module
@InstallIn(SingletonComponent::class)
object DataSourceModule {

    @Provides @Singleton
    fun provideFirebaseAuthDataSource(firebaseAuth: FirebaseAuth): FirebaseAuthDataSource =
        FirebaseAuthDataSource(firebaseAuth)

    @Provides @Singleton
    fun provideLocationDataSource(fusedLocationClient: FusedLocationProviderClient, @ApplicationContext context: Context): LocationDataSource =
        LocationDataSource(fusedLocationClient, context)

    @Provides @Singleton
    fun provideFirebaseDbDataSource(database: FirebaseDatabase): FirebaseDbDataSource =
        FirebaseDbDataSource(database)

    @Provides @Singleton
    fun provideFirebaseFunctionDataSource(functions: FirebaseFunctions): FirebaseFunctionDataSource =
        FirebaseFunctionDataSource(functions)
}
