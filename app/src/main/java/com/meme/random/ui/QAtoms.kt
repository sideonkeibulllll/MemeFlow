package com.meme.random.ui

import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.spring
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.interaction.collectIsPressedAsState
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ExperimentalLayoutApi
import androidx.compose.foundation.layout.FlowRow
import androidx.compose.foundation.layout.PaddingValues
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.CircularProgressIndicator
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.material3.ripple
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.Dp
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import com.meme.random.theme.LocalCopy
import com.meme.random.theme.LocalQ
import com.meme.random.theme.QEase
import com.meme.random.theme.QIcons
import com.meme.random.theme.QRadius
import com.meme.random.theme.QType
import androidx.compose.animation.core.tween

/* ----------------------------------------------------------------------------
 * 按钮家族
 * ------------------------------------------------------------------------- */

enum class BtnVariant { Filled, Tonal, Outlined, Ghost, Danger }
enum class BtnSize { Sm, Md, Lg }

@Composable
fun QButton(
    text: String,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    variant: BtnVariant = BtnVariant.Filled,
    size: BtnSize = BtnSize.Md,
    icon: ImageVector? = null,
    enabled: Boolean = true,
    loading: Boolean = false,
) {
    val c = LocalQ.current
    val haptics = LocalHapticFeedback.current
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(
        targetValue = if (pressed && enabled) 0.955f else 1f,
        animationSpec = spring(dampingRatio = 0.5f, stiffness = 1400f),
        label = "btnScale",
    )
    val bg: Color
    val fg: Color
    val border: Color?
    when (variant) {
        BtnVariant.Filled -> { bg = c.primary; fg = c.onPrimary; border = null }
        BtnVariant.Tonal -> { bg = c.container; fg = c.onContainer; border = null }
        BtnVariant.Outlined -> { bg = Color.Transparent; fg = c.ink; border = c.line }
        BtnVariant.Ghost -> { bg = Color.Transparent; fg = c.primary; border = null }
        BtnVariant.Danger -> { bg = c.error; fg = if (c.dark) Color(0xFF2A0A08) else Color.White; border = null }
    }
    val height = when (size) { BtnSize.Sm -> 36.dp; BtnSize.Md -> 44.dp; BtnSize.Lg -> 52.dp }
    val hpad = when (size) { BtnSize.Sm -> 14.dp; BtnSize.Md -> 20.dp; BtnSize.Lg -> 26.dp }
    val fs = when (size) { BtnSize.Sm -> 13.sp; BtnSize.Md -> 14.sp; BtnSize.Lg -> 15.sp }
    val active = enabled && !loading
    val alpha = if (active) 1f else 0.42f

    Box(
        modifier = modifier
            .graphicsLayer { scaleX = scale; scaleY = scale; this.alpha = alpha }
            .height(height)
            .clip(CircleShape)
            .background(bg)
            .then(if (border != null) Modifier.border(1.dp, border, CircleShape) else Modifier)
            .clickable(
                interactionSource = interaction,
                indication = ripple(color = fg),
                enabled = active,
            ) {
                haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                onClick()
            }
            .padding(horizontal = hpad),
        contentAlignment = Alignment.Center,
    ) {
        if (loading) {
            CircularProgressIndicator(
                modifier = Modifier.size(16.dp),
                color = fg,
                strokeWidth = 2.dp,
            )
        } else {
            Row(verticalAlignment = Alignment.CenterVertically, horizontalArrangement = Arrangement.spacedBy(6.dp)) {
                if (icon != null) {
                    Icon(icon, contentDescription = null, tint = fg, modifier = Modifier.size(if (size == BtnSize.Sm) 16.dp else 18.dp))
                }
                Text(text, color = fg, fontSize = fs, fontWeight = FontWeight.SemiBold, letterSpacing = 0.2.sp, maxLines = 1)
            }
        }
    }
}

/** 圆形图标按钮；filled=true 时带底色与描边 */
@Composable
fun QIconButton(
    icon: ImageVector,
    onClick: () -> Unit,
    modifier: Modifier = Modifier,
    contentDescription: String? = null,
    tint: Color? = null,
    filled: Boolean = false,
    size: Dp = 44.dp,
    iconSize: Dp = 20.dp,
    enabled: Boolean = true,
) {
    val c = LocalQ.current
    val haptics = LocalHapticFeedback.current
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(
        targetValue = if (pressed && enabled) 0.92f else 1f,
        animationSpec = spring(dampingRatio = 0.5f, stiffness = 1400f),
        label = "iconBtnScale",
    )
    val bg = when {
        !filled -> Color.Transparent
        else -> c.surface
    }
    Box(
        modifier = modifier
            .graphicsLayer { scaleX = scale; scaleY = scale; alpha = if (enabled) 1f else 0.4f }
            .size(size)
            .clip(CircleShape)
            .background(bg)
            .then(if (filled) Modifier.border(1.dp, c.line, CircleShape) else Modifier)
            .clickable(interactionSource = interaction, indication = ripple(color = tint ?: c.ink), enabled = enabled) {
                haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                onClick()
            },
        contentAlignment = Alignment.Center,
    ) {
        Icon(icon, contentDescription = contentDescription, tint = tint ?: c.ink, modifier = Modifier.size(iconSize))
    }
}

/* ----------------------------------------------------------------------------
 * 容器
 * ------------------------------------------------------------------------- */

@Composable
fun Panel(
    modifier: Modifier = Modifier,
    padding: Dp = 16.dp,
    color: Color? = null,
    radius: Dp = QRadius.lg,
    border: Boolean = true,
    content: @Composable () -> Unit,
) {
    val c = LocalQ.current
    val shape = RoundedCornerShape(radius)
    Box(
        modifier = modifier
            .clip(shape)
            .background(color ?: c.surface)
            .then(if (border) Modifier.border(1.dp, c.lineSoft, shape) else Modifier)
            .padding(padding),
    ) { content() }
}

@Composable
fun DividerLine(modifier: Modifier = Modifier, color: Color? = null) {
    val c = LocalQ.current
    Box(modifier.fillMaxWidth().height(1.dp).background(color ?: c.lineSoft))
}

/* ----------------------------------------------------------------------------
 * 文本与标签
 * ------------------------------------------------------------------------- */

@Composable
fun SubHead(title: String, note: String? = null, modifier: Modifier = Modifier) {
    val c = LocalQ.current
    Row(modifier.fillMaxWidth().padding(top = 28.dp, bottom = 12.dp), verticalAlignment = Alignment.Bottom) {
        Text(title, style = QType.h3, color = c.ink)
        if (note != null) {
            Spacer(Modifier.width(8.dp))
            Text(note, style = QType.monoSmall, color = c.inkFaint)
        }
    }
}

@Composable
fun QTag(
    text: String,
    color: Color? = null,
    modifier: Modifier = Modifier,
    solid: Boolean = false,
) {
    val c = LocalQ.current
    val tint = color ?: c.primary
    Box(
        modifier = modifier
            .clip(CircleShape)
            .background(if (solid) tint else tint.copy(alpha = if (c.dark) 0.18f else 0.12f))
            .padding(horizontal = 9.dp, vertical = 3.dp),
    ) {
        Text(
            text,
            style = QType.label,
            color = if (solid) c.bg else tint,
            maxLines = 1,
        )
    }
}

@Composable
fun QChip(
    text: String,
    selected: Boolean = false,
    onClick: (() -> Unit)? = null,
    modifier: Modifier = Modifier,
    dot: Color? = null,
) {
    val c = LocalQ.current
    val bg by animateColorAsState(if (selected) c.primary else c.surface, tween(180, easing = QEase.standard), label = "chipBg")
    val fg by animateColorAsState(if (selected) c.onPrimary else c.inkSoft, tween(180, easing = QEase.standard), label = "chipFg")
    val haptics = LocalHapticFeedback.current
    Row(
        modifier = modifier
            .clip(CircleShape)
            .background(bg)
            .border(1.dp, if (selected) Color.Transparent else c.line, CircleShape)
            .then(
                if (onClick != null) Modifier.clickable(
                    interactionSource = remember { MutableInteractionSource() },
                    indication = ripple(color = c.primary),
                ) { haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove); onClick() } else Modifier
            )
            .padding(horizontal = 14.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp),
    ) {
        if (dot != null) Box(Modifier.size(7.dp).clip(CircleShape).background(dot))
        Text(text, style = QType.label, color = fg, maxLines = 1)
    }
}

/* ----------------------------------------------------------------------------
 * 色块与令牌行
 * ------------------------------------------------------------------------- */

@Composable
fun Swatch(
    name: String,
    hex: String,
    color: Color,
    modifier: Modifier = Modifier,
    darkText: Boolean? = null,
    onClick: (() -> Unit)? = null,
) {
    val c = LocalQ.current
    val copy = LocalCopy.current
    val haptics = LocalHapticFeedback.current
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(if (pressed) 0.96f else 1f, spring(dampingRatio = 0.55f, stiffness = 1200f), label = "swatchScale")
    val useDarkText = darkText ?: (color.luminanceCompat() > 0.5f)
    Column(
        modifier = modifier
            .graphicsLayer { scaleX = scale; scaleY = scale }
            .clip(RoundedCornerShape(QRadius.md))
            .clickable(interactionSource = interaction, indication = ripple(color = c.primary)) {
                haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                if (onClick != null) onClick() else copy(hex)
            },
    ) {
        Box(
            modifier = Modifier
                .fillMaxWidth()
                .height(64.dp)
                .clip(RoundedCornerShape(QRadius.md))
                .background(color)
                .border(1.dp, if (useDarkText) Color.Black.copy(alpha = 0.06f) else Color.White.copy(alpha = 0.10f), RoundedCornerShape(QRadius.md)),
            contentAlignment = Alignment.BottomStart,
        ) {
            if (useDarkText) {
                Text(
                    hex.removePrefix("#"),
                    style = QType.monoSmall,
                    color = Color(0xFF101715).copy(alpha = 0.55f),
                    modifier = Modifier.padding(8.dp),
                )
            }
        }
        Spacer(Modifier.height(6.dp))
        Text(name, style = QType.label, color = c.ink, maxLines = 1)
        Text(hex.uppercase(), style = QType.monoSmall, color = c.inkFaint, maxLines = 1)
    }
}

private fun Color.luminanceCompat(): Float {
    val r = red; val g = green; val b = blue
    return 0.299f * r + 0.587f * g + 0.114f * b
}

@Composable
fun TokenRow(
    name: String,
    value: String,
    modifier: Modifier = Modifier,
    preview: (@Composable () -> Unit)? = null,
) {
    val c = LocalQ.current
    val copy = LocalCopy.current
    val haptics = LocalHapticFeedback.current
    Row(
        modifier = modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(10.dp))
            .clickable(interactionSource = remember { MutableInteractionSource() }, indication = ripple(color = c.primary)) {
                haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                copy(value)
            }
            .padding(horizontal = 4.dp, vertical = 9.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (preview != null) {
            Box(Modifier.size(18.dp), contentAlignment = Alignment.Center) { preview() }
            Spacer(Modifier.width(10.dp))
        }
        Text(name, style = QType.mono, color = c.inkSoft, modifier = Modifier.weight(1f))
        Text(
            value,
            style = if (value.length > 22) QType.monoSmall else QType.mono,
            color = c.ink,
            maxLines = 1,
            overflow = TextOverflow.Ellipsis,
            modifier = Modifier.weight(1f, fill = false),
        )
        Spacer(Modifier.width(8.dp))
        Icon(QIcons.copy, contentDescription = null, tint = c.inkFaint, modifier = Modifier.size(13.dp))
    }
}

/* ----------------------------------------------------------------------------
 * 排布工具
 * ------------------------------------------------------------------------- */

@OptIn(ExperimentalLayoutApi::class)
@Composable
fun WrapRow(
    modifier: Modifier = Modifier,
    h: Dp = 8.dp,
    v: Dp = 8.dp,
    content: @Composable () -> Unit,
) {
    FlowRow(
        modifier = modifier,
        horizontalArrangement = Arrangement.spacedBy(h),
        verticalArrangement = Arrangement.spacedBy(v),
    ) { content() }
}

@Composable
fun Gap(h: Dp = 0.dp, v: Dp = 0.dp) {
    if (h > 0.dp) Spacer(Modifier.width(h))
    if (v > 0.dp) Spacer(Modifier.height(v))
}

/* ----------------------------------------------------------------------------
 * 章节标题与分段控件
 * ------------------------------------------------------------------------- */

@Composable
fun SectionHead(num: String, title: String, en: String, lead: String) {
    val c = LocalQ.current
    Column(Modifier.fillMaxWidth().padding(top = 52.dp, bottom = 4.dp)) {
        Row(verticalAlignment = Alignment.CenterVertically) {
            Text(num, style = QType.mono, color = c.primary)
            Spacer(Modifier.width(10.dp))
            Box(Modifier.width(22.dp).height(1.dp).background(c.line))
            Spacer(Modifier.width(10.dp))
            Text(en.uppercase(), style = QType.over, color = c.inkFaint)
        }
        Spacer(Modifier.height(10.dp))
        Text(title, style = QType.h1, color = c.ink)
        Spacer(Modifier.height(10.dp))
        Text(lead, style = QType.body, color = c.inkSoft)
    }
}

@Composable
fun Segmented(
    options: List<String>,
    selected: Int,
    onSelect: (Int) -> Unit,
    modifier: Modifier = Modifier,
) {
    val c = LocalQ.current
    val haptics = LocalHapticFeedback.current
    Row(
        modifier = modifier
            .clip(CircleShape)
            .background(c.surfaceLow)
            .padding(3.dp),
    ) {
        options.forEachIndexed { i, label ->
            val on = i == selected
            val bg by animateColorAsState(if (on) c.surface else Color.Transparent, tween(200, easing = QEase.standard), label = "segBg")
            val fg by animateColorAsState(if (on) c.primary else c.inkSoft, tween(200, easing = QEase.standard), label = "segFg")
            Box(
                modifier = Modifier
                    .weight(1f)
                    .clip(CircleShape)
                    .background(bg)
                    .clickable(
                        interactionSource = remember { MutableInteractionSource() },
                        indication = null,
                    ) {
                        if (i != selected) {
                            haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                            onSelect(i)
                        }
                    }
                    .padding(vertical = 9.dp),
                contentAlignment = Alignment.Center,
            ) {
                Text(label, style = QType.label, color = fg, maxLines = 1)
            }
        }
    }
}

/** 通用可点卡片（带按压缩放） */
@Composable
fun PressCard(
    modifier: Modifier = Modifier,
    onClick: () -> Unit,
    radius: Dp = QRadius.lg,
    color: Color? = null,
    border: Boolean = true,
    padding: PaddingValues = PaddingValues(16.dp),
    content: @Composable () -> Unit,
) {
    val c = LocalQ.current
    val haptics = LocalHapticFeedback.current
    val interaction = remember { MutableInteractionSource() }
    val pressed by interaction.collectIsPressedAsState()
    val scale by animateFloatAsState(if (pressed) 0.975f else 1f, spring(dampingRatio = 0.6f, stiffness = 1000f), label = "pressCardScale")
    val shape = RoundedCornerShape(radius)
    Box(
        modifier = modifier
            .graphicsLayer { scaleX = scale; scaleY = scale }
            .clip(shape)
            .background(color ?: c.surface)
            .then(if (border) Modifier.border(1.dp, c.lineSoft, shape) else Modifier)
            .clickable(interactionSource = interaction, indication = ripple(color = c.primary)) {
                haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                onClick()
            }
            .padding(padding),
    ) { content() }
}
