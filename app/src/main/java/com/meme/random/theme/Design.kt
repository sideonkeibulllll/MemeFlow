package com.meme.random.theme

import androidx.compose.animation.core.CubicBezierEasing
import androidx.compose.animation.core.Easing
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.MaterialTheme
import androidx.compose.material3.Shapes
import androidx.compose.material3.darkColorScheme
import androidx.compose.material3.lightColorScheme
import androidx.compose.runtime.Composable
import androidx.compose.runtime.CompositionLocalProvider
import androidx.compose.runtime.remember
import androidx.compose.runtime.staticCompositionLocalOf
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.lerp
import androidx.compose.ui.graphics.luminance
import androidx.compose.ui.text.TextStyle
import androidx.compose.ui.text.font.FontFamily
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp

/* ----------------------------------------------------------------------------
 * 青岚设计语言 · 令牌定义
 * 所有界面颜色、字号、圆角、动效都从这里取值，图鉴展示的就是它本身。
 * ------------------------------------------------------------------------- */

val Paper = Color(0xFFFFFFFF)
val InkBlack = Color(0xFF0A1412)

fun contrastOn(bg: Color): Color = if (bg.luminance() > 0.46f) InkBlack else Color.White

fun mix(a: Color, b: Color, t: Float): Color = lerp(a, b, t)

/** #RRGGBB 大写十六进制 */
fun hex(c: Color): String {
    val r = (c.red * 255f + 0.5f).toInt().coerceIn(0, 255)
    val g = (c.green * 255f + 0.5f).toInt().coerceIn(0, 255)
    val b = (c.blue * 255f + 0.5f).toInt().coerceIn(0, 255)
    return "#%02X%02X%02X".format(r, g, b)
}

/** WCAG 对比度 */
fun contrastRatio(a: Color, b: Color): Float {
    val la = a.luminance() + 0.05f
    val lb = b.luminance() + 0.05f
    return if (la > lb) la / lb else lb / la
}

/** 六套强调色。seed 为浅色模式主色，seedDark 为深色模式主色。 */
data class Accent(
    val id: String,
    val name: String,
    val en: String,
    val note: String,
    val seed: Color,
    val seedDark: Color,
)

val ACCENTS: List<Accent> = listOf(
    Accent("qinglan", "青岚", "Celadon", "龙泉青瓷的釉色，安静而有水分", Color(0xFF2D7866), Color(0xFF84D3BD)),
    Accent("zhusha", "朱砂", "Cinnabar", "旧时印泥的红，克制而笃定", Color(0xFFB44A33), Color(0xFFF2A48F)),
    Accent("dianqing", "靛青", "Indigo", "蓝染缸里最深的一抹，清冷通透", Color(0xFF3D5CA8), Color(0xFFA9BDF4)),
    Accent("jingui", "金桂", "Osmanthus", "秋日桂花的暖金，温柔不刺眼", Color(0xFF9E7420), Color(0xFFE8C173)),
    Accent("zitan", "紫檀", "Rosewood", "木器打磨后的紫褐，沉稳内敛", Color(0xFF7A4C8C), Color(0xFFD3A9E4)),
    Accent("songyan", "松烟", "Pine Soot", "松烟制墨的灰黑，极简主义", Color(0xFF44504D), Color(0xFFBCC9C5)),
)

val DEFAULT_ACCENT = ACCENTS.first()

enum class ModeSetting { Light, Dark, System }

/** 一整套随主题变化的语义色。 */
data class QColors(
    val dark: Boolean,
    val accent: Accent,
    val bg: Color,
    val surface: Color,
    val surfaceLow: Color,
    val surfaceHigh: Color,
    val ink: Color,
    val inkSoft: Color,
    val inkFaint: Color,
    val line: Color,
    val lineSoft: Color,
    val primary: Color,
    val onPrimary: Color,
    val container: Color,
    val onContainer: Color,
    val soft: Color,
    val success: Color,
    val successContainer: Color,
    val warning: Color,
    val warningContainer: Color,
    val error: Color,
    val errorContainer: Color,
) {
    /** 主色的十个色阶（用于色彩章节与主题预览） */
    val scale: List<Color> get() = primaryScale(accent, dark)
}

fun buildPalette(accent: Accent, dark: Boolean): QColors {
    return if (!dark) {
        val p = accent.seed
        QColors(
            dark = false,
            accent = accent,
            bg = Color(0xFFF4F7F5),
            surface = Color(0xFFFFFFFF),
            surfaceLow = Color(0xFFEDF2EF),
            surfaceHigh = Color(0xFFE3EAE6),
            ink = Color(0xFF16201D),
            inkSoft = Color(0xFF52605B),
            inkFaint = Color(0xFF84928C),
            line = Color(0xFFDBE3DF),
            lineSoft = Color(0xFFE9EFEC),
            primary = p,
            onPrimary = contrastOn(p),
            container = mix(p, Paper, 0.86f),
            onContainer = mix(p, InkBlack, 0.42f),
            soft = p.copy(alpha = 0.10f),
            success = Color(0xFF2C8763),
            successContainer = Color(0xFFDCF1E7),
            warning = Color(0xFFAD791F),
            warningContainer = Color(0xFFF7EAD2),
            error = Color(0xFFC14B41),
            errorContainer = Color(0xFFF9E2DF),
        )
    } else {
        val p = accent.seedDark
        QColors(
            dark = true,
            accent = accent,
            bg = Color(0xFF0B1110),
            surface = Color(0xFF131C1A),
            surfaceLow = Color(0xFF182321),
            surfaceHigh = Color(0xFF1F2C29),
            ink = Color(0xFFE5EDE9),
            inkSoft = Color(0xFF9CABA6),
            inkFaint = Color(0xFF6E7D78),
            line = Color(0xFF293633),
            lineSoft = Color(0xFF1D2926),
            primary = p,
            onPrimary = contrastOn(p),
            container = mix(p, Color(0xFF0B1110), 0.82f),
            onContainer = mix(p, Color.White, 0.72f),
            soft = p.copy(alpha = 0.14f),
            success = Color(0xFF6AC49C),
            successContainer = mix(Color(0xFF6AC49C), Color(0xFF0B1110), 0.82f),
            warning = Color(0xFFE0B064),
            warningContainer = mix(Color(0xFFE0B064), Color(0xFF0B1110), 0.82f),
            error = Color(0xFFF09A90),
            errorContainer = mix(Color(0xFFF09A90), Color(0xFF0B1110), 0.82f),
        )
    }
}

/** 生成 50 → 950 十阶色板 */
fun primaryScale(accent: Accent, dark: Boolean): List<Color> {
    val base = if (dark) accent.seedDark else accent.seed
    val low = if (dark) Color(0xFF070C0B) else Color.White
    val high = if (dark) Color.White else Color(0xFF07110E)
    val lightSteps = listOf(0.94f, 0.86f, 0.74f, 0.58f, 0.40f)
    val darkSteps = listOf(0.14f, 0.30f, 0.46f, 0.62f, 0.78f)
    return lightSteps.map { mix(base, low, it) } + listOf(base) + darkSteps.map { mix(base, high, it) }
}

/** 圆角阶梯（dp） */
object QRadius {
    val xs = 6.dp
    val sm = 10.dp
    val md = 16.dp
    val lg = 22.dp
    val xl = 28.dp
    val pill = RoundedCornerShape(50)
}

/** 间距阶梯：4pt 栅格 */
object QSpace {
    val x1 = 4.dp
    val x2 = 8.dp
    val x3 = 12.dp
    val x4 = 16.dp
    val x5 = 20.dp
    val x6 = 24.dp
    val x8 = 32.dp
    val x10 = 40.dp
    val x12 = 48.dp
}

/** 缓动曲线 */
object QEase {
    val standard: Easing = CubicBezierEasing(0.2f, 0f, 0f, 1f)
    val emphasized: Easing = CubicBezierEasing(0.05f, 0.7f, 0.1f, 1f)
    val decel: Easing = CubicBezierEasing(0f, 0f, 0.2f, 1f)
    val accel: Easing = CubicBezierEasing(0.4f, 0f, 1f, 1f)
    val overshoot: Easing = CubicBezierEasing(0.34f, 1.56f, 0.64f, 1f)
}

/** 时长阶梯（毫秒） */
object QTime {
    const val instant = 90
    const val quick = 160
    const val normal = 260
    const val slow = 380
    const val lazy = 520
}

/** 字阶 */
object QType {
    val hero = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Bold, fontSize = 68.sp, lineHeight = 74.sp, letterSpacing = (-2.4).sp)
    val display = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Bold, fontSize = 40.sp, lineHeight = 46.sp, letterSpacing = (-1.0).sp)
    val h1 = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Bold, fontSize = 30.sp, lineHeight = 38.sp, letterSpacing = (-0.6).sp)
    val h2 = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Bold, fontSize = 23.sp, lineHeight = 31.sp, letterSpacing = (-0.3).sp)
    val h3 = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.SemiBold, fontSize = 18.sp, lineHeight = 26.sp, letterSpacing = (-0.1).sp)
    val sub = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.SemiBold, fontSize = 15.sp, lineHeight = 23.sp)
    val body = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Normal, fontSize = 15.sp, lineHeight = 25.sp, letterSpacing = 0.1.sp)
    val small = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Normal, fontSize = 13.sp, lineHeight = 21.sp, letterSpacing = 0.1.sp)
    val label = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.SemiBold, fontSize = 12.sp, lineHeight = 16.sp, letterSpacing = 0.4.sp)
    val over = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Bold, fontSize = 11.sp, lineHeight = 14.sp, letterSpacing = 1.6.sp)
    val mono = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Medium, fontSize = 12.sp, lineHeight = 18.sp, letterSpacing = 0.2.sp)
    val monoSmall = TextStyle(fontFamily = FontFamily.Monospace, fontWeight = FontWeight.Normal, fontSize = 10.sp, lineHeight = 15.sp, letterSpacing = 0.2.sp)
    val num = TextStyle(fontFamily = FontFamily.Default, fontWeight = FontWeight.Bold, fontSize = 34.sp, lineHeight = 38.sp, letterSpacing = (-0.8).sp, fontFeatureSettings = "tnum")
}

/** 页面最大内容宽度：手机 20dp 边距，宽屏居中收窄 */
val PageHPad = 20.dp

val LocalQ = staticCompositionLocalOf { buildPalette(DEFAULT_ACCENT, false) }

/** 全局「复制」回调：点击色块/令牌时走它，弹提示条。 */
val LocalCopy = staticCompositionLocalOf<(String) -> Unit> { {} }

@Composable
fun QinglanTheme(accent: Accent, dark: Boolean, content: @Composable () -> Unit) {
    val q = remember(accent, dark) { buildPalette(accent, dark) }
    val scheme = remember(q) {
        if (q.dark) {
            darkColorScheme(
                primary = q.primary,
                onPrimary = q.onPrimary,
                primaryContainer = q.container,
                onPrimaryContainer = q.onContainer,
                secondary = q.primary,
                onSecondary = q.onPrimary,
                secondaryContainer = q.container,
                onSecondaryContainer = q.onContainer,
                tertiary = q.primary,
                onTertiary = q.onPrimary,
                background = q.bg,
                onBackground = q.ink,
                surface = q.surface,
                onSurface = q.ink,
                surfaceVariant = q.surfaceLow,
                onSurfaceVariant = q.inkSoft,
                surfaceContainer = q.surface,
                surfaceContainerHigh = q.surfaceHigh,
                outline = q.line,
                outlineVariant = q.lineSoft,
                error = q.error,
                onError = Color(0xFF2A0A08),
                errorContainer = q.errorContainer,
                onErrorContainer = q.error,
                scrim = Color.Black,
            )
        } else {
            lightColorScheme(
                primary = q.primary,
                onPrimary = q.onPrimary,
                primaryContainer = q.container,
                onPrimaryContainer = q.onContainer,
                secondary = q.primary,
                onSecondary = q.onPrimary,
                secondaryContainer = q.container,
                onSecondaryContainer = q.onContainer,
                tertiary = q.primary,
                onTertiary = q.onPrimary,
                background = q.bg,
                onBackground = q.ink,
                surface = q.surface,
                onSurface = q.ink,
                surfaceVariant = q.surfaceLow,
                onSurfaceVariant = q.inkSoft,
                surfaceContainer = q.surface,
                surfaceContainerHigh = q.surfaceHigh,
                outline = q.line,
                outlineVariant = q.lineSoft,
                error = q.error,
                onError = Color.White,
                errorContainer = q.errorContainer,
                onErrorContainer = q.error,
                scrim = Color.Black,
            )
        }
    }
    val shapes = remember {
        Shapes(
            extraSmall = RoundedCornerShape(QRadius.xs),
            small = RoundedCornerShape(QRadius.sm),
            medium = RoundedCornerShape(QRadius.md),
            large = RoundedCornerShape(QRadius.lg),
            extraLarge = RoundedCornerShape(QRadius.xl),
        )
    }
    CompositionLocalProvider(LocalQ provides q) {
        MaterialTheme(colorScheme = scheme, shapes = shapes, content = content)
    }
}
