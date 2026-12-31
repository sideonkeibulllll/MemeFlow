package com.meme.random.ui

import android.app.PendingIntent
import android.content.BroadcastReceiver
import android.content.ClipData
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.net.Uri
import android.os.Build
import android.util.Log
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableIntStateOf
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.setValue
import androidx.core.content.ContextCompat
import androidx.core.content.FileProvider
import androidx.core.content.pm.PackageInfoCompat
import coil.ImageLoader
import coil.request.ImageRequest
import com.meme.random.data.CellInfo
import com.meme.random.data.GridConfig
import com.meme.random.data.JsonCodec
import com.meme.random.data.MemeFiles
import com.meme.random.data.MemeFilter
import com.meme.random.data.MemeRecommender
import com.meme.random.data.MemeTag
import com.meme.random.data.MemeUsage
import com.meme.random.data.PersonaIndex
import com.meme.random.data.PersonaRecord
import com.meme.random.data.ReindexResult
import com.meme.random.data.SortLabels
import com.meme.random.data.Store
import com.meme.random.theme.ACCENTS
import com.meme.random.theme.ModeSetting
import kotlinx.coroutines.CoroutineScope
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.SupervisorJob
import kotlinx.coroutines.cancel
import kotlinx.coroutines.delay
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext
import java.io.File
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale

enum class Sheet { None, Search, Settings, TagEdit }

data class SearchResult(val name: String, val tag: MemeTag?, val starred: Boolean)

data class TagEditState(
    val index: Int,
    val name: String,
    val text: String,
    val category: String?,
    val starred: Boolean,
)

/**
 * 把旧版 web/index.html 里的全部业务逻辑搬成原生状态机：
 * 加权随机 / 同屏去重 / 10 页历史 / 预加载队列 / 标签星标 / 搜索筛选排序 / 配置导入导出。
 */
class MemeFlowController(
    context: Context,
    val files: MemeFiles,
    val imageLoader: ImageLoader,
) {
    private val app: Context = context.applicationContext
    private val store = Store(app)
    private val scope = CoroutineScope(SupervisorJob() + Dispatchers.Main.immediate)
    private var started = false

    // ---------------- 持久化数据 ----------------
    var weights by mutableStateOf<Map<String, Int>>(emptyMap())
        private set
    var tags by mutableStateOf<Map<String, MemeTag>>(emptyMap())
        private set
    private var usage: MutableMap<String, MemeUsage> = LinkedHashMap()
    var starred by mutableStateOf<Set<String>>(emptySet())
        private set
    var gridConfig by mutableStateOf(GridConfig())
        private set
    var showCellInfo by mutableStateOf(false)
        private set
    var accentId by mutableStateOf(ACCENTS.first().id)
        private set
    var modeSetting by mutableStateOf(ModeSetting.Light)
        private set

    // ---------------- 运行状态 ----------------
    var memes by mutableStateOf<List<String>>(emptyList())
        private set
    var cells by mutableStateOf<List<CellInfo>>(emptyList())
        private set
    private var currentNames: MutableList<String?> = ArrayList()

    var filter by mutableStateOf<MemeFilter?>(null)
        private set
    var historySize by mutableIntStateOf(0)
        private set
    var historyIndex by mutableIntStateOf(-1)
        private set
    val historyBrowsing: Boolean get() = historySize > 1 && historyIndex < historySize - 1

    var initializing by mutableStateOf(true)
        private set
    var sheet by mutableStateOf(Sheet.None)
        private set

    // Toast
    var toastText by mutableStateOf<String?>(null)
        private set
    var toastSeq by mutableIntStateOf(0)
        private set

    // 标签编辑
    var tagEdit by mutableStateOf<TagEditState?>(null)
        private set

    // 搜索
    var searchMode by mutableIntStateOf(0) // 0 标签搜索，1 分类筛选
        private set
    var searchQuery by mutableStateOf("")
        private set
    var starFilterActive by mutableStateOf(false)
        private set
    var searchResults by mutableStateOf<List<SearchResult>>(emptyList())
        private set

    // 设置草稿
    var settingsDraft by mutableStateOf(GridConfig())
        private set
    var gridExpanded by mutableStateOf(false)
        private set

    // ---------------- 内部状态 ----------------
    private val pageHistory = ArrayList<List<String?>>()
    private var sortPageOffset = 0
    private val recommender = MemeRecommender()
    private val preloadQueue = ArrayDeque<List<String?>>()
    private var isPreloading = false
    private var cellPixelSize = 0
    private val lastShownAt = HashMap<String, Long>()
    private var lastGoBackTime = 0L

    companion object {
        const val MAX_HISTORY = 10
        const val PRELOAD_AHEAD = 2
        const val LONG_PRESS_MS = 500L
        private const val PRELOAD_DELAY_MS = 200L
        private const val PERSONA_MERGE_DELAY_MS = 400L
        private val NEW_NAME_RE = Regex("_[0-9a-f]{8}\\.", RegexOption.IGNORE_CASE)
        private val HASH_PREFIX_RE = Regex("^([0-9a-f]{8})[0-9a-f]{24}\\.", RegexOption.IGNORE_CASE)
    }

    private data class LoadedState(
        val weights: Map<String, Int>,
        val tags: Map<String, MemeTag>,
        val usage: MutableMap<String, MemeUsage>,
        val starred: Set<String>,
        val gridConfig: GridConfig,
        val showCellInfo: Boolean,
        val accentId: String,
        val mode: ModeSetting,
        val memes: List<String>,
    )

    private data class PersonaMergeResult(
        val baseTags: Map<String, MemeTag>,
        val mergedTags: Map<String, MemeTag>?,
        val aiEntries: Map<String, MemeTag>,
    )

    fun fileFor(name: String): File = File(files.memeDir, name)

    // ================================================================ 启动

    fun start() {
        if (started) return
        started = true
        val startAt = System.currentTimeMillis()
        scope.launch {
            val loaded = withContext(Dispatchers.IO) {
                val loadedWeights = store.loadWeights()
                val loadedTags = store.loadTags()
                val loadedUsage = store.loadUsage()
                val loadedStarred = store.loadStarred()
                val loadedGrid = store.loadGridConfig().clamped()
                val loadedShowInfo = store.loadShowCellInfo()
                val loadedAccent = store.loadAccent()
                val loadedMode = store.loadMode()
                val loadedMemes = files.loadMemes()
                LoadedState(
                    loadedWeights, loadedTags, loadedUsage, loadedStarred,
                    loadedGrid, loadedShowInfo, loadedAccent, loadedMode, loadedMemes,
                )
            }
            weights = loaded.weights
            tags = loaded.tags
            usage = loaded.usage
            starred = loaded.starred
            gridConfig = loaded.gridConfig
            showCellInfo = loaded.showCellInfo
            accentId = loaded.accentId.let { id -> if (ACCENTS.any { it.id == id }) id else ACCENTS.first().id }
            modeSetting = loaded.mode
            memes = loaded.memes

            renderGrid()
            refreshAll()
            initializing = false
            Log.d("MemeFlow", "冷启动首屏就绪: ${System.currentTimeMillis() - startAt}ms, ${memes.size} 张")

            // 首屏出来后再做低优先级的事：预热下一页图片、补做人格标注合并
            scope.launch {
                delay(PRELOAD_DELAY_MS)
                ensurePreload()
            }
            scope.launch {
                delay(PERSONA_MERGE_DELAY_MS)
                ensurePersonaMerged()
            }
        }
    }

    fun dispose() {
        scope.cancel()
    }

    /** 出厂图同步完成且确实复制了新图：整库重新加载（等价旧版页面 reload）。 */
    fun onLibrarySynced() {
        if (!started) return
        scope.launch {
            val list = withContext(Dispatchers.IO) { files.loadMemes() }
            memes = list
            filter = null
            sortPageOffset = 0
            preloadQueue.clear()
            renderGrid()
            refreshAll()
            scope.launch {
                delay(PRELOAD_DELAY_MS)
                ensurePreload()
            }
            scope.launch {
                delay(PERSONA_MERGE_DELAY_MS)
                ensurePersonaMerged()
            }
        }
    }

    // ================================================================ Toast

    fun toast(message: String) {
        toastText = message
        toastSeq++
    }

    fun clearToast(seq: Int) {
        if (seq == toastSeq) toastText = null
    }

    // ================================================================ 主题外观

    fun setAccent(id: String) {
        accentId = id
        store.saveAccent(id)
    }

    fun setMode(mode: ModeSetting) {
        modeSetting = mode
        store.saveMode(mode)
    }

    // ================================================================ 网格与刷新

    private fun cellOf(name: String?): CellInfo {
        if (name == null) return CellInfo(null, 1, "")
        return CellInfo(name, weights[name] ?: 1, tags[name]?.text ?: "")
    }

    private fun renderGrid() {
        val total = gridConfig.total
        currentNames = MutableList(total) { null }
        cells = List(total) { CellInfo(null, 1, "") }
        pageHistory.clear()
        historySize = 0
        historyIndex = -1
    }

    private fun applyPage(page: List<String?>) {
        val total = gridConfig.total
        val now = System.currentTimeMillis()
        for (i in 0 until total) {
            val name = page.getOrNull(i)
            currentNames[i] = name
            if (name != null) lastShownAt[name] = now
        }
        cells = List(total) { i -> cellOf(currentNames[i]) }
    }

    /** 网格单格边长（像素）：预热图片按这个尺寸解码，和 AsyncImage 的请求尺寸保持一致。 */
    fun setCellPixelSize(px: Int) {
        if (px <= 0 || px == cellPixelSize) return
        cellPixelSize = px
        if (preloadQueue.isNotEmpty()) {
            for (page in preloadQueue) for (n in page) if (n != null) warmImage(n)
        }
    }

    fun refreshAll() {
        if (historyIndex < pageHistory.size - 1) {
            goForwardPage()
            return
        }
        val total = gridConfig.total
        val f = filter
        if (f is MemeFilter.Sort) {
            val sorted = getSortedMemes(f.value, total)
            sortPageOffset++
            applyPage(List(total) { i -> sorted.getOrNull(i) })
        } else {
            val pre = takePreloadPage()
            val page = if (pre != null && pre.size == total) {
                pre
            } else {
                generateRandomPage(total, currentExcludeSet())
            }
            applyPage(page)
        }
        saveCurrentPageToHistory()
        if (f !is MemeFilter.Sort) {
            scope.launch {
                delay(120)
                ensurePreload()
            }
        }
    }

    fun onRefreshTap() {
        refreshAll()
    }

    fun onRefreshLongPress() {
        val now = System.currentTimeMillis()
        if (now - lastGoBackTime < 500) return
        lastGoBackTime = now
        goBackPage()
    }

    // ---------------- 推荐算法 ----------------

    private fun currentExcludeSet(): Set<String> {
        val set = HashSet<String>()
        for (n in currentNames) if (n != null) set.add(n)
        for (page in preloadQueue) for (n in page) if (n != null) set.add(n)
        return set
    }

    private fun generateRandomPage(
        count: Int,
        exclude: Set<String>,
        memesSnapshot: List<String> = memes,
        filterSnapshot: MemeFilter? = filter,
        weightsSnapshot: Map<String, Int> = weights,
        usageSnapshot: Map<String, MemeUsage> = usage,
        tagsSnapshot: Map<String, MemeTag> = tags,
        lastShownSnapshot: Map<String, Long> = lastShownAt,
        now: Long = System.currentTimeMillis(),
    ): List<String?> {
        val pool: List<String> = when (filterSnapshot) {
            is MemeFilter.Category -> memesSnapshot.filter { tagsSnapshot[it]?.category == filterSnapshot.value }
            is MemeFilter.Sort -> return List(count) { null }
            null -> memesSnapshot
        }
        if (pool.isEmpty()) return List(count) { null }
        return recommender.recommendPage(
            pool = pool,
            count = count,
            weights = weightsSnapshot,
            usage = usageSnapshot,
            tags = tagsSnapshot,
            lastShown = lastShownSnapshot,
            exclude = exclude,
            now = now,
        )
    }

    private fun getSortedMemes(sortType: String, count: Int): List<String> {
        val list = memes.toMutableList()
        when (sortType) {
            SortLabels.ORDER -> list.sortWith { a, b -> a.compareTo(b) }
            SortLabels.MOST -> list.sortByDescending { usage[it]?.count ?: 0 }
            SortLabels.RECENT -> list.sortByDescending { usage[it]?.lastUsed ?: 0L }
        }
        var start = sortPageOffset * count
        if (start >= list.size) {
            sortPageOffset = 0
            start = 0
        }
        if (start < 0) start = 0
        return list.drop(start).take(count)
    }

    // ---------------- 历史页面 ----------------

    private fun pageHash(page: List<String?>): Int {
        var h = 0
        for (item in page) {
            val str = item ?: ""
            for (ch in str) {
                h = (h shl 5) - h + ch.code
            }
        }
        return h
    }

    private fun saveCurrentPageToHistory() {
        val snapshot = currentNames.toList()
        if (snapshot.all { it == null }) return
        val hash = pageHash(snapshot)
        if (pageHistory.isNotEmpty() && pageHash(pageHistory.last()) == hash) {
            historyIndex = pageHistory.size - 1
            historySize = pageHistory.size
            return
        }
        if (historyIndex < pageHistory.size - 1) {
            while (pageHistory.size > historyIndex + 1) pageHistory.removeAt(pageHistory.size - 1)
        }
        pageHistory.add(snapshot)
        if (pageHistory.size > MAX_HISTORY) pageHistory.removeAt(0)
        historyIndex = pageHistory.size - 1
        historySize = pageHistory.size
    }

    private fun restorePage(page: List<String?>) {
        val total = gridConfig.total
        for (i in 0 until total) currentNames[i] = page.getOrNull(i)
        cells = List(total) { i -> cellOf(currentNames[i]) }
    }

    fun goBackPage(): Boolean {
        if (historyIndex <= 0) {
            toast("已经是第一页了")
            return false
        }
        historyIndex--
        restorePage(pageHistory[historyIndex])
        toast("已返回上一页 (${historyIndex + 1}/$historySize)")
        return true
    }

    fun goForwardPage(): Boolean {
        if (historyIndex >= pageHistory.size - 1) return false
        historyIndex++
        restorePage(pageHistory[historyIndex])
        toast("继续浏览 (${historyIndex + 1}/$historySize)")
        return true
    }

    // ---------------- 预加载 ----------------

    private fun warmImage(name: String) {
        val px = cellPixelSize
        if (px <= 0) return
        try {
            val req = ImageRequest.Builder(app)
                .data(fileFor(name))
                .size(px, px)
                .crossfade(false)
                .build()
            imageLoader.enqueue(req)
        } catch (_: Exception) {
        }
    }

    /** 只保留后续 PRELOAD_AHEAD 页；生成放后台线程，预热按格子尺寸解码。 */
    private fun ensurePreload() {
        if (isPreloading || memes.isEmpty()) return
        if (filter is MemeFilter.Sort) return
        isPreloading = true
        scope.launch {
            try {
                while (preloadQueue.size < PRELOAD_AHEAD) {
                    val total = gridConfig.total
                    val exclude = currentExcludeSet()
                    val memesSnapshot = memes
                    val filterSnapshot = filter
                    val weightsSnapshot = weights
                    val usageSnapshot = HashMap(usage)
                    val tagsSnapshot = tags
                    val shownSnapshot = HashMap(lastShownAt)
                    val now = System.currentTimeMillis()
                    val page = withContext(Dispatchers.Default) {
                        generateRandomPage(
                            total, exclude, memesSnapshot, filterSnapshot,
                            weightsSnapshot, usageSnapshot, tagsSnapshot, shownSnapshot, now,
                        )
                    }
                    if (page.none { it != null }) break
                    preloadQueue.addLast(page)
                    for (n in page) if (n != null) warmImage(n)
                }
            } catch (e: Exception) {
                Log.w("MemeFlow", "预加载失败: ${e.message}")
            } finally {
                isPreloading = false
            }
        }
    }

    private fun takePreloadPage(): List<String?>? {
        if (preloadQueue.isEmpty()) return null
        return preloadQueue.removeFirst()
    }

    // ================================================================ 分享

    fun shareMeme(index: Int) {
        val name = currentNames.getOrNull(index) ?: return
        val src = fileFor(name)
        if (!src.exists()) {
            toast("图片文件不存在")
            return
        }
        scope.launch {
            try {
                val ext = MemeFiles.extOf(name).ifEmpty { "jpg" }
                val dest = File(app.cacheDir, "meme_${System.currentTimeMillis()}.$ext")
                withContext(Dispatchers.IO) { src.copyTo(dest, overwrite = true) }
                val uri = FileProvider.getUriForFile(app, app.packageName + ".fileprovider", dest)
                val send = Intent(Intent.ACTION_SEND).apply {
                    type = MemeFiles.mimeOf(ext)
                    putExtra(Intent.EXTRA_STREAM, uri)
                    clipData = ClipData.newRawUri("meme", uri)
                    addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
                }

                // 只有用户在分享面板里真正选中了目标应用才计数；取消 / 返回不加。
                // 系统在选中目标后会回调 createChooser 传入的 PendingIntent。
                val action = "${app.packageName}.SHARE_CHOSEN.${System.currentTimeMillis()}"
                var counted = false
                val receiver = object : BroadcastReceiver() {
                    override fun onReceive(ctx: Context?, intent: Intent?) {
                        if (counted) return
                        counted = true
                        confirmShare(name, index)
                        try {
                            app.unregisterReceiver(this)
                        } catch (_: Exception) {
                        }
                    }
                }
                ContextCompat.registerReceiver(
                    app,
                    receiver,
                    IntentFilter(action),
                    ContextCompat.RECEIVER_NOT_EXPORTED,
                )
                val piFlags = PendingIntent.FLAG_UPDATE_CURRENT or
                    (if (Build.VERSION.SDK_INT >= 31) PendingIntent.FLAG_MUTABLE else 0)
                val sender = PendingIntent.getBroadcast(
                    app,
                    0,
                    Intent(action).setPackage(app.packageName),
                    piFlags,
                )
                val chooser = Intent.createChooser(send, "分享表情包", sender.intentSender).apply {
                    addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                }
                app.startActivity(chooser)

                // 10 分钟后还没选就回收监听，避免泄漏
                scope.launch {
                    delay(10 * 60 * 1000L)
                    try {
                        app.unregisterReceiver(receiver)
                    } catch (_: Exception) {
                    }
                }
            } catch (e: Exception) {
                if (e.message?.lowercase(Locale.ROOT)?.contains("canceled") == true) return@launch
                toast("分享失败: ${e.message ?: "未知错误"}")
            }
        }
    }

    /** 用户真正选中分享目标后：权重 +1、记使用、刷新该格权重显示。 */
    private fun confirmShare(name: String, index: Int) {
        val newWeight = (weights[name] ?: 1) + 1
        weights = weights + (name to newWeight)
        store.saveWeights(weights)
        recordUsage(name)
        if (currentNames.getOrNull(index) == name && index in cells.indices) {
            cells = cells.toMutableList().also { it[index] = cellOf(name) }
        }
    }

    private fun recordUsage(name: String) {
        val old = usage[name] ?: MemeUsage(0, 0L)
        usage[name] = MemeUsage(old.count + 1, System.currentTimeMillis())
        store.saveUsage(usage)
    }

    // ================================================================ 标签编辑

    fun openTagEdit(index: Int) {
        val name = currentNames.getOrNull(index) ?: return
        val tag = tags[name]
        tagEdit = TagEditState(index, name, tag?.text ?: "", tag?.category, name in starred)
        sheet = Sheet.TagEdit
    }

    fun onTagTextChange(text: String) {
        tagEdit = tagEdit?.copy(text = text)
    }

    fun onTagCategorySelect(category: String) {
        val st = tagEdit ?: return
        tagEdit = st.copy(category = if (st.category == category) null else category)
    }

    /** 星标切换即时写入，不依赖保存。 */
    fun toggleTagStar() {
        val st = tagEdit ?: return
        val nowStarred = !st.starred
        starred = if (nowStarred) starred + st.name else starred - st.name
        store.saveStarred(starred)
        tagEdit = st.copy(starred = nowStarred)
    }

    fun saveTag() {
        val st = tagEdit ?: return
        val text = st.text.trim()
        val category = st.category
        val next = tags.toMutableMap()
        if (text.isNotEmpty() || category != null) {
            val prev = next[st.name]
            next[st.name] = MemeTag(text, category, prev?.tags ?: emptyList(), "user")
        } else {
            next.remove(st.name)
        }
        tags = next
        scope.launch {
            withContext(Dispatchers.IO) { store.saveTags(next) }
        }
        val i = st.index
        if (i in cells.indices && currentNames.getOrNull(i) == st.name) {
            cells = cells.toMutableList().also { it[i] = cellOf(st.name) }
        }
        closeSheet()
        toast("标签已保存")
    }

    fun closeSheet() {
        sheet = Sheet.None
        tagEdit = null
    }

    // ================================================================ 搜索 / 筛选 / 排序

    fun openSearch() {
        searchQuery = ""
        starFilterActive = false
        searchMode = 0
        searchResults = emptyList()
        sheet = Sheet.Search
    }

    fun closeSearch() {
        if (sheet == Sheet.Search) sheet = Sheet.None
    }

    fun switchSearchMode(mode: Int) {
        searchMode = mode
    }

    fun updateSearchQuery(q: String) {
        searchQuery = q
        performSearch()
    }

    fun toggleStarFilter() {
        starFilterActive = !starFilterActive
        performSearch()
    }

    private fun performSearch() {
        val q = searchQuery.trim().lowercase(Locale.ROOT)
        val out = ArrayList<SearchResult>()
        if (starFilterActive) {
            for (m in memes) {
                if (m in starred) out.add(SearchResult(m, tags[m], true))
            }
        } else {
            if (q.isEmpty()) {
                searchResults = emptyList()
                return
            }
            for (m in memes) {
                val tag = tags[m] ?: continue
                val hitText = tag.text.lowercase(Locale.ROOT).contains(q)
                val hitTags = tag.tags.any { it.lowercase(Locale.ROOT).contains(q) }
                if (hitText || hitTags) out.add(SearchResult(m, tag, m in starred))
            }
        }
        searchResults = out
    }

    /** 点搜索结果：关闭搜索，把第 0 格换成这张图（不写历史、不记使用）。 */
    fun pickSearchResult(name: String) {
        closeSearch()
        if (currentNames.isEmpty()) return
        currentNames[0] = name
        if (cells.isNotEmpty()) {
            cells = cells.toMutableList().also { it[0] = cellOf(name) }
        }
    }

    fun poolSize(category: String): Int = memes.count { tags[it]?.category == category }

    fun selectCategory(category: String) {
        val n = poolSize(category)
        if (n == 0) {
            toast("这个状态还没有图，先切回全部")
            return
        }
        filter = MemeFilter.Category(category)
        sortPageOffset = 0
        preloadQueue.clear()
        closeSearch()
        if (n < 6) toast("这个状态只有 $n 张")
        refreshAll()
    }

    fun selectSort(sort: String) {
        filter = MemeFilter.Sort(sort)
        sortPageOffset = 0
        preloadQueue.clear()
        closeSearch()
        refreshAll()
    }

    fun clearFilter() {
        filter = null
        sortPageOffset = 0
        preloadQueue.clear()
        refreshAll()
    }

    // ================================================================ 设置

    fun openSettings() {
        settingsDraft = gridConfig
        gridExpanded = false
        sheet = Sheet.Settings
    }

    fun toggleGridExpanded() {
        gridExpanded = !gridExpanded
    }

    fun setDraftRows(rows: Int) {
        settingsDraft = settingsDraft.copy(rows = rows.coerceIn(1, 6)).clamped()
    }

    fun setDraftCols(cols: Int) {
        settingsDraft = settingsDraft.copy(cols = cols.coerceIn(1, 4)).clamped()
    }

    /** 常显描述：点击即切换并写入，立即生效，无需保存。 */
    fun toggleShowCellInfo() {
        showCellInfo = !showCellInfo
        store.saveShowCellInfo(showCellInfo)
    }

    fun saveSettings() {
        gridConfig = settingsDraft.clamped()
        store.saveGridConfig(gridConfig)
        preloadQueue.clear()
        renderGrid()
        refreshAll()
        sheet = Sheet.None
        scope.launch {
            delay(PRELOAD_DELAY_MS)
            ensurePreload()
        }
    }

    fun cancelSettings() {
        sheet = Sheet.None
    }

    // ================================================================ 人格标注合并

    private fun lookupPersona(name: String, index: PersonaIndex): PersonaRecord? {
        if (index.items.isEmpty()) return null
        index.items[name]?.let { return it }
        val base = name.substringAfterLast('/')
        index.items[base]?.let { return it }
        val m = NEW_NAME_RE.find(base) ?: HASH_PREFIX_RE.find(base)
        val hash8 = m?.groupValues?.getOrNull(1)?.lowercase()
        if (hash8 != null) {
            val target = index.hash[hash8]
            if (target != null) index.items[target]?.let { return it }
        }
        return null
    }

    private fun catFromScores(scores: Map<String, Double>): String? {
        if (scores.isEmpty()) return null
        var best: String? = null
        var max = -1.0
        for ((k, v) in scores) {
            if (v > max) {
                max = v
                best = k
            }
        }
        return best
    }

    private fun namesHash(names: List<String>): String {
        var h = 1125899906842597L
        for (n in names) {
            for (ch in n) h = 31 * h + ch.code
            h = 31 * h + 1
        }
        return "${names.size}:$h"
    }

    /** 首屏出来后调用；只在应用版本变化或图库名单变化时真正干活，并且全部在 IO 线程完成。 */
    private fun ensurePersonaMerged() {
        if (memes.isEmpty()) return
        scope.launch {
            val res = withContext(Dispatchers.IO) { mergePersonaIfNeeded() }
            val merged = res.mergedTags ?: return@launch
            val current = tags
            if (current === res.baseTags) {
                tags = merged
            } else {
                // 合并期间用户改过标签：保留用户改动，只补 AI 条目
                val next = current.toMutableMap()
                var changed = false
                for ((k, v) in res.aiEntries) {
                    val cur = next[k]
                    if (cur == null || (cur.src != "user" && cur != v)) {
                        next[k] = v
                        changed = true
                    }
                }
                if (changed) {
                    tags = next
                    scope.launch { withContext(Dispatchers.IO) { store.saveTags(next) } }
                }
            }
            if (currentNames.isNotEmpty()) {
                cells = List(gridConfig.total) { i -> cellOf(currentNames.getOrNull(i)) }
            }
        }
    }

    private fun mergePersonaIfNeeded(): PersonaMergeResult {
        val names = memes
        val assetSig = try {
            PackageInfoCompat.getLongVersionCode(app.packageManager.getPackageInfo(app.packageName, 0)).toString()
        } catch (_: Exception) {
            "0"
        }
        val namesSig = namesHash(names)
        val savedAsset = store.personaAssetSig()
        val savedNames = store.personaNamesSig()
        if (savedAsset == assetSig && savedNames == namesSig) {
            return PersonaMergeResult(tags, null, emptyMap())
        }

        val personaChanged = savedAsset.isNotEmpty() && savedAsset != assetSig
        val snapshot = tags
        val needsWork = names.any { name ->
            val cur = snapshot[name]
            if (cur != null && cur.src == "user") false
            else if (!personaChanged && cur != null && cur.src == "ai") false
            else true
        }
        if (!needsWork) {
            store.savePersonaSignatures(assetSig, namesSig)
            return PersonaMergeResult(snapshot, null, emptyMap())
        }

        val persona = files.loadPersona()
        if (persona.fallback || persona.items.isEmpty()) {
            store.savePersonaSignatures(assetSig, namesSig)
            return PersonaMergeResult(snapshot, null, emptyMap())
        }

        val next = snapshot.toMutableMap()
        val aiEntries = HashMap<String, MemeTag>()
        var changed = false
        for (name in names) {
            val cur = next[name]
            if (cur != null && cur.src == "user") continue
            if (!personaChanged && cur != null && cur.src == "ai") continue
            val rec = lookupPersona(name, persona) ?: continue
            val cat = rec.category ?: catFromScores(rec.scores)
            val text = rec.desc
            val tg = rec.tags
            if (cat == null && text.isEmpty() && tg.isEmpty()) continue
            val merged = MemeTag(text, cat, tg, "ai")
            if (merged != cur) {
                next[name] = merged
                aiEntries[name] = merged
                changed = true
            }
        }
        if (changed) store.saveTags(next)
        store.savePersonaSignatures(assetSig, namesSig)
        return PersonaMergeResult(snapshot, if (changed) next else null, aiEntries)
    }

    // ================================================================ ZIP 导入

    fun importZip(uri: Uri) {
        val folder = "import-" + SimpleDateFormat("yyyy-MM-dd-HH-mm", Locale.US).format(Date())
        toast("正在读取 ZIP 文件...")
        scope.launch {
            try {
                toast("正在解压到 $folder 文件夹...")
                val count = withContext(Dispatchers.IO) { files.importZip(uri, folder) }
                if (count > 0) {
                    toast("成功导入 $count 张表情包, 正在重新生成索引...")
                    val res = withContext(Dispatchers.IO) { files.regenerateIndex() }
                    memes = res.memes
                    preloadQueue.clear()
                    renderGrid()
                    refreshAll()
                    toast("导入完成!")
                    scope.launch {
                        delay(PRELOAD_DELAY_MS)
                        ensurePreload()
                    }
                    scope.launch {
                        delay(PERSONA_MERGE_DELAY_MS)
                        ensurePersonaMerged()
                    }
                } else {
                    toast("未找到可导入的图片")
                }
            } catch (e: Exception) {
                toast("导入失败: ${e.message ?: "未知错误"}")
            }
        }
    }

    // ================================================================ 配置导出 / 导入

    fun exportConfig() {
        scope.launch {
            try {
                val json = JsonCodec.exportJson(gridConfig, weights, tags, usage, starred)
                val fileName = "memeflow-config-${System.currentTimeMillis()}.json"
                val dataFile = File(files.memeDir, fileName)
                withContext(Dispatchers.IO) {
                    files.memeDir.mkdirs()
                    dataFile.writeText(json, Charsets.UTF_8)
                }
                toast("配置已保存到应用目录")
                try {
                    val cacheFile = File(app.cacheDir, fileName)
                    withContext(Dispatchers.IO) { cacheFile.writeText(json, Charsets.UTF_8) }
                    val uri = FileProvider.getUriForFile(app, app.packageName + ".fileprovider", cacheFile)
                    val send = Intent(Intent.ACTION_SEND).apply {
                        type = "application/json"
                        putExtra(Intent.EXTRA_STREAM, uri)
                        putExtra(Intent.EXTRA_SUBJECT, "MemeFlow 配置导出")
                        putExtra(Intent.EXTRA_TEXT, "MemeFlow 配置文件")
                        clipData = ClipData.newRawUri("config", uri)
                        addFlags(Intent.FLAG_GRANT_READ_URI_PERMISSION or Intent.FLAG_ACTIVITY_NEW_TASK)
                    }
                    val chooser = Intent.createChooser(send, "导出配置到...").apply {
                        addFlags(Intent.FLAG_ACTIVITY_NEW_TASK)
                    }
                    app.startActivity(chooser)
                    toast("配置已保存到应用目录")
                } catch (e: Exception) {
                    if (e.message?.lowercase(Locale.ROOT)?.contains("canceled") == true) return@launch
                    toast("已保存到应用目录 (分享已取消)")
                }
            } catch (e: Exception) {
                if (e.message?.lowercase(Locale.ROOT)?.contains("canceled") == true) return@launch
                toast("导出失败: ${e.message ?: "未知错误"}")
            }
        }
    }

    fun importConfig(uri: Uri) {
        toast("正在读取配置...")
        scope.launch {
            try {
                val obj = withContext(Dispatchers.IO) { files.readConfigJson(uri) }

                obj.optJSONObject("gridConfig")?.let { g ->
                    val rows = g.optInt("rows", 1).let { if (it <= 0) 1 else it }
                    val cols = g.optInt("cols", 1).let { if (it <= 0) 1 else it }
                    gridConfig = GridConfig(rows, cols).clamped()
                    store.saveGridConfig(gridConfig)
                }
                obj.optJSONObject("weights")?.let { w ->
                    weights = weights + JsonCodec.weightsFromJson(w)
                    store.saveWeights(weights)
                }
                obj.optJSONObject("tags")?.let { t ->
                    val nextTags = tags + JsonCodec.tagsFromJson(t)
                    tags = nextTags
                    withContext(Dispatchers.IO) { store.saveTags(nextTags) }
                }
                obj.optJSONObject("usage")?.let { u ->
                    usage.putAll(JsonCodec.usageFromJson(u))
                    store.saveUsage(usage)
                }
                obj.optJSONObject("starred")?.let { s ->
                    starred = starred + JsonCodec.starredFromJson(s)
                    store.saveStarred(starred)
                }

                preloadQueue.clear()
                renderGrid()
                refreshAll()
                scope.launch {
                    delay(PRELOAD_DELAY_MS)
                    ensurePreload()
                }
                toast("配置已导入")
            } catch (e: Exception) {
                if (e.message == "无效的配置文件格式") {
                    toast("无效的配置文件格式")
                } else {
                    toast("导入失败: ${e.message ?: "请检查文件格式"}")
                }
            }
        }
    }

    // ================================================================ 重建索引

    fun reindex() {
        toast("正在重新生成索引 (不会影响权重/标签/使用记录)...")
        scope.launch {
            try {
                val res: ReindexResult = withContext(Dispatchers.IO) { files.regenerateIndex() }
                memes = res.memes
                preloadQueue.clear()
                renderGrid()
                refreshAll()
                scope.launch {
                    delay(PRELOAD_DELAY_MS)
                    ensurePreload()
                }
                scope.launch {
                    delay(PERSONA_MERGE_DELAY_MS)
                    ensurePersonaMerged()
                }
                val dup = if (res.droppedCount > 0) "，去掉 ${res.droppedCount} 个重复副本" else ""
                toast("索引已重新生成：${res.memes.size} 张$dup")
            } catch (e: Exception) {
                toast("索引重建失败: ${e.message ?: "未知错误"}")
            }
        }
    }

    // ================================================================ 接收系统分享

    fun onShareReceived() {
        toast("已收到分享的图片，正在刷新...")
        scope.launch {
            val res = withContext(Dispatchers.IO) { files.regenerateIndex() }
            memes = res.memes
            preloadQueue.clear()
            renderGrid()
            refreshAll()
            scope.launch {
                delay(PRELOAD_DELAY_MS)
                ensurePreload()
            }
            scope.launch {
                delay(PERSONA_MERGE_DELAY_MS)
                ensurePersonaMerged()
            }
            toast("分享图片已导入到 [share] 文件夹")
        }
    }
}
