package com.meme.random.data

data class GridConfig(val rows: Int = 1, val cols: Int = 1) {
    fun clamped(): GridConfig = GridConfig(rows.coerceIn(1, 6), cols.coerceIn(1, 4))
    val total: Int get() = rows * cols
}

data class MemeTag(
    val text: String = "",
    val category: String? = null,
    val tags: List<String> = emptyList(),
    val src: String = "user",
)

data class MemeUsage(val count: Int = 0, val lastUsed: Long = 0L)

sealed interface MemeFilter {
    data class Category(val value: String) : MemeFilter
    data class Sort(val value: String) : MemeFilter
}

data class CellInfo(
    val name: String? = null,
    val weight: Int = 1,
    val desc: String = "",
)

data class PersonaRecord(
    val scores: Map<String, Double> = emptyMap(),
    val desc: String = "",
    val tags: List<String> = emptyList(),
    val category: String? = null,
)

data class PersonaIndex(
    val fallback: Boolean = true,
    val items: Map<String, PersonaRecord> = emptyMap(),
    val hash: Map<String, String> = emptyMap(),
)

data class ReindexResult(val memes: List<String>, val droppedCount: Int)

data class Persona(val id: String, val name: String, val self: String)

object Personas {
    val list = listOf(
        Persona("P1", "限量热情者", "想主动热一下"),
        Persona("P2", "少年音点火者", "这个我好喜欢"),
        Persona("P3", "过载透明者", "我快没电了"),
        Persona("P4", "温柔锋刃", "到此为止"),
        Persona("P5", "浪漫纵火者", "想认真说点"),
    )
    private val map = list.associateBy { it.id }
    fun byId(id: String?): Persona? = if (id == null) null else map[id]
    fun displayName(id: String?): String = byId(id)?.let { "${it.id} · ${it.name}" } ?: (id ?: "")
    fun selfOf(id: String?): String = byId(id)?.self ?: ""
}

object SortLabels {
    const val ORDER = "order"
    const val MOST = "most"
    const val RECENT = "recent"
    fun label(value: String): String = when (value) {
        ORDER -> "顺序浏览"
        MOST -> "最多使用"
        RECENT -> "最近使用"
        else -> value
    }
}
