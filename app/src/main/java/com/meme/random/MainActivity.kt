package com.meme.random

import android.content.Intent
import android.os.Build
import android.os.Bundle
import android.util.Log
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.enableEdgeToEdge
import androidx.core.content.pm.ShortcutInfoCompat
import androidx.core.content.pm.ShortcutManagerCompat
import androidx.core.graphics.drawable.IconCompat
import coil.ImageLoader
import coil.decode.GifDecoder
import coil.decode.ImageDecoderDecoder
import coil.memory.MemoryCache
import com.meme.random.data.MemeFiles
import com.meme.random.ui.MemeFlowApp
import com.meme.random.ui.MemeFlowController

class MainActivity : ComponentActivity() {
    private lateinit var files: MemeFiles
    private lateinit var controller: MemeFlowController
    private lateinit var imageLoader: ImageLoader

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        enableEdgeToEdge()

        files = MemeFiles(applicationContext)
        imageLoader = ImageLoader.Builder(applicationContext)
            .components {
                if (Build.VERSION.SDK_INT >= 28) {
                    add(ImageDecoderDecoder.Factory())
                } else {
                    add(GifDecoder.Factory())
                }
            }
            .memoryCache {
                MemoryCache.Builder(applicationContext)
                    .maxSizePercent(0.25)
                    .build()
            }
            .crossfade(false)
            .build()
        controller = MemeFlowController(applicationContext, files, imageLoader)

        setContent {
            MemeFlowApp(controller)
        }

        // 每次启动都做一次增量同步（内部按 memes.json 指纹判断，没变立刻返回），再检查内嵌 Lite 包
        Thread {
            createShareShortcut()
            val copied = files.syncAssets()
            if (copied > 0) {
                runOnUiThread { controller.onLibrarySynced() }
            }
            files.installLiteIfNeeded()
        }.start()

        handleShareIntent(intent)
    }

    override fun onNewIntent(intent: Intent) {
        super.onNewIntent(intent)
        setIntent(intent)
        handleShareIntent(intent)
    }

    private fun handleShareIntent(intent: Intent?) {
        if (intent == null) return
        val action = intent.action
        if (action != Intent.ACTION_SEND && action != Intent.ACTION_SEND_MULTIPLE) return
        val type = intent.type
        if (type == null || !type.startsWith("image/")) return
        Thread {
            val count = files.handleShareIntent(intent)
            if (count > 0) {
                Log.d(MemeFiles.TAG, "成功保存 $count 张分享图片")
                runOnUiThread { controller.onShareReceived() }
            }
        }.start()
    }

    private fun createShareShortcut() {
        try {
            val shortcut = ShortcutInfoCompat.Builder(this, "meme_share_shortcut")
                .setShortLabel("添加到Meme")
                .setLongLabel("添加图片到Meme库")
                .setIcon(IconCompat.createWithResource(this, android.R.drawable.ic_menu_add))
                .setCategories(setOf("com.meme.random.category.SHARE_TARGET"))
                .build()
            ShortcutManagerCompat.setDynamicShortcuts(this, listOf(shortcut))
            Log.d(MemeFiles.TAG, "已创建分享快捷方式")
        } catch (e: Exception) {
            Log.e(MemeFiles.TAG, "创建分享快捷方式失败: ${e.message}")
        }
    }
}
