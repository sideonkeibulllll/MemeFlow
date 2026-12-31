package com.meme.random.data

import android.content.Context
import android.content.SharedPreferences
import com.meme.random.theme.DEFAULT_ACCENT
import com.meme.random.theme.ModeSetting
import org.json.JSONObject
import java.io.File

/**
 * 持久化层：键名沿用旧版 localStorage 的六个 key，外加外观主题。
 * tags 数据量最大（约 2000 条 AI 标注），单独存文件，避免每次读 SharedPreferences 都解析整包 XML。
 * 读写全部 try/catch，解析失败回退空对象/默认值。
 */
class Store(context: Context) {
    private val appContext = context.applicationContext
    private val prefs: SharedPreferences =
        appContext.getSharedPreferences(PREFS_NAME, Context.MODE_PRIVATE)
    private val tagsFile: File = File(appContext.filesDir, "meme-tags.json")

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

    fun loadTags(): MutableMap<String, MemeTag> {
        readTagsFromFile()?.let { return it }
        val legacy = try {
            prefs.getString("meme-tags", null)
        } catch (_: Exception) {
            null
        } ?: return LinkedHashMap()
        val parsed = try {
            JsonCodec.tagsFromJson(JSONObject(legacy))
        } catch (_: Exception) {
            return LinkedHashMap()
        }
        saveTags(parsed)
        if (tagsFile.exists()) {
            prefs.edit().remove("meme-tags").apply()
        }
        return parsed
    }

    private fun readTagsFromFile(): MutableMap<String, MemeTag>? = try {
        if (tagsFile.exists()) {
            JsonCodec.tagsFromJson(JSONObject(tagsFile.readText(Charsets.UTF_8)))
        } else {
            null
        }
    } catch (_: Exception) {
        null
    }

    /** 同步写文件；调用方负责放到 IO 线程。加锁避免并发写同一个临时文件。 */
    @Synchronized
    fun saveTags(map: Map<String, MemeTag>) {
        try {
            val text = JsonCodec.tagsToJson(map).toString()
            val tmp = File(tagsFile.parentFile, tagsFile.name + ".tmp")
            tmp.writeText(text, Charsets.UTF_8)
            if (!tmp.renameTo(tagsFile)) {
                tmp.copyTo(tagsFile, overwrite = true)
                tmp.delete()
            }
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

    // ---- persona 合并签名：资源版本没变且没有新图时跳过整轮解析 ----
    fun personaAssetSig(): String = prefs.getString("persona_asset_sig", "") ?: ""

    fun personaNamesSig(): String = prefs.getString("persona_names_sig", "") ?: ""

    fun savePersonaSignatures(assetSig: String, namesSig: String) {
        prefs.edit().putString("persona_asset_sig", assetSig).putString("persona_names_sig", namesSig).apply()
    }

    companion object {
        const val PREFS_NAME = "memeflow"
    }
}
