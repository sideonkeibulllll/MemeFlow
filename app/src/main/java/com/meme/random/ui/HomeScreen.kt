package com.meme.random.ui

import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.RepeatMode
import androidx.compose.animation.core.Spring
import androidx.compose.animation.core.animateFloat
import androidx.compose.animation.core.animateFloatAsState
import androidx.compose.animation.core.infiniteRepeatable
import androidx.compose.animation.core.rememberInfiniteTransition
import androidx.compose.animation.core.spring
import androidx.compose.animation.core.tween
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.gestures.awaitEachGesture
import androidx.compose.foundation.gestures.awaitFirstDown
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.BoxWithConstraints
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.statusBarsPadding
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.material3.ripple
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.graphicsLayer
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.input.pointer.pointerInput
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.platform.LocalDensity
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import coil.ImageLoader
import coil.compose.AsyncImage
import coil.request.ImageRequest
import com.meme.random.data.CellInfo
import com.meme.random.data.GridConfig
import com.meme.random.data.MemeFilter
import com.meme.random.data.Personas
import com.meme.random.data.SortLabels
import com.meme.random.theme.LocalQ
import com.meme.random.theme.QEase
import com.meme.random.theme.QIcons
import com.meme.random.theme.QRadius
import com.meme.random.theme.QType
import kotlinx.coroutines.withTimeoutOrNull
import java.io.File

@Composable
fun HomeScreen(controller: MemeFlowController) {
    Column(Modifier.fillMaxSize().statusBarsPadding()) {
        TopBar(controller)
        StatusChips(controller)
        GridArea(controller, Modifier.weight(1f).fillMaxWidth())
        BottomBar(controller)
    }
}

/* ------------------------------------------------------------------ 顶部悬浮栏 */

@Composable
private fun TopBar(controller: MemeFlowController) {
    val c = LocalQ.current
    Row(
        modifier = Modifier.fillMaxWidth().padding(horizontal = 20.dp).padding(top = 8.dp).height(44.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        QIconButton(
            icon = QIcons.search,
            onClick = { controller.openSearch() },
            filled = true,
            contentDescription = "搜索",
        )
        Spacer(Modifier.weight(1f))
        StatusCapsule(controller)
        Spacer(Modifier.weight(1f))
        QIconButton(
            icon = QIcons.sliders,
            onClick = { controller.openSettings() },
            filled = true,
            tint = c.primary,
            contentDescription = "设置",
        )
    }
}

@Composable
private fun StatusCapsule(controller: MemeFlowController) {
    val c = LocalQ.current
    val filter = controller.filter
    val historyBrowsing = controller.historyBrowsing
    val dotColor: Color
    val label: String
    val clearable: Boolean
    when {
        historyBrowsing -> {
            dotColor = c.warning
            label = "回看 ${controller.historyIndex + 1}/${controller.historySize}"
            clearable = false
        }
        filter is MemeFilter.Category -> {
            dotColor = c.primary
            label = Personas.displayName(filter.value)
            clearable = true
        }
        filter is MemeFilter.Sort -> {
            dotColor = c.primary
            label = SortLabels.label(filter.value)
            clearable = true
        }
        else -> {
            dotColor = c.primary
            label = if (controller.memes.isEmpty()) "全部" else "全部 · ${controller.memes.size} 张"
            clearable = false
        }
    }
    Row(
        modifier = Modifier
            .clip(CircleShape)
            .background(c.surface.copy(alpha = 0.86f))
            .border(1.dp, c.lineSoft, CircleShape)
            .then(
                if (clearable) Modifier.clickable(
                    interactionSource = remember { MutableInteractionSource() },
                    indication = ripple(color = c.primary),
                ) { controller.clearFilter() } else Modifier
            )
            .padding(horizontal = 14.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.size(6.dp).clip(CircleShape).background(dotColor))
        Spacer(Modifier.width(7.dp))
        Text(label, style = QType.label, color = c.ink, maxLines = 1)
        if (clearable) {
            Spacer(Modifier.width(6.dp))
            Icon(QIcons.close, contentDescription = "清除筛选", tint = c.inkFaint, modifier = Modifier.size(13.dp))
        }
    }
}

@Composable
private fun StatusChips(controller: MemeFlowController) {
    val c = LocalQ.current
    val filter = controller.filter
    val showHistory = controller.historyBrowsing
    val showFilter = filter != null && showHistory
    if (!showHistory && !showFilter) return
    Row(
        modifier = Modifier.fillMaxWidth().padding(top = 8.dp),
        horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterHorizontally),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        if (showHistory) {
            Row(
                modifier = Modifier
                    .clip(CircleShape)
                    .background(c.warningContainer)
                    .padding(horizontal = 12.dp, vertical = 6.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Icon(QIcons.clock, contentDescription = null, tint = c.warning, modifier = Modifier.size(13.dp))
                Spacer(Modifier.width(5.dp))
                Text(
                    "回看中 ${controller.historyIndex + 1}/${controller.historySize} · 点换一批前进",
                    style = QType.label,
                    color = c.warning,
                    maxLines = 1,
                )
            }
        }
        if (showFilter) {
            val label = when (filter) {
                is MemeFilter.Category -> Personas.displayName(filter.value)
                is MemeFilter.Sort -> SortLabels.label(filter.value)
            }
            Row(
                modifier = Modifier
                    .clip(CircleShape)
                    .background(c.soft)
                    .clickable(
                        interactionSource = remember { MutableInteractionSource() },
                        indication = ripple(color = c.primary),
                    ) { controller.clearFilter() }
                    .padding(horizontal = 12.dp, vertical = 6.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Text("筛选：$label", style = QType.label, color = c.onContainer, maxLines = 1)
                Spacer(Modifier.width(5.dp))
                Icon(QIcons.close, contentDescription = "清除筛选", tint = c.onContainer, modifier = Modifier.size(12.dp))
            }
        }
    }
}

/* ------------------------------------------------------------------ 网格区域 */

@Composable
private fun GridArea(controller: MemeFlowController, modifier: Modifier = Modifier) {
    val c = LocalQ.current
    val config = controller.gridConfig
    val cells = controller.cells
    BoxWithConstraints(modifier) {
        when {
            controller.initializing && controller.memes.isEmpty() -> LoadingGrid(config)
            controller.memes.isEmpty() -> EmptyLibrary(
                onReindex = { controller.reindex() },
                modifier = Modifier.align(Alignment.Center),
            )
            else -> {
                // 纯方格铺满：每格 1:1，边长取 min(可用宽/列数, 可用高/行数)，格间零间隙，
                // 图片在方格内正比例缩放（Fit，不裁切不溢出），尽量把图放大；
                // 格与格之间用 1dp 发丝线隔开，方便一眼分清边界。
                val cell = minOf(maxWidth / config.cols, maxHeight / config.rows)
                val cellPx = with(LocalDensity.current) { cell.roundToPx().coerceAtLeast(1) }
                LaunchedEffect(cellPx) { controller.setCellPixelSize(cellPx) }
                Box(
                    modifier = Modifier
                        .align(Alignment.Center)
                        .width(cell * config.cols)
                        .height(cell * config.rows),
                ) {
                    Column(Modifier.fillMaxSize()) {
                        for (r in 0 until config.rows) {
                            Row(Modifier.fillMaxWidth().height(cell)) {
                                for (col in 0 until config.cols) {
                                    val index = r * config.cols + col
                                    val cellInfo = cells.getOrNull(index) ?: CellInfo(null, 1, "")
                                    GridCell(
                                        cell = cellInfo,
                                        showInfo = controller.showCellInfo,
                                        file = cellInfo.name?.let { controller.fileFor(it) },
                                        cellPx = cellPx,
                                        imageLoader = controller.imageLoader,
                                        index = index,
                                        onTap = { controller.shareMeme(index) },
                                        onLongPress = { controller.openTagEdit(index) },
                                        modifier = Modifier.weight(1f).fillMaxHeight(),
                                    )
                                }
                            }
                        }
                    }
                    if (config.rows > 1 || config.cols > 1) {
                        val lineColor = c.line
                        Canvas(Modifier.matchParentSize()) {
                            val stroke = 1.dp.toPx()
                            for (i in 1 until config.cols) {
                                val x = size.width * i / config.cols
                                drawLine(lineColor, Offset(x, 0f), Offset(x, size.height), strokeWidth = stroke)
                            }
                            for (j in 1 until config.rows) {
                                val y = size.height * j / config.rows
                                drawLine(lineColor, Offset(0f, y), Offset(size.width, y), strokeWidth = stroke)
                            }
                        }
                    }
                }
            }
        }
    }
}

@Composable
private fun LoadingGrid(config: GridConfig) {
    val c = LocalQ.current
    val transition = rememberInfiniteTransition(label = "skeleton")
    val alpha by transition.animateFloat(
        initialValue = 0.45f,
        targetValue = 1f,
        animationSpec = infiniteRepeatable(tween(900, easing = QEase.standard), RepeatMode.Reverse),
        label = "skeletonAlpha",
    )
    BoxWithConstraints(Modifier.fillMaxSize()) {
        val cell = minOf(maxWidth / config.cols, maxHeight / config.rows)
        Column(
            modifier = Modifier
                .align(Alignment.Center)
                .width(cell * config.cols)
                .height(cell * config.rows),
        ) {
            for (r in 0 until config.rows) {
                Row(Modifier.fillMaxWidth().height(cell)) {
                    for (col in 0 until config.cols) {
                        Box(
                            Modifier
                                .weight(1f)
                                .fillMaxHeight()
                                .graphicsLayer { this.alpha = alpha }
                                .background(c.surfaceHigh),
                        )
                    }
                }
            }
        }
        Row(
            modifier = Modifier
                .align(Alignment.Center)
                .clip(CircleShape)
                .background(c.surface)
                .border(1.dp, c.lineSoft, CircleShape)
                .padding(horizontal = 16.dp, vertical = 10.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            Box(Modifier.size(8.dp).clip(CircleShape).background(c.primary))
            Spacer(Modifier.width(8.dp))
            Text("正在整理图库…", style = QType.label, color = c.ink)
        }
    }
}

@Composable
private fun EmptyLibrary(onReindex: () -> Unit, modifier: Modifier = Modifier) {
    val c = LocalQ.current
    Column(modifier.padding(horizontal = 12.dp), horizontalAlignment = Alignment.CenterHorizontally) {
        Box(Modifier.size(56.dp).clip(CircleShape).background(c.soft), contentAlignment = Alignment.Center) {
            Icon(QIcons.grid, contentDescription = null, tint = c.primary, modifier = Modifier.size(24.dp))
        }
        Spacer(Modifier.height(16.dp))
        Text("图库里还没有表情包", style = QType.h3, color = c.ink)
        Spacer(Modifier.height(6.dp))
        Text(
            "在设置里导入一个 ZIP，或者从相册把图片分享到本应用，就能开始抽了。",
            style = QType.small,
            color = c.inkSoft,
            textAlign = TextAlign.Center,
        )
        Spacer(Modifier.height(16.dp))
        QButton(
            text = "重新生成索引",
            onClick = onReindex,
            variant = BtnVariant.Tonal,
            size = BtnSize.Sm,
            icon = QIcons.refresh,
        )
    }
}

@Composable
private fun GridCell(
    cell: CellInfo,
    showInfo: Boolean,
    file: File?,
    cellPx: Int,
    imageLoader: ImageLoader,
    index: Int,
    onTap: () -> Unit,
    onLongPress: () -> Unit,
    modifier: Modifier = Modifier,
) {
    val c = LocalQ.current
    val context = LocalContext.current
    val haptics = LocalHapticFeedback.current
    var pressed by remember { mutableStateOf(false) }
    val imageRequest = remember(file, cellPx) {
        file?.let {
            ImageRequest.Builder(context)
                .data(it)
                .size(cellPx, cellPx)
                .crossfade(false)
                .build()
        }
    }
    val scale by animateFloatAsState(
        targetValue = if (pressed) 0.965f else 1f,
        animationSpec = spring(dampingRatio = 0.55f, stiffness = 1200f),
        label = "cellScale",
    )
    val overlayAlpha by animateFloatAsState(
        targetValue = if (showInfo || pressed) 1f else 0f,
        animationSpec = tween(160, easing = QEase.standard),
        label = "cellInfoAlpha",
    )
    Box(
        modifier = modifier
            .graphicsLayer { scaleX = scale; scaleY = scale }
            .pointerInput(cell.name, index) {
                awaitEachGesture {
                    val down = awaitFirstDown(requireUnconsumed = false)
                    pressed = true
                    var released = false
                    try {
                        val finishedInTime = withTimeoutOrNull(MemeFlowController.LONG_PRESS_MS) {
                            while (true) {
                                val event = awaitPointerEvent()
                                val change = event.changes.firstOrNull { it.id == down.id }
                                if (change == null) {
                                    released = true
                                    break
                                }
                                if (!change.pressed) {
                                    released = true
                                    change.consume()
                                    break
                                }
                            }
                            true
                        }
                        if (finishedInTime == null) {
                            // 长按 500ms：编辑标签；抬手不再触发分享
                            haptics.performHapticFeedback(HapticFeedbackType.LongPress)
                            onLongPress()
                            while (true) {
                                val event = awaitPointerEvent()
                                val change = event.changes.firstOrNull { it.id == down.id } ?: break
                                change.consume()
                                if (!change.pressed) break
                            }
                        } else if (released) {
                            onTap()
                        }
                    } finally {
                        pressed = false
                    }
                }
            },
        contentAlignment = Alignment.Center,
    ) {
        if (cell.name != null && file != null && imageRequest != null) {
            AsyncImage(
                model = imageRequest,
                imageLoader = imageLoader,
                contentDescription = "表情包 ${cell.name}",
                contentScale = ContentScale.Fit,
                modifier = Modifier.fillMaxSize(),
            )
            // 权重角标
            Box(
                modifier = Modifier
                    .align(Alignment.TopEnd)
                    .padding(6.dp)
                    .graphicsLayer { alpha = overlayAlpha }
                    .clip(CircleShape)
                    .background(c.ink.copy(alpha = 0.72f))
                    .padding(horizontal = 7.dp, vertical = 3.dp),
            ) {
                Text(
                    "×${cell.weight}",
                    style = QType.label.copy(fontFeatureSettings = "tnum"),
                    color = c.bg,
                    maxLines = 1,
                )
            }
            // 描述
            if (cell.desc.isNotEmpty()) {
                Box(
                    modifier = Modifier
                        .align(Alignment.BottomCenter)
                        .padding(6.dp)
                        .graphicsLayer { alpha = overlayAlpha }
                        .clip(RoundedCornerShape(QRadius.sm))
                        .background(c.ink.copy(alpha = 0.72f))
                        .padding(horizontal = 8.dp, vertical = 4.dp),
                ) {
                    Text(
                        cell.desc,
                        style = QType.label,
                        color = c.bg,
                        maxLines = if (showInfo) 3 else 2,
                        overflow = TextOverflow.Ellipsis,
                        textAlign = TextAlign.Center,
                    )
                }
            }
        } else {
            Icon(
                QIcons.grid,
                contentDescription = "空位",
                tint = c.inkFaint.copy(alpha = 0.45f),
                modifier = Modifier.size(20.dp),
            )
        }
    }
}

/* ------------------------------------------------------------------ 底部操作栏 */

@Composable
private fun BottomBar(controller: MemeFlowController) {
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .navigationBarsPadding()
            .padding(horizontal = 20.dp)
            .padding(top = 4.dp, bottom = 12.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(Modifier.weight(1f), contentAlignment = Alignment.CenterStart) {
            QIconButton(
                icon = QIcons.arrowLeft,
                onClick = { controller.goBackPage() },
                filled = true,
                enabled = controller.historyIndex > 0,
                contentDescription = "上一页",
            )
        }
        RefreshButton(
            onClick = { controller.onRefreshTap() },
            onLongPress = { controller.onRefreshLongPress() },
        )
        Box(Modifier.weight(1f), contentAlignment = Alignment.CenterEnd) {
            QIconButton(
                icon = QIcons.arrowRight,
                onClick = { controller.goForwardPage() },
                filled = true,
                enabled = controller.historyBrowsing,
                contentDescription = "下一页",
            )
        }
    }
}

/** 主行动：单击换一批，长按 500ms 回上一页（抬手不触发刷新）。 */
@Composable
private fun RefreshButton(onClick: () -> Unit, onLongPress: () -> Unit) {
    val c = LocalQ.current
    val haptics = LocalHapticFeedback.current
    var pressed by remember { mutableStateOf(false) }
    val scale by animateFloatAsState(
        targetValue = if (pressed) 0.955f else 1f,
        animationSpec = spring(dampingRatio = 0.5f, stiffness = 1400f),
        label = "refreshScale",
    )
    Row(
        modifier = Modifier
            .graphicsLayer { scaleX = scale; scaleY = scale }
            .height(52.dp)
            .clip(CircleShape)
            .background(c.primary)
            .pointerInput(Unit) {
                awaitEachGesture {
                    val down = awaitFirstDown(requireUnconsumed = false)
                    pressed = true
                    try {
                        val finishedInTime = withTimeoutOrNull(MemeFlowController.LONG_PRESS_MS) {
                            while (true) {
                                val event = awaitPointerEvent()
                                val change = event.changes.firstOrNull { it.id == down.id }
                                if (change == null) break
                                if (!change.pressed) {
                                    change.consume()
                                    break
                                }
                            }
                            true
                        }
                        if (finishedInTime == null) {
                            haptics.performHapticFeedback(HapticFeedbackType.LongPress)
                            onLongPress()
                            while (true) {
                                val event = awaitPointerEvent()
                                val change = event.changes.firstOrNull { it.id == down.id } ?: break
                                change.consume()
                                if (!change.pressed) break
                            }
                        } else {
                            haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                            onClick()
                        }
                    } finally {
                        pressed = false
                    }
                }
            }
            .padding(horizontal = 26.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(8.dp, Alignment.CenterHorizontally),
    ) {
        Icon(QIcons.refresh, contentDescription = null, tint = c.onPrimary, modifier = Modifier.size(18.dp))
        Text("换一批", color = c.onPrimary, fontSize = 15.sp, fontWeight = FontWeight.SemiBold, letterSpacing = 0.2.sp, maxLines = 1)
    }
}
