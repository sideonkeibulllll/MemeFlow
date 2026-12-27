package com.meme.random.data

import org.json.JSONArray
import org.json.JSONObject
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import java.util.TimeZone

/** 与旧版 localStorage / 导出配置完全一致的 JSON 结构，保证旧配置可以直接导入。 */
object JsonCodec {

    fun weightsToJson(map: Map<String, Int>): JSONObject {
        val o = JSONObject()
        map.forEach { (k, v) -> o.put(k, v) }
        return o
    }

    fun weightsFromJson(o: JSONObject): MutableMap<String, Int> {
        val out = LinkedHashMap<String, Int>()
        val keys = o.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            out[k] = o.optInt(k, 1)
        }
        return out
    }

    fun tagsToJson(map: Map<String, MemeTag>): JSONObject {
        val o = JSONObject()
        map.forEach { (k, t) ->
            val item = JSONObject()
            item.put("text", t.text)
            item.put("category", t.category ?: JSONObject.NULL)
            item.put("tags", JSONArray(t.tags))
            item.put("src", t.src)
            o.put(k, item)
        }
        return o
    }

    fun tagsFromJson(o: JSONObject): MutableMap<String, MemeTag> {
        val out = LinkedHashMap<String, MemeTag>()
        val keys = o.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            val item = o.optJSONObject(k) ?: continue
            val text = if (item.isNull("text")) "" else item.optString("text", "")
            val category = if (item.isNull("category")) {
                null
            } else {
                item.optString("category", "").takeIf { it.isNotEmpty() && it != "null" }
            }
            val tags = ArrayList<String>()
            item.optJSONArray("tags")?.let { arr ->
                for (i in 0 until arr.length()) {
                    val s = arr.optString(i, "")
                    if (s.isNotEmpty()) tags.add(s)
                }
            }
            val src = if (item.isNull("src")) "user" else item.optString("src", "user").ifEmpty { "user" }
            out[k] = MemeTag(text, category, tags, src)
        }
        return out
    }

    fun usageToJson(map: Map<String, MemeUsage>): JSONObject {
        val o = JSONObject()
        map.forEach { (k, u) ->
            o.put(k, JSONObject().put("count", u.count).put("lastUsed", u.lastUsed))
        }
        return o
    }

    fun usageFromJson(o: JSONObject): MutableMap<String, MemeUsage> {
        val out = LinkedHashMap<String, MemeUsage>()
        val keys = o.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            val item = o.optJSONObject(k) ?: continue
            out[k] = MemeUsage(item.optInt("count", 0), item.optLong("lastUsed", 0L))
        }
        return out
    }

    fun starredToJson(set: Set<String>): JSONObject {
        val o = JSONObject()
        set.forEach { o.put(it, true) }
        return o
    }

    fun starredFromJson(o: JSONObject): MutableSet<String> {
        val out = LinkedHashSet<String>()
        val keys = o.keys()
        while (keys.hasNext()) {
            val k = keys.next()
            if (o.optBoolean(k, false)) out.add(k)
        }
        return out
    }

    fun isoNow(): String {
        val fmt = SimpleDateFormat("yyyy-MM-dd'T'HH:mm:ss.SSS'Z'", Locale.US)
        fmt.timeZone = TimeZone.getTimeZone("UTC")
        return fmt.format(Date())
    }

    /** 导出配置：{ version, exportTime, gridConfig, weights, tags, usage, starred }，2 空格缩进。 */
    fun exportJson(
        grid: GridConfig,
        weights: Map<String, Int>,
        tags: Map<String, MemeTag>,
        usage: Map<String, MemeUsage>,
        starred: Set<String>,
    ): String {
        val root = JSONObject()
        root.put("version", "1.0")
        root.put("exportTime", isoNow())
        root.put("gridConfig", JSONObject().put("rows", grid.rows).put("cols", grid.cols))
        root.put("weights", weightsToJson(weights))
        root.put("tags", tagsToJson(tags))
        root.put("usage", usageToJson(usage))
        root.put("starred", starredToJson(starred))
        return root.toString(2)
    }
}
