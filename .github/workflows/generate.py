import os

files = {
"settings.gradle": """pluginManagement {
    repositories { google(); mavenCentral(); gradlePluginPortal() }
}
dependencyResolutionManagement {
    repositoriesMode.set(RepositoriesMode.FAIL_ON_PROJECT_REPOS)
    repositories { google(); mavenCentral() }
}
rootProject.name = "SKterence"
include ':app'
""",
"build.gradle": """plugins {
    id 'com.android.application' version '8.2.2' apply false
    id 'com.android.library' version '8.2.2' apply false
}
""",
"gradle.properties": """org.gradle.jvmargs=-Xmx2048m -Dfile.encoding=UTF-8
android.useAndroidX=true
android.enableJetifier=true
""",
"app/build.gradle": """plugins { id 'com.android.application' }
android {
    namespace 'com.sk.terence'
    compileSdk 34
    defaultConfig {
        applicationId "com.sk.terence"
        minSdk 21
        targetSdk 34
        versionCode 1
        versionName "1.0"
    }
    compileOptions {
        sourceCompatibility JavaVersion.VERSION_17
        targetCompatibility JavaVersion.VERSION_17
    }
}
dependencies {
    implementation 'androidx.core:core-ktx:1.12.0'
    implementation 'androidx.appcompat:appcompat:1.6.1'
    implementation 'com.google.android.material:material:1.11.0'
}
""",
"app/src/main/AndroidManifest.xml": """<?xml version="1.0" encoding="utf-8"?>
<manifest xmlns:android="http://schemas.android.com/apk/res/android">
    <uses-permission android:name="android.permission.SYSTEM_ALERT_WINDOW"/>
    <uses-permission android:name="android.permission.FOREGROUND_SERVICE"/>
    <application
        android:allowBackup="true"
        android:icon="@mipmap/ic_launcher"
        android:label="SK terence"
        android:theme="@style/Theme.MaterialComponents.DayNight.NoActionBar">
        <activity android:name=".MainActivity" android:exported="true">
            <intent-filter>
                <action android:name="android.intent.action.MAIN"/>
                <category android:name="android.intent.category.LAUNCHER"/>
            </intent-filter>
        </activity>
        <service android:name=".FloatingService" android:exported="false"/>
    </application>
</manifest>
""",
"app/src/main/java/com/sk/terence/MainActivity.kt": """package com.sk.terence
import android.content.Intent
import android.os.Bundle
import androidx.appcompat.app.AppCompatActivity
class MainActivity : AppCompatActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContentView(R.layout.activity_main)
        findViewById<android.widget.Button>(R.id.btnStart).setOnClickListener {
            startService(Intent(this, FloatingService::class.java))
        }
    }
}
""",
"app/src/main/java/com/sk/terence/FloatingService.kt": """package com.sk.terence
import android.app.Service
import android.content.Intent
import android.graphics.PixelFormat
import android.os.IBinder
import android.view.Gravity
import android.view.LayoutInflater
import android.view.MotionEvent
import android.view.View
import android.view.WindowManager
class FloatingService : Service() {
    private lateinit var wm: WindowManager
    private lateinit var circle: View
    private var menu: View? = null
    override fun onBind(intent: Intent?): IBinder? = null
    override fun onCreate() {
        wm = getSystemService(WINDOW_SERVICE) as WindowManager
        val lp = WindowManager.LayoutParams(
            WindowManager.LayoutParams.WRAP_CONTENT,
            WindowManager.LayoutParams.WRAP_CONTENT,
            WindowManager.LayoutParams.TYPE_APPLICATION_OVERLAY,
            WindowManager.LayoutParams.FLAG_NOT_FOCUSABLE,
            PixelFormat.TRANSLUCENT
        )
        lp.gravity = Gravity.TOP or Gravity.START
        lp.x = 100; lp.y = 300
        circle = LayoutInflater.from(this).inflate(R.layout.circle_button, null)

circle.setOnTouchListener(object : View.OnTouchListener {
            var dx = 0f; var dy = 0f; var moved = false
            override fun onTouch(v: View, e: MotionEvent): Boolean {
                when (e.action) {
                    MotionEvent.ACTION_DOWN -> { dx = e.rawX - lp.x; dy = e.rawY - lp.y; moved = false }
                    MotionEvent.ACTION_MOVE -> { lp.x = (e.rawX - dx).toInt(); lp.y = (e.rawY - dy).toInt(); wm.updateViewLayout(circle, lp); moved = true }
                    MotionEvent.ACTION_UP -> { if (!moved) v.performClick() }
                }
                return true
            }
        })
        circle.setOnClickListener { toggleMenu(lp) }
        wm.addView(circle, lp)
    }
    private fun toggleMenu(lp: WindowManager.LayoutParams) {
        if (menu != null) {
            menu?.let { wm.removeView(it) }
            menu = null
            return
        }
        menu = LayoutInflater.from(this).inflate(R.layout.overlay_menu, null)
        wm.addView(menu, lp)
    }
}
""",
"app/src/main/res/layout/activity_main.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="match_parent"
    android:layout_height="match_parent"
    android:orientation="vertical"
    android:gravity="center"
    android:background="#0D0D12">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
        android:text="SK terence" android:textColor="#FFFFFF" android:textSize="28sp"/>
    <Button android:id="@+id/btnStart" android:layout_width="match_parent"
        android:layout_height="56dp" android:text="Активировать"/>
</LinearLayout>
""",
"app/src/main/res/layout/circle_button.xml": """<?xml version="1.0" encoding="utf-8"?>
<FrameLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="60dp" android:layout_height="60dp">
    <ImageView android:layout_width="match_parent" android:layout_height="match_parent"
        android:background="@drawable/circle_bg"/>
</FrameLayout>
""",
"app/src/main/res/layout/overlay_menu.xml": """<?xml version="1.0" encoding="utf-8"?>
<LinearLayout xmlns:android="http://schemas.android.com/apk/res/android"
    android:layout_width="260dp" android:layout_height="wrap_content"
    android:orientation="vertical" android:background="#16161F" android:padding="16dp">
    <TextView android:layout_width="wrap_content" android:layout_height="wrap_content"
        android:text="SK PRO" android:textColor="#FFFFFF" android:textSize="18sp"/>
</LinearLayout>
""",
"app/src/main/res/drawable/circle_bg.xml": """<?xml version="1.0" encoding="utf-8"?>
<shape xmlns:android="http://schemas.android.com/apk/res/android" android:shape="oval">
    <gradient android:startColor="#FF2D55" android:endColor="#7B2FFF" android:angle="45"/>
</shape>
"""
}

for path, content in files.items():
    os.makedirs(os.path.dirname(path), exist_ok=True) if os.path.dirname(path) else None
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
print("Project files created!")
