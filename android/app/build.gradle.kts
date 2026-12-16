plugins { id("com.android.application") }

android {
    namespace = "com.pojinc.ai"
    compileSdk = 35

    defaultConfig {
        applicationId = "com.pojinc.ai"
        minSdk = 23
        targetSdk = 28
        versionCode = 4
        versionName = "0.4.0"
    }
}

dependencies {
    implementation("androidx.appcompat:appcompat:1.7.0")
    implementation("com.google.android.material:material:1.12.0")
    implementation("androidx.webkit:webkit:1.12.1")
}
