package com.meme.random.data

import kotlin.math.exp
import kotlin.math.ln
import kotlin.math.max
import kotlin.math.sqrt
import kotlin.random.Random

/**
 * 轻量表情推荐器：
 * - 偏好：用户权重取对数饱和，避免个别图霸屏
 * - 探索：分享次数越少加成越高，保证冷启动/新图有机会冒头
 * - 冷却：刚展示过的图按指数恢复到正常权重，避免短时间重复
 * - 多样性：同页同分类的图逐个降权，避免整页同一个状态
 * - 抽样：Efraimidis–Spirakis 加权无放回抽样，每张图都有正权重
 */
class MemeRecommender(private val random: Random = Random.Default) {

    private data class Candidate(
        val name: String,
        val base: Double,
        val category: String?,
    )

    fun recommendPage(
        pool: List<String>,
        count: Int,
        weights: Map<String, Int>,
        usage: Map<String, MemeUsage>,
        tags: Map<String, MemeTag>,
        lastShown: Map<String, Long>,
        exclude: Set<String>,
        now: Long,
    ): List<String?> {
        if (count <= 0) return emptyList()
        if (pool.isEmpty()) return List(count) { null }

        var candidates = buildCandidates(pool, weights, usage, tags, lastShown, exclude, now)
        if (candidates.isEmpty() && exclude.isNotEmpty()) {
            candidates = buildCandidates(pool, weights, usage, tags, lastShown, emptySet(), now)
        }
        if (candidates.isEmpty()) return List(count) { null }

        val n = candidates.size
        val maxBase = candidates.maxOf { it.base }
        val floor = maxBase * MIN_WEIGHT_RATIO
        val picked = BooleanArray(n)
        val categoryCounts = HashMap<String, Int>()
        var pickedInRound = 0
        val result = ArrayList<String?>(count)

        repeat(count) {
            if (pickedInRound >= n) {
                picked.fill(false)
                pickedInRound = 0
            }
            var bestIndex = -1
            var bestKey = Double.NEGATIVE_INFINITY
            for (i in 0 until n) {
                if (picked[i]) continue
                val c = candidates[i]
                val catCount = c.category?.let { categoryCounts[it] } ?: 0
                val diversity = if (catCount > 0) 1.0 / (1.0 + CATEGORY_PENALTY * catCount) else 1.0
                val weight = max(c.base * diversity, floor)
                val u = random.nextDouble().coerceIn(1e-12, 1.0 - 1e-12)
                val key = ln(u) / weight
                if (key > bestKey) {
                    bestKey = key
                    bestIndex = i
                }
            }
            if (bestIndex < 0) {
                result.add(null)
            } else {
                picked[bestIndex] = true
                pickedInRound++
                val c = candidates[bestIndex]
                result.add(c.name)
                if (c.category != null) {
                    categoryCounts[c.category] = (categoryCounts[c.category] ?: 0) + 1
                }
            }
        }
        return result
    }

    private fun buildCandidates(
        pool: List<String>,
        weights: Map<String, Int>,
        usage: Map<String, MemeUsage>,
        tags: Map<String, MemeTag>,
        lastShown: Map<String, Long>,
        exclude: Set<String>,
        now: Long,
    ): List<Candidate> {
        val out = ArrayList<Candidate>(pool.size)
        for (name in pool) {
            if (name in exclude) continue
            val weight = (weights[name] ?: 1).coerceAtLeast(1)
            val pref = 1.0 + ln(weight.toDouble())
            val usedCount = usage[name]?.count ?: 0
            val explore = 1.0 + EXPLORATION_STRENGTH / sqrt(1.0 + usedCount.toDouble())
            val last = lastShown[name]
            val decay = if (last == null || last <= 0L) {
                1.0
            } else {
                val elapsed = (now - last).coerceAtLeast(0L)
                val recovery = 1.0 - exp(-elapsed.toDouble() / COOLDOWN_TAU_MS)
                COOLDOWN_FLOOR + (1.0 - COOLDOWN_FLOOR) * recovery
            }
            out.add(Candidate(name, pref * explore * decay, tags[name]?.category))
        }
        return out
    }

    companion object {
        private const val MIN_WEIGHT_RATIO = 0.03
        private const val CATEGORY_PENALTY = 0.8
        private const val EXPLORATION_STRENGTH = 0.6
        private const val COOLDOWN_FLOOR = 0.12
        private const val COOLDOWN_TAU_MS = 6 * 60 * 60 * 1000.0
    }
}
