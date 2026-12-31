package com.meme.random.data

import android.content.Context
import android.content.Intent
import android.content.SharedPreferences
import android.net.Uri
import android.os.Handler
import android.os.Looper
import android.provider.MediaStore
import android.util.Base64
import android.util.Log
import androidx.core.content.FileProvider
import androidx.core.content.IntentCompat
import androidx.core.content.pm.PackageInfoCompat
import org.json.JSONArray
import org.json.JSONObject
import java.io.BufferedInputStream
import java.io.File
import java.io.FileInputStream
import java.io.FileOutputStream
import java.io.IOException
import java.security.MessageDigest
import java.util.zip.ZipInputStream

/**
 * 图库文件层：完全沿用旧版的目录结构与规则。
 *
 * files/meme/
 *   ├── index.json          { "default": [...], "share": [...], "import-...": [...] }
 *   ├── persona.json        可选，覆盖内置人格标注
 *   ├── .manifest.json      上一版出厂清单，用于增量清理
 *   ├── default/            出厂图（从 APK assets 复制）
 *   ├── share/              系统分享进来的图
 *   ├── import-YYYY-MM-DD-HH-mm/
 *   └── memeflow-config-<ts>.json
 */
class MemeFiles(context: Context) {
    private val app: Context = context.applicationContext
    val memeDir: File = File(app.filesDir, "meme")
    private val indexFile: File = File(memeDir, "index.json")
    private val prefs: SharedPreferences = app.getSharedPreferences(Store.PREFS_NAME, Context.MODE_PRIVATE)

    companion object {
        const val TAG = "MemeFlow"
        val IMAGE_EXTS = setOf("jpg", "jpeg", "png", "gif", "webp")

        fun isImageName(name: String): Boolean = name.substringAfterLast('.', "").lowercase() in IMAGE_EXTS
        fun extOf(name: String): String = name.substringAfterLast('.', "").lowercase()
        fun mimeOf(ext: String): String = when (ext.lowercase()) {
            "gif" -> "image/gif"
            "png" -> "image/png"
            "webp" -> "image/webp"
            "jpeg", "jpg" -> "image/jpeg"
            else -> "image/*"
        }
    }

    // ------------------------------------------------------------------ 索引读取

    private fun flattenIndex(root: JSONObject): List<String> {
        val out = ArrayList<String>()
        val seen = HashSet<String>()
        val keys = root.keys()
        while (keys.hasNext()) {
            val folder = keys.next()
            val arr = root.optJSONArray(folder) ?: continue
            for (i in 0 until arr.length()) {
                val f = arr.optString(i, "")
                if (f.isEmpty()) continue
                val full = "$folder/$f"
                if (seen.add(full)) out.add(full)
            }
        }
        return out
    }

    private fun readIndexOnce(): List<String>? {
        if (!indexFile.exists()) return null
        return try {
            val root = JSONObject(indexFile.readText(Charsets.UTF_8).trim())
            flattenIndex(root).takeIf { it.isNotEmpty() }
        } catch (e: Exception) {
            null
        }
    }

    /** 启动读索引：优先直接读；索引缺失且目录里有图时才短暂等待同步线程，仍为空则全盘重建。 */
    fun loadMemes(): List<String> {
        try {
            memeDir.mkdirs()
        } catch (_: Exception) {
        }
        readIndexOnce()?.let { return it }
        val hasImages = try {
            memeDir.listFiles()?.any { f ->
                if (f.isDirectory) f.listFiles()?.any { it.isFile && isImageName(it.name) } == true
                else f.isFile && isImageName(f.name)
            } ?: false
        } catch (_: Exception) {
            false
        }
        if (!hasImages) return emptyList()
        for (attempt in 0 until 20) {
            val list = readIndexOnce()
            if (!list.isNullOrEmpty()) return list
            try {
                Thread.sleep(250)
            } catch (_: InterruptedException) {
                break
            }
        }
        return regenerateIndex().memes
    }

    // ------------------------------------------------------------------ 重建索引 + 内容去重

    private data class Entry(val folder: String, val name: String, val size: Long, val file: File)

    private fun preferNewName(a: Entry, b: Entry): Int {
        val newName = Regex("_[0-9a-f]{8}\\.", RegexOption.IGNORE_CASE)
        val ra = if (newName.containsMatchIn(a.name)) 0 else 1
        val rb = if (newName.containsMatchIn(b.name)) 0 else 1
        if (ra != rb) return ra - rb
        return a.name.compareTo(b.name)
    }

    /** djb2 变体：流式读文件字节，返回 "长度:哈希"。同内容必得同哈希。 */
    private fun contentHash(file: File): String {
        FileInputStream(file).use { ins ->
            val buf = ByteArray(16384)
            var h = 5381
            var total = 0L
            while (true) {
                val len = ins.read(buf)
                if (len <= 0) break
                for (i in 0 until len) {
                    h = h * 33 + (buf[i].toInt() and 0xff)
                }
                total += len
            }
            return "$total:$h"
        }
    }

    private fun dropDuplicateContent(entries: List<Entry>): Pair<List<Entry>, Int> {
        val bySize = LinkedHashMap<Long, MutableList<Entry>>()
        for (e in entries) {
            if (e.size <= 0) continue
            bySize.getOrPut(e.size) { ArrayList() }.add(e)
        }
        val dropped = HashSet<String>()
        for ((_, group) in bySize) {
            if (group.size < 2) continue
            val sorted = group.sortedWith { a, b -> preferNewName(a, b) }
            val seenHash = HashMap<String, String>()
            for (item in sorted) {
                val h = try {
                    contentHash(item.file)
                } catch (e: Exception) {
                    continue
                }
                if (seenHash.containsKey(h)) {
                    dropped.add(item.folder + "/" + item.name)
                } else {
                    seenHash[h] = item.folder + "/" + item.name
                }
            }
        }
        val keep = entries.filter { (it.folder + "/" + it.name) !in dropped }
        return keep to dropped.size
    }

    /** 全盘扫描 meme/ 目录，按内容去重，写回 index.json。 */
    fun regenerateIndex(): ReindexResult {
        try {
            memeDir.mkdirs()
            val children = memeDir.listFiles() ?: emptyArray()
            val dirs = children.filter { it.isDirectory }
                .sortedBy { if (it.name == "default") "" else it.name }
            val entries = ArrayList<Entry>()

            for (dir in dirs) {
                dir.listFiles()?.forEach { f ->
                    if (f.isFile && isImageName(f.name)) {
                        entries.add(Entry(dir.name, f.name, f.length(), f))
                    }
                }
            }
            children.filter { it.isFile && isImageName(it.name) }.forEach { f ->
                entries.add(Entry("default", f.name, f.length(), f))
            }

            val (keep, droppedCount) = dropDuplicateContent(entries)

            val indexData = LinkedHashMap<String, MutableList<String>>()
            for (e in keep) {
                indexData.getOrPut(e.folder) { ArrayList() }.add(e.name)
            }
            val root = JSONObject()
            for ((folder, names) in indexData) {
                root.put(folder, JSONArray(names))
            }
            indexFile.writeText(root.toString(), Charsets.UTF_8)

            return ReindexResult(flattenIndex(root), droppedCount)
        } catch (e: Exception) {
            Log.e(TAG, "重建索引失败: ${e.message}")
            return ReindexResult(emptyList(), 0)
        }
    }

    // ------------------------------------------------------------------ 出厂图同步

    private fun readAssetText(path: String): String? = try {
        app.assets.open(path).use { it.readBytes().toString(Charsets.UTF_8) }
    } catch (e: Exception) {
        Log.e(TAG, "读取 assets 文件失败: $path (${e.message})")
        null
    }

    private fun migrateFolderNames() {
        if (!memeDir.exists()) return
        renameDir(File(memeDir, "默认"), File(memeDir, "default"))
        renameDir(File(memeDir, "分享"), File(memeDir, "share"))
        memeDir.listFiles()?.forEach { d ->
            if (d.isDirectory && d.name.startsWith("导入")) {
                renameDir(d, File(memeDir, "import-" + d.name.removePrefix("导入")))
            }
        }
    }

    private fun renameDir(from: File, to: File) {
        if (!from.exists() || from == to || to.exists()) return
        if (from.renameTo(to)) {
            Log.d(TAG, "目录迁移: ${from.name} -> ${to.name}")
        } else {
            Log.w(TAG, "目录迁移失败: ${from.name}")
        }
    }

    /**
     * 把 APK 里的出厂图同步到 files/meme/default/。
     * 按 memes.json 指纹做增量同步：指纹没变直接返回；变了就补齐缺失、清理旧出厂图、合并 index。
     * @return 新复制的张数（>0 时调用方需要重新加载图库）
     */
    fun syncAssets(): Int {
        try {
            migrateFolderNames()
            // Lite 包没有图片资源：先列 assets 判断，避免每次启动都解析 memes.json
            val assetEntries = try {
                app.assets.list("assets")
            } catch (_: Exception) {
                null
            }
            if (assetEntries == null || assetEntries.none { isImageName(it) }) {
                Log.d(TAG, "assets 里没有图片 (Lite 版)，跳过同步")
                return 0
            }
            val memesJsonStr = readAssetText("assets/memes.json") ?: return 0
            val wanted = LinkedHashSet<String>()
            try {
                val arr = JSONArray(memesJsonStr)
                for (i in 0 until arr.length()) {
                    val f = arr.optString(i, "").trim()
                    if (f.isNotEmpty()) wanted.add(f)
                }
            } catch (e: Exception) {
                Log.e(TAG, "解析 memes.json 失败: ${e.message}")
                return 0
            }
            if (wanted.isEmpty()) return 0

            val hash = md5Hex(memesJsonStr + "#" + wanted.size)
            if (hash == prefs.getString("assets_hash_v3", "") && indexFile.exists()) {
                Log.d(TAG, "出厂清单未变，跳过同步 (${wanted.size} 张)")
                return 0
            }

            val defaultDir = File(memeDir, "default")
            defaultDir.mkdirs()
            val wantedSet = wanted.toHashSet()

            // 增量清理：只删「旧清单有、新清单没有」的出厂图
            val manifestFile = File(memeDir, ".manifest.json")
            if (manifestFile.exists()) {
                try {
                    val lastArr = JSONArray(manifestFile.readText(Charsets.UTF_8))
                    for (i in 0 until lastArr.length()) {
                        val oldName = lastArr.optString(i, "")
                        if (oldName.isEmpty() || oldName in wantedSet) continue
                        val f = File(defaultDir, oldName)
                        if (f.exists() && f.delete()) Log.d(TAG, "清理旧出厂图: $oldName")
                    }
                } catch (e: Exception) {
                    Log.w(TAG, "旧清单解析失败，本次不清理: ${e.message}")
                }
            }

            var copied = 0
            val okFiles = ArrayList<String>()
            for (name in wanted) {
                val dest = File(defaultDir, name)
                if (dest.exists()) {
                    okFiles.add(name)
                    continue
                }
                try {
                    app.assets.open("assets/$name").use { ins ->
                        FileOutputStream(dest).use { out -> ins.copyTo(out, 16384) }
                    }
                    copied++
                    okFiles.add(name)
                } catch (e: Exception) {
                    dest.delete()
                    Log.w(TAG, "跳过图片: $name (${e.message})")
                }
            }

            // 合并 index：default 按出厂清单重建，其他文件夹原样保留
            val root = JSONObject()
            if (indexFile.exists()) {
                try {
                    val oldRoot = JSONObject(indexFile.readText(Charsets.UTF_8))
                    val keys = oldRoot.keys()
                    while (keys.hasNext()) {
                        val k = keys.next()
                        if (k != "default") root.put(k, oldRoot.get(k))
                    }
                } catch (e: Exception) {
                    Log.w(TAG, "旧 index.json 解析失败，只写出厂部分")
                }
            }
            val indexFiles = LinkedHashSet(okFiles)
            defaultDir.listFiles()?.forEach { f ->
                if (f.isFile && f.name !in wantedSet && isImageName(f.name)) indexFiles.add(f.name)
            }
            root.put("default", JSONArray(indexFiles.sorted()))
            indexFile.writeText(root.toString(), Charsets.UTF_8)

            manifestFile.writeText(JSONArray(wanted.toList()).toString(), Charsets.UTF_8)
            prefs.edit().putString("assets_hash_v3", hash).putBoolean("assets_copied", true).apply()

            Log.d(TAG, "同步完成: 新增 $copied, 入库 ${okFiles.size}, 清单 ${wanted.size}")
            return copied
        } catch (e: Exception) {
            Log.e(TAG, "同步失败: ${e.message}")
            return 0
        }
    }

    private fun md5Hex(s: String): String = try {
        val digest = MessageDigest.getInstance("MD5").digest(s.toByteArray(Charsets.UTF_8))
        digest.joinToString("") { "%02x".format(it) }
    } catch (e: Exception) {
        s.hashCode().toString()
    }

    // ------------------------------------------------------------------ Lite 包内嵌升级

    /** Full 包里内嵌 assets/lite/app-lite.apk，版本更高就拉起系统安装器，直到用户装上 Lite。 */
    fun installLiteIfNeeded() {
        try {
            app.assets.open("lite/app-lite.apk").close()
        } catch (e: IOException) {
            Log.d(TAG, "未检测到内嵌 Lite APK，跳过")
            return
        }
        try {
            val selfCode = try {
                PackageInfoCompat.getLongVersionCode(app.packageManager.getPackageInfo(app.packageName, 0))
            } catch (_: Exception) {
                -1L
            }
            val liteDir = File(app.cacheDir, "lite")
            val liteApk = File(liteDir, "app-lite.apk")
            val cachedFor = prefs.getLong("lite_cached_for_code", -1L)
            val cachedCode = prefs.getLong("lite_cached_code", -1L)
            var liteCode = -1L
            if (liteApk.exists() && cachedFor == selfCode && cachedCode > 0) {
                liteCode = cachedCode
                if (liteCode <= selfCode) {
                    Log.d(TAG, "跳过安装: 内嵌 Lite 版本 $liteCode 不高于当前 $selfCode")
                    return
                }
            } else {
                liteDir.mkdirs()
                app.assets.open("lite/app-lite.apk").use { ins ->
                    FileOutputStream(liteApk).use { out -> ins.copyTo(out, 8192) }
                }
                try {
                    val liteInfo = app.packageManager.getPackageArchiveInfo(liteApk.absolutePath, 0)
                    if (liteInfo != null) liteCode = PackageInfoCompat.getLongVersionCode(liteInfo)
                } catch (e: Exception) {
                    Log.w(TAG, "版本校验失败，继续尝试安装: ${e.message}")
                }
                if (liteCode > 0) {
                    prefs.edit()
                        .putLong("lite_cached_for_code", selfCode)
                        .putLong("lite_cached_code", liteCode)
                        .apply()
                    if (liteCode <= selfCode) {
                        Log.d(TAG, "跳过安装: 内嵌 Lite 版本 $liteCode 不高于当前 $selfCode")
                        return
                    }
                }
            }
            Handler(Looper.getMainLooper()).post {
                try {
                    val uri = FileProvider.getUriForFile(app, app.packageName + ".fileprovider", liteApk)
                    val intent = Intent(Intent.ACTION_VIEW).apply {
                        setDataAndType(uri, "application/vnd.android.package-archive")
                        addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
                    }
                    app.startActivity(intent)
                    Log.d(TAG, "已启动 Lite APK 安装界面")
                } catch (e: Exception) {
                    Log.e(TAG, "启动安装界面失败: ${e.message}")
                }
            }
        } catch (e: Exception) {
            Log.e(TAG, "提取 Lite APK 失败: ${e.message}")
        }
    }

    // ------------------------------------------------------------------ 接收系统分享

    /** 把分享进来的图片存到 files/meme/share/，返回保存成功的张数。 */
    fun handleShareIntent(intent: Intent?): Int {
        if (intent == null) return 0
        val action = intent.action
        val type = intent.type
        if (type == null || !type.startsWith("image/")) return 0
        val shareDir = File(memeDir, "share")
        shareDir.mkdirs()
        var count = 0
        try {
            if (Intent.ACTION_SEND == action) {
                val uri = IntentCompat.getParcelableExtra(intent, Intent.EXTRA_STREAM, Uri::class.java)
                if (uri != null && saveImageFromUri(uri, shareDir)) count++
            } else if (Intent.ACTION_SEND_MULTIPLE == action) {
                val uris = IntentCompat.getParcelableArrayListExtra(intent, Intent.EXTRA_STREAM, Uri::class.java)
                uris?.forEach { if (saveImageFromUri(it, shareDir)) count++ }
            }
        } catch (e: Exception) {
            Log.e(TAG, "保存分享图片失败: ${e.message}")
        }
        return count
    }

    private fun saveImageFromUri(uri: Uri, destDir: File): Boolean {
        try {
            val orig = fileNameFromUri(uri)
            var dest = File(destDir, "share_${System.currentTimeMillis()}_$orig")
            var dup = 1
            while (dest.exists()) {
                val dot = orig.lastIndexOf('.')
                val base = if (dot > 0) orig.substring(0, dot) else orig
                val ext = if (dot > 0) orig.substring(dot) else ""
                dest = File(destDir, "share_${System.currentTimeMillis()}_${base}_${dup++}$ext")
            }
            val ins = app.contentResolver.openInputStream(uri) ?: return false
            ins.use { input ->
                FileOutputStream(dest).use { out -> input.copyTo(out, 8192) }
            }
            return true
        } catch (e: Exception) {
            Log.e(TAG, "保存单张分享图片失败: ${e.message}")
            return false
        }
    }

    private fun fileNameFromUri(uri: Uri): String {
        var fileName = "image.jpg"
        try {
            val proj = arrayOf(MediaStore.Images.Media.DISPLAY_NAME)
            app.contentResolver.query(uri, proj, null, null, null)?.use { cursor ->
                if (cursor.moveToFirst()) {
                    val name = cursor.getString(0)
                    if (!name.isNullOrEmpty()) fileName = name
                }
            }
        } catch (e: Exception) {
            val path = uri.path
            if (path != null) {
                val dot = path.lastIndexOf('.')
                if (dot > 0) fileName = "image" + path.substring(dot)
            }
        }
        return fileName
    }

    // ------------------------------------------------------------------ ZIP 导入

    /** 解压 zip 里的图片到 meme/<folderName>/<basename>，返回成功张数。 */
    fun importZip(uri: Uri, folderName: String): Int {
        val destDir = File(memeDir, folderName)
        var count = 0
        val input = app.contentResolver.openInputStream(uri) ?: throw IOException("无法读取 ZIP 文件")
        ZipInputStream(BufferedInputStream(input)).use { zis ->
            var entry = zis.nextEntry
            while (entry != null) {
                try {
                    if (!entry.isDirectory) {
                        val name = entry.name
                        val ext = name.substringAfterLast('.', "").lowercase()
                        if (ext in IMAGE_EXTS) {
                            val base = name.substringAfterLast('/')
                            if (base.isNotEmpty()) {
                                destDir.mkdirs()
                                val dest = File(destDir, base)
                                FileOutputStream(dest).use { out -> zis.copyTo(out, 16384) }
                                count++
                            }
                        }
                    }
                } catch (e: Exception) {
                    Log.w(TAG, "解压条目失败: ${entry.name} (${e.message})")
                }
                zis.closeEntry()
                entry = zis.nextEntry
            }
        }
        return count
    }

    // ------------------------------------------------------------------ 配置导入

    /** 读取配置文件文本并解析；缺少 version 抛 IllegalArgumentException("无效的配置文件格式")。 */
    fun readConfigJson(uri: Uri): JSONObject {
        val bytes = app.contentResolver.openInputStream(uri)?.use { it.readBytes() }
            ?: throw IOException("无法读取文件")
        var text = String(bytes, Charsets.UTF_8).removePrefix("\uFEFF")
        if (!text.trimStart().startsWith("{")) {
            try {
                val decoded = String(Base64.decode(text.trim(), Base64.DEFAULT), Charsets.UTF_8)
                if (decoded.trimStart().startsWith("{")) text = decoded
            } catch (_: Exception) {
            }
        }
        val obj = JSONObject(text)
        if (!obj.has("version") || obj.isNull("version")) {
            throw IllegalArgumentException("无效的配置文件格式")
        }
        return obj
    }

    // ------------------------------------------------------------------ 人格标注

    fun loadPersona(): PersonaIndex {
        var index: PersonaIndex? = null
        try {
            app.assets.open("assets/persona.json").use { ins ->
                index = parsePersona(ins.readBytes().toString(Charsets.UTF_8))
            }
        } catch (e: Exception) {
            Log.w(TAG, "读取内置 persona.json 失败: ${e.message}")
        }
        try {
            val override = File(memeDir, "persona.json")
            if (override.exists()) {
                val parsed = parsePersona(override.readText(Charsets.UTF_8))
                if (parsed.items.isNotEmpty()) index = parsed
            }
        } catch (e: Exception) {
            Log.w(TAG, "读取 Data/meme/persona.json 失败: ${e.message}")
        }
        val result = index
        return if (result == null || result.items.isEmpty()) PersonaIndex(fallback = true) else result
    }

    private fun parsePersona(text: String): PersonaIndex {
        val root = JSONObject(text)
        val itemsObj = root.optJSONObject("items") ?: JSONObject()
        val items = HashMap<String, PersonaRecord>()
        val keys = itemsObj.keys()
        while (keys.hasNext()) {
            val key = keys.next()
            val o = itemsObj.optJSONObject(key) ?: continue
            val scores = HashMap<String, Double>()
            o.optJSONObject("p")?.let { po ->
                val pkeys = po.keys()
                while (pkeys.hasNext()) {
                    val pk = pkeys.next()
                    scores[pk] = po.optDouble(pk, 0.0)
                }
            }
            val desc = o.optString("d", "")
            val tags = ArrayList<String>()
            o.optJSONArray("t")?.let { arr ->
                for (i in 0 until arr.length()) {
                    val s = arr.optString(i, "")
                    if (s.isNotEmpty()) tags.add(s)
                }
            }
            val category = if (o.isNull("c")) null else o.optString("c", "").takeIf { it.isNotEmpty() }
            items[key] = PersonaRecord(scores, desc, tags, category)
        }
        val hash = HashMap<String, String>()
        root.optJSONObject("hash")?.let { ho ->
            val hkeys = ho.keys()
            while (hkeys.hasNext()) {
                val hk = hkeys.next()
                hash[hk.lowercase()] = ho.optString(hk, "")
            }
        }
        val fallback = root.optBoolean("fallback", false) || items.isEmpty()
        return PersonaIndex(fallback, items, hash)
    }
}
