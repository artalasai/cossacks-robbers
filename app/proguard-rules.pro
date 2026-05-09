# =====================
# Firebase
# =====================

# Keep Firebase services
-keep class com.google.firebase.** { *; }
-keep class com.google.android.gms.** { *; }

# Keep Firebase Auth
-keepattributes Signature
-keepattributes *Annotation*
-keep class com.firebase.** { *; }

# Keep Firebase Realtime Database model classes
-keep class com.cossacksrobbers.app.data.model.** { *; }
-keepclassmembers class com.cossacksrobbers.app.data.model.** {
    <fields>;
}

# Keep Firebase Functions
-keep class com.google.firebase.functions.** { *; }

# Keep Firebase Cloud Messaging
-keep class com.cossacksrobbers.app.service.CossacksFirebaseMessagingService { *; }

# =====================
# Kotlin Serialization
# =====================

# Keep serializable classes
-keepattributes *Annotation*, InnerClasses
-keep class kotlinx.serialization.** { *; }
-keepclassmembers class kotlinx.serialization.json.** { *; }

# Keep @Serializable annotated classes
-keep,includedescriptorclasses class com.cossacksrobbers.app.**$$serializer { *; }
-keepclassmembers class com.cossacksrobbers.app.** {
    *** Companion;
}
-keepclasseswithmembers class com.cossacksrobbers.app.** {
    kotlinx.serialization.KSerializer serializer(...);
}

# =====================
# Hilt / Dagger
# =====================

# Keep Hilt generated components
-keep class dagger.hilt.** { *; }
-keep class javax.inject.** { *; }
-keep class * extends dagger.hilt.android.internal.managers.ViewComponentManager$FragmentContextWrapper { *; }

# Keep Hilt Application
-keep class com.cossacksrobbers.app.CossacksRobbersApplication { *; }

# Keep Hilt modules
-keep @dagger.hilt.android.internal.managers.HiltWrapper class * { *; }
-keep @dagger.Module class * { *; }
-keep @dagger.Provides class * { *; }

# =====================
# Kotlin Coroutines
# =====================

-keepnames class kotlinx.coroutines.internal.MainDispatcherFactory {}
-keepnames class kotlinx.coroutines.CoroutineExceptionHandler {}
-keepclassmembers class kotlinx.coroutines.** {
    volatile <fields>;
}

# =====================
# Compose
# =====================

-keep class androidx.compose.** { *; }

# =====================
# Google Maps
# =====================

-keep class com.google.android.libraries.places.** { *; }

# =====================
# General
# =====================

# Keep enum classes
-keepclassmembers enum * {
    public static **[] values();
    public static ** valueOf(java.lang.String);
}

# Keep Parcelable implementations
-keepclassmembers class * implements android.os.Parcelable {
    public static final android.os.Parcelable$Creator CREATOR;
}

# Keep R8 full mode
-keep,allowobfuscation,allowshrinking interface retrofit2.Call
-keep,allowobfuscation,allowshrinking class retrofit2.Response
-keep,allowobfuscation,allowshrinking class kotlin.coroutines.Continuation
