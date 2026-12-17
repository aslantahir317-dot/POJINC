package com.pojinc.app

import android.app.Activity
import android.os.Bundle
import android.webkit.WebChromeClient
import android.webkit.WebResourceRequest
import android.webkit.WebView
import android.webkit.WebViewClient
import android.view.View
import android.widget.LinearLayout
import android.widget.TextView
import android.widget.Button
import android.graphics.Color
import android.view.Gravity

class MainActivity : Activity() {
    private lateinit var web: WebView
    private lateinit var root: LinearLayout

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        root = LinearLayout(this).apply {
            orientation = LinearLayout.VERTICAL
            setBackgroundColor(Color.rgb(12, 16, 34))
        }
        web = WebView(this).apply {
            settings.javaScriptEnabled = true
            settings.domStorageEnabled = true
            settings.allowFileAccess = false
            settings.allowContentAccess = false
            webViewClient = object : WebViewClient() {
                override fun shouldOverrideUrlLoading(view: WebView?, request: WebResourceRequest?): Boolean {
                    val url = request?.url ?: return true
                    return url.scheme != "https" || url.host != "pojinc.onrender.com"
                }
                override fun onReceivedError(view: WebView?, request: WebResourceRequest?, error: android.webkit.WebResourceError?) {
                    if (request?.isForMainFrame == true) showOffline()
                }
            }
            webChromeClient = WebChromeClient()
        }
        root.addView(web, LinearLayout.LayoutParams(-1, -1))
        setContentView(root)
        web.loadUrl(BuildConfig.POJINC_BASE_URL)
    }

    private fun showOffline() {
        runOnUiThread {
            root.removeAllViews()
            val message = TextView(this).apply {
                text = "POJINC sunucusuna ulaşılamadı.\nİnternet bağlantını ve bulut sunucusunun durumunu kontrol et."
                setTextColor(Color.WHITE)
                textSize = 18f
                gravity = Gravity.CENTER
                setPadding(32, 24, 32, 24)
            }
            val retry = Button(this).apply {
                text = "Yeniden dene"
                setOnClickListener {
                    root.removeAllViews()
                    root.addView(web, LinearLayout.LayoutParams(-1, -1))
                    web.loadUrl(BuildConfig.POJINC_BASE_URL)
                }
            }
            root.addView(message, LinearLayout.LayoutParams(-1, 0, 1f))
            root.addView(retry, LinearLayout.LayoutParams(-1, -2))
        }
    }

    @Deprecated("Deprecated in Android")
    override fun onBackPressed() {
        if (::web.isInitialized && web.canGoBack()) web.goBack() else super.onBackPressed()
    }

    override fun onDestroy() {
        if (::web.isInitialized) web.destroy()
        super.onDestroy()
    }
}
