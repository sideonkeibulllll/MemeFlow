package com.meme.random.data

import android.content.Context
import android.content.SharedPreferences
import com.meme.random.theme.DEFAULT_ACCENT
import com.meme.random.theme.ModeSetting
import org.json.JSONObject

/**
 * 持久化层：键名沿用旧版 localStorage 的六个 key，外加外观主题。
 * 读写全部 try/catch，解析失败回退空对象/默认值。
 */
class Store(context: Context) {
    private val prefs: SharedPreferences =
        context.applicationContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)

    fun loadWeights(): MutableMap<String, Int> = try {
        prefs.getString("meme-weights", null)?.let { JsonCodec.weightsFromJson(JSONObject(it)) } ?: LinkedHashMap()
    } catch (e: Exception) {
        LinkedHashMap()
    }

    fun saveWeights(map: Map<String, Int>) {
        try {
            prefs.edit().putString("meme-weights", JsonCodec.weightsToJson(map).toString()).apply()
        } catch (_: Exception) {
        }
    }

    fun loadTags(): MutableMap<String, MemeTag> = try {
        prefs.getString("meme-tags", null)?.let { JsonCodec.tagsFromJson(JSONObject(it)) } ?: LinkedHashMap()
    } catch (e: Exception) {
        LinkedHashMap()
    }

    fun saveTags(map: Map<String, MemeTag>) {
        try {
            prefs.edit().putString("meme-tags", JsonCodec.tagsToJson(map).toString()).apply()
        } catch (_: Exception) {
        }
    }

    fun loadUsage(): MutableMap<String, MemeUsage> = try {
        prefs.getString("meme-usage", null)?.let { JsonCodec.usageFromJson(JSONObject(it)) } ?: LinkedHashMap()
    } catch (e: Exception) {
        LinkedHashMap()
    }

    fun saveUsage(map: Map<String, MemeUsage>) {
        try {
            prefs.edit().putString("meme-usage", JsonCodec.usageToJson(map).toString()).apply()
        } catch (_: Exception) {
        }
    }

    fun loadStarred(): MutableSet<String> = try {
        prefs.getString("meme-starred", null)?.let { JsonCodec.starredFromJson(JSONObject(it)) } ?: LinkedHashSet()
    } catch (e: Exception) {
        LinkedHashSet()
    }

    fun saveStarred(set: Set<String>) {
        try {
            prefs.edit().putString("meme-starred", JsonCodec.starredToJson(set).toString()).apply()
        } catch (_: Exception) {
        }
    }

    fun loadGridConfig(): GridConfig = try {
        prefs.getString("meme-grid-config", null)?.let {
            val o = JSONObject(it)
            GridConfig(o.optInt("rows", 1).let { r -> if (r <= 0) 1 else r }, o.optInt("cols", 1).let { c -> if (c <= 0) 1 else c })
        } ?: GridConfig()
    } catch (e: Exception) {
        GridConfig()
    }

    fun saveGridConfig(config: GridConfig) {
        try {
            val o = JSONObject().put("rows", config.rows).put("cols", config.cols)
            prefs.edit().putString("meme-grid-config", o.toString()).apply()
        } catch (_: Exception) {
        }
    }

    fun loadShowCellInfo(): Boolean = try {
        prefs.getString("meme-show-cell-info", "0") == "1"
    } catch (e: Exception) {
        false
    }

    fun saveShowCellInfo(on: Boolean) {
        try {
            prefs.edit().putString("meme-show-cell-info", if (on) "1" else "0").apply()
        } catch (_: Exception) {
        }
    }

    fun loadAccent(): String = prefs.getString("theme-accent", DEFAULT_ACCENT.id) ?: DEFAULT_ACCENT.id

    fun saveAccent(id: String) {
        prefs.edit().putString("theme-accent", id).apply()
    }

    fun loadMode(): ModeSetting = when (prefs.getString("theme-mode", "light")) {
        "dark" -> ModeSetting.Dark
        "system" -> ModeSetting.System
        else -> ModeSetting.Light
    }

    fun saveMode(mode: ModeSetting) {
        val key = when (mode) {
            ModeSetting.Light -> "light"
            ModeSetting.Dark -> "dark"
            ModeSetting.System -> "system"
        }
        prefs.edit().putString("theme-mode", key).apply()
    }

    // ---- 出厂图同步状态（与旧版一致） ----
    fun assetsHash(): String = prefs.getString("assets_hash_v3", "") ?: ""

    fun saveAssetsState(hash: String) {
        prefs.edit().putString("assets_hash_v3", hash).putBoolean("assets_copied", true).apply()
    }

    companion object {
        const val PREFS_NAME = "memeflow"
    }
}
