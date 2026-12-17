plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

android {
    namespace = "com.pojinc.app"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.pojinc.app"
        minSdk = 23
        targetSdk = 35
        versionCode = 1
        versionName = "0.6.0"
        buildConfigField("String", "POJINC_BASE_URL", "\"https://pojinc.onrender.com\"")
    }

    buildFeatures { buildConfig = true }
    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }
    kotlinOptions { jvmTarget = "17" }
}
