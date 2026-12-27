package com.meme.random.ui

import androidx.activity.compose.rememberLauncherForActivityResult
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.animateColorAsState
import androidx.compose.animation.core.tween
import androidx.compose.foundation.background
import androidx.compose.foundation.border
import androidx.compose.foundation.clickable
import androidx.compose.foundation.interaction.MutableInteractionSource
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.ColumnScope
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxHeight
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.height
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.foundation.rememberScrollState
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.foundation.verticalScroll
import androidx.compose.material3.ExperimentalMaterial3Api
import androidx.compose.material3.Icon
import androidx.compose.material3.ModalBottomSheet
import androidx.compose.material3.Text
import androidx.compose.material3.rememberModalBottomSheetState
import androidx.compose.material3.ripple
import androidx.compose.runtime.Composable
import androidx.compose.runtime.getValue
import androidx.compose.runtime.remember
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.hapticfeedback.HapticFeedbackType
import androidx.compose.ui.layout.ContentScale
import androidx.compose.ui.platform.LocalHapticFeedback
import androidx.compose.ui.text.style.TextAlign
import androidx.compose.ui.text.style.TextOverflow
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import coil.compose.AsyncImage
import com.meme.random.data.MemeFilter
import com.meme.random.data.Personas
import com.meme.random.data.SortLabels
import com.meme.random.theme.ACCENTS
import com.meme.random.theme.LocalQ
import com.meme.random.theme.ModeSetting
import com.meme.random.theme.QEase
import com.meme.random.theme.QIcons
import com.meme.random.theme.QRadius
import com.meme.random.theme.QType
import com.meme.random.theme.buildPalette

/* ------------------------------------------------------------------ 通用弹层外壳 */

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun QSheet(onDismiss: () -> Unit, content: @Composable ColumnScope.() -> Unit) {
    val c = LocalQ.current
    ModalBottomSheet(
        onDismissRequest = onDismiss,
        sheetState = rememberModalBottomSheetState(skipPartiallyExpanded = true),
        containerColor = c.surface,
        contentColor = c.ink,
        shape = RoundedCornerShape(topStart = QRadius.xl, topEnd = QRadius.xl),
        scrimColor = Color.Black.copy(alpha = if (c.dark) 0.5f else 0.28f),
        dragHandle = {
            Box(Modifier.padding(top = 10.dp, bottom = 4.dp)) {
                Box(Modifier.width(36.dp).height(4.dp).clip(CircleShape).background(c.line))
            }
        },
    ) {
        content()
    }
}

/* ------------------------------------------------------------------ 搜索弹层 */

@Composable
fun SearchSheet(controller: MemeFlowController) {
    val c = LocalQ.current
    QSheet(onDismiss = { controller.closeSheet() }) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .fillMaxHeight(0.92f)
                .navigationBarsPadding()
                .padding(horizontal = 20.dp)
                .padding(bottom = 12.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("搜索", style = QType.h2, color = c.ink)
                    Text("按标签关键词找图，或按人格分类筛一池图", style = QType.small, color = c.inkFaint)
                }
                QIconButton(
                    icon = QIcons.close,
                    onClick = { controller.closeSheet() },
                    filled = true,
                    contentDescription = "关闭搜索",
                )
            }
            Spacer(Modifier.height(14.dp))
            Segmented(
                options = listOf("标签搜索", "分类与排序"),
                selected = controller.searchMode,
                onSelect = { controller.switchSearchMode(it) },
                modifier = Modifier.fillMaxWidth(),
            )
            Spacer(Modifier.height(14.dp))

            if (controller.searchMode == 0) {
                QTextField(
                    value = controller.searchQuery,
                    onValueChange = { controller.updateSearchQuery(it) },
                    placeholder = "输入标签关键词",
                    leading = QIcons.search,
                )
                Spacer(Modifier.height(10.dp))
                StarFilterChip(active = controller.starFilterActive, onClick = { controller.toggleStarFilter() })
                Spacer(Modifier.height(6.dp))
                val queryEmpty = controller.searchQuery.trim().isEmpty()
                when {
                    !controller.starFilterActive && queryEmpty -> SearchEmptyState(
                        icon = QIcons.search,
                        title = "输入关键词搜索",
                        desc = "可以搜描述里的字，也可以搜 AI 打的标签，比如「晚安」「吃瓜」。",
                    )
                    controller.searchResults.isEmpty() -> SearchEmptyState(
                        icon = QIcons.search,
                        title = "没有找到匹配的表情包",
                        desc = if (controller.starFilterActive) "还没有星标任何表情，长按格子点星标试试。" else "换个关键词试试，或者去「分类与排序」里按人格翻。",
                    )
                    else -> {
                        Text(
                            "找到 ${controller.searchResults.size} 张",
                            style = QType.monoSmall,
                            color = c.inkFaint,
                            modifier = Modifier.padding(top = 6.dp, bottom = 4.dp),
                        )
                        LazyColumn(
                            modifier = Modifier.fillMaxWidth().weight(1f),
                            verticalArrangement = Arrangement.spacedBy(2.dp),
                        ) {
                            items(controller.searchResults, key = { it.name }) { result ->
                                SearchResultRow(result = result, controller = controller)
                            }
                        }
                    }
                }
            } else {
                CategoryAndSort(controller, Modifier.fillMaxWidth().weight(1f))
            }
        }
    }
}

@Composable
private fun StarFilterChip(active: Boolean, onClick: () -> Unit) {
    val c = LocalQ.current
    val haptics = LocalHapticFeedback.current
    val bg by animateColorAsState(
        targetValue = if (active) c.primary else c.surface,
        animationSpec = tween(180, easing = QEase.standard),
        label = "starChipBg",
    )
    val fg by animateColorAsState(
        targetValue = if (active) c.onPrimary else c.inkSoft,
        animationSpec = tween(180, easing = QEase.standard),
        label = "starChipFg",
    )
    Row(
        modifier = Modifier
            .clip(CircleShape)
            .background(bg)
            .border(1.dp, if (active) Color.Transparent else c.line, CircleShape)
            .clickable(
                interactionSource = remember { MutableInteractionSource() },
                indication = ripple(color = c.primary),
            ) {
                haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                onClick()
            }
            .padding(horizontal = 14.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
        horizontalArrangement = Arrangement.spacedBy(6.dp),
    ) {
        Icon(
            if (active) QIcons.starFill else QIcons.star,
            contentDescription = null,
            tint = fg,
            modifier = Modifier.size(14.dp),
        )
        Text(if (active) "星标 · 已启用" else "只看星标", style = QType.label, color = fg, maxLines = 1)
    }
}

@Composable
private fun SearchResultRow(result: SearchResult, controller: MemeFlowController) {
    val c = LocalQ.current
    val haptics = LocalHapticFeedback.current
    Row(
        modifier = Modifier
            .fillMaxWidth()
            .clip(RoundedCornerShape(QRadius.md))
            .clickable(
                interactionSource = remember { MutableInteractionSource() },
                indication = ripple(color = c.primary),
            ) {
                haptics.performHapticFeedback(HapticFeedbackType.TextHandleMove)
                controller.pickSearchResult(result.name)
            }
            .padding(horizontal = 8.dp, vertical = 8.dp),
        verticalAlignment = Alignment.CenterVertically,
    ) {
        Box(
            modifier = Modifier
                .size(52.dp)
                .clip(RoundedCornerShape(QRadius.sm))
                .background(c.surfaceLow)
                .border(1.dp, c.lineSoft, RoundedCornerShape(QRadius.sm)),
            contentAlignment = Alignment.Center,
        ) {
            AsyncImage(
                model = controller.fileFor(result.name),
                imageLoader = controller.imageLoader,
                contentDescription = null,
                contentScale = ContentScale.Fit,
                modifier = Modifier.fillMaxSize().padding(3.dp),
            )
        }
        Spacer(Modifier.width(12.dp))
        Column(Modifier.weight(1f)) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                if (result.starred) {
                    Icon(QIcons.starFill, contentDescription = "已星标", tint = c.warning, modifier = Modifier.size(13.dp))
                    Spacer(Modifier.width(5.dp))
                }
                Text(
                    result.name,
                    style = QType.sub,
                    color = c.ink,
                    maxLines = 1,
                    overflow = TextOverflow.Ellipsis,
                )
            }
            Spacer(Modifier.height(2.dp))
            Text(
                result.tag?.text?.takeIf { it.isNotEmpty() } ?: "无标签",
                style = QType.small,
                color = c.inkSoft,
                maxLines = 1,
                overflow = TextOverflow.Ellipsis,
            )
            if (result.tag?.category != null) {
                Spacer(Modifier.height(3.dp))
                Text(
                    Personas.displayName(result.tag.category),
                    style = QType.monoSmall,
                    color = c.primary,
                    maxLines = 1,
                )
            }
        }
        Spacer(Modifier.width(8.dp))
        Icon(QIcons.chevronRight, contentDescription = null, tint = c.inkFaint, modifier = Modifier.size(16.dp))
    }
}

@Composable
private fun SearchEmptyState(icon: ImageVector, title: String, desc: String) {
    val c = LocalQ.current
    Column(
        modifier = Modifier.fillMaxWidth().padding(top = 40.dp, bottom = 20.dp),
        horizontalAlignment = Alignment.CenterHorizontally,
    ) {
        Box(Modifier.size(56.dp).clip(CircleShape).background(c.soft), contentAlignment = Alignment.Center) {
            Icon(icon, contentDescription = null, tint = c.primary, modifier = Modifier.size(24.dp))
        }
        Spacer(Modifier.height(14.dp))
        Text(title, style = QType.h3, color = c.ink)
        Spacer(Modifier.height(4.dp))
        Text(
            desc,
            style = QType.small,
            color = c.inkSoft,
            textAlign = TextAlign.Center,
            modifier = Modifier.padding(horizontal = 24.dp),
        )
    }
}

@Composable
private fun CategoryAndSort(controller: MemeFlowController, modifier: Modifier = Modifier) {
    val c = LocalQ.current
    val currentFilter = controller.filter
    Column(modifier.verticalScroll(rememberScrollState()).padding(bottom = 16.dp)) {
        Text("按人格分类筛选", style = QType.label, color = c.inkSoft)
        Spacer(Modifier.height(8.dp))
        Panel(padding = 4.dp) {
            Column {
                Personas.list.forEachIndexed { i, p ->
                    val count = controller.poolSize(p.id)
                    val selected = (currentFilter as? MemeFilter.Category)?.value == p.id
                    Row(
                        modifier = Modifier
                            .fillMaxWidth()
                            .clip(RoundedCornerShape(QRadius.md))
                            .background(if (selected) c.soft else Color.Transparent)
                            .clickable(
                                interactionSource = remember { MutableInteractionSource() },
                                indication = ripple(color = c.primary),
                            ) { controller.selectCategory(p.id) }
                            .padding(horizontal = 12.dp, vertical = 11.dp),
                        verticalAlignment = Alignment.CenterVertically,
                    ) {
                        QTag(p.id, solid = selected)
                        Spacer(Modifier.width(10.dp))
                        Column(Modifier.weight(1f)) {
                            Text(p.name, style = QType.sub, color = c.ink)
                            Text(p.self, style = QType.small, color = c.inkFaint)
                        }
                        Text("$count 张", style = QType.mono, color = if (selected) c.primary else c.inkSoft)
                        Spacer(Modifier.width(6.dp))
                        Icon(QIcons.chevronRight, contentDescription = null, tint = c.inkFaint, modifier = Modifier.size(16.dp))
                    }
                    if (i != Personas.list.lastIndex) DividerLine(Modifier.padding(horizontal = 12.dp))
                }
            }
        }
        Spacer(Modifier.height(20.dp))
        Text("按使用情况排序", style = QType.label, color = c.inkSoft)
        Spacer(Modifier.height(8.dp))
        WrapRow(h = 8.dp, v = 8.dp) {
            val sortValue = (currentFilter as? MemeFilter.Sort)?.value
            listOf(SortLabels.ORDER, SortLabels.MOST, SortLabels.RECENT).forEach { s ->
                QChip(
                    text = SortLabels.label(s),
                    selected = sortValue == s,
                    onClick = { controller.selectSort(s) },
                )
            }
        }
        Spacer(Modifier.height(12.dp))
        Text(
            "选分类或排序后搜索会关闭，网格立刻换成对应的图。顶部胶囊显示当前模式，点一下就能回到「全部」。",
            style = QType.small,
            color = c.inkFaint,
        )
    }
}

/* ------------------------------------------------------------------ 标签编辑弹层 */

@Composable
fun TagEditSheet(controller: MemeFlowController) {
    val c = LocalQ.current
    val state = controller.tagEdit ?: return
    QSheet(onDismiss = { controller.closeSheet() }) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .navigationBarsPadding()
                .verticalScroll(rememberScrollState())
                .padding(horizontal = 20.dp)
                .padding(bottom = 20.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("编辑标签", style = QType.h2, color = c.ink)
                    Text(state.name, style = QType.monoSmall, color = c.inkFaint, maxLines = 1, overflow = TextOverflow.Ellipsis)
                }
                QIconButton(
                    icon = QIcons.close,
                    onClick = { controller.closeSheet() },
                    filled = true,
                    contentDescription = "关闭标签编辑",
                )
            }
            Spacer(Modifier.height(14.dp))
            Box(
                modifier = Modifier
                    .fillMaxWidth()
                    .height(180.dp)
                    .clip(RoundedCornerShape(QRadius.lg))
                    .background(c.surfaceLow)
                    .border(1.dp, c.lineSoft, RoundedCornerShape(QRadius.lg)),
                contentAlignment = Alignment.Center,
            ) {
                AsyncImage(
                    model = controller.fileFor(state.name),
                    imageLoader = controller.imageLoader,
                    contentDescription = "表情预览",
                    contentScale = ContentScale.Fit,
                    modifier = Modifier.fillMaxSize().padding(10.dp),
                )
            }
            Spacer(Modifier.height(18.dp))
            Text("标签描述", style = QType.label, color = c.inkSoft)
            Spacer(Modifier.height(6.dp))
            QTextField(
                value = state.text,
                onValueChange = { controller.onTagTextChange(it) },
                placeholder = "输入标签文字，比如：晚安、吃瓜",
            )
            Spacer(Modifier.height(18.dp))
            Text("人格分类", style = QType.label, color = c.inkSoft)
            Spacer(Modifier.height(8.dp))
            WrapRow(h = 8.dp, v = 8.dp) {
                Personas.list.forEach { p ->
                    QChip(
                        text = "${p.id} ${p.name}",
                        selected = state.category == p.id,
                        onClick = { controller.onTagCategorySelect(p.id) },
                    )
                }
            }
            Spacer(Modifier.height(8.dp))
            Text(
                if (state.category != null) {
                    "${Personas.displayName(state.category)} · ${Personas.selfOf(state.category)}"
                } else {
                    "不选也可以，只写描述或者只打星标都行。"
                },
                style = QType.small,
                color = c.inkFaint,
            )
            Spacer(Modifier.height(18.dp))
            Panel(padding = 12.dp) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Box(
                        modifier = Modifier
                            .size(40.dp)
                            .clip(RoundedCornerShape(12.dp))
                            .background(if (state.starred) c.warningContainer else c.surfaceLow),
                        contentAlignment = Alignment.Center,
                    ) {
                        Icon(
                            if (state.starred) QIcons.starFill else QIcons.star,
                            contentDescription = null,
                            tint = if (state.starred) c.warning else c.inkFaint,
                            modifier = Modifier.size(20.dp),
                        )
                    }
                    Spacer(Modifier.width(12.dp))
                    Column(Modifier.weight(1f)) {
                        Text("星标", style = QType.sub, color = c.ink)
                        Text(
                            if (state.starred) "已星标 · 切换即时保存" else "点亮后可在搜索里只看星标",
                            style = QType.small,
                            color = c.inkFaint,
                        )
                    }
                    QSwitch(checked = state.starred, onCheckedChange = { controller.toggleTagStar() })
                }
            }
            Spacer(Modifier.height(20.dp))
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                QButton(
                    text = "取消",
                    onClick = { controller.closeSheet() },
                    modifier = Modifier.weight(1f),
                    variant = BtnVariant.Outlined,
                    size = BtnSize.Lg,
                )
                QButton(
                    text = "保存",
                    onClick = { controller.saveTag() },
                    modifier = Modifier.weight(1f),
                    variant = BtnVariant.Filled,
                    size = BtnSize.Lg,
                )
            }
        }
    }
}

/* ------------------------------------------------------------------ 设置弹层 */

@Composable
fun SettingsSheet(controller: MemeFlowController) {
    val c = LocalQ.current
    val zipPicker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) controller.importZip(uri) else controller.toast("未选择文件")
    }
    val configPicker = rememberLauncherForActivityResult(ActivityResultContracts.OpenDocument()) { uri ->
        if (uri != null) controller.importConfig(uri) else controller.toast("未选择文件")
    }
    QSheet(onDismiss = { controller.cancelSettings() }) {
        Column(
            modifier = Modifier
                .fillMaxWidth()
                .navigationBarsPadding()
                .verticalScroll(rememberScrollState())
                .padding(horizontal = 20.dp)
                .padding(bottom = 20.dp),
        ) {
            Row(verticalAlignment = Alignment.CenterVertically) {
                Column(Modifier.weight(1f)) {
                    Text("设置", style = QType.h2, color = c.ink)
                    Text("排列点保存后生效，其余操作立即生效", style = QType.small, color = c.inkFaint)
                }
                QIconButton(
                    icon = QIcons.close,
                    onClick = { controller.cancelSettings() },
                    filled = true,
                    contentDescription = "关闭设置",
                )
            }
            Spacer(Modifier.height(14.dp))

            // 排列方式
            Panel(padding = 16.dp) {
                Column(Modifier.fillMaxWidth()) {
                    Row(verticalAlignment = Alignment.CenterVertically) {
                        Column(Modifier.weight(1f)) {
                            Text("排列方式", style = QType.sub, color = c.ink)
                            Text(
                                "行 1–6 · 列 1–4 · 当前 ${controller.settingsDraft.rows} × ${controller.settingsDraft.cols}",
                                style = QType.small,
                                color = c.inkFaint,
                            )
                        }
                        QButton(
                            text = if (controller.gridExpanded) "收起" else "自定义",
                            onClick = { controller.toggleGridExpanded() },
                            variant = BtnVariant.Tonal,
                            size = BtnSize.Sm,
                            icon = if (controller.gridExpanded) QIcons.chevronDown else QIcons.sliders,
                        )
                    }
                    Spacer(Modifier.height(12.dp))
                    GridPreview(rows = controller.settingsDraft.rows, cols = controller.settingsDraft.cols)
                    AnimatedVisibility(visible = controller.gridExpanded) {
                        Column {
                            Spacer(Modifier.height(12.dp))
                            Row(horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                                Stepper(
                                    label = "行数",
                                    value = controller.settingsDraft.rows,
                                    range = 1..6,
                                    onChange = { controller.setDraftRows(it) },
                                    modifier = Modifier.weight(1f),
                                )
                                Stepper(
                                    label = "列数",
                                    value = controller.settingsDraft.cols,
                                    range = 1..4,
                                    onChange = { controller.setDraftCols(it) },
                                    modifier = Modifier.weight(1f),
                                )
                            }
                        }
                    }
                }
            }
            Spacer(Modifier.height(12.dp))

            // 常显描述
            Panel(padding = 14.dp) {
                Row(verticalAlignment = Alignment.CenterVertically) {
                    Column(Modifier.weight(1f)) {
                        Text("格子常显描述", style = QType.sub, color = c.ink)
                        Text(
                            "开启后每格的描述和权重一直显示；关闭则按住格子才出现",
                            style = QType.small,
                            color = c.inkFaint,
                        )
                    }
                    Spacer(Modifier.width(12.dp))
                    QSwitch(
                        checked = controller.showCellInfo,
                        onCheckedChange = { controller.toggleShowCellInfo() },
                    )
                }
            }
            Spacer(Modifier.height(12.dp))

            // 图库管理
            Panel(padding = 4.dp) {
                Column {
                    QActionRow(
                        icon = QIcons.download,
                        title = "导入表情包 (ZIP)",
                        subtitle = "批量导入图片，存到 import-日期-时间 文件夹",
                        onClick = { zipPicker.launch(arrayOf("*/*")) },
                    )
                    DividerLine(Modifier.padding(horizontal = 12.dp))
                    QActionRow(
                        icon = QIcons.layers,
                        title = "重新生成索引",
                        subtitle = "扫描全部图片并去掉重复副本，不影响权重/标签/使用记录",
                        onClick = { controller.reindex() },
                    )
                    DividerLine(Modifier.padding(horizontal = 12.dp))
                    QActionRow(
                        icon = QIcons.share,
                        title = "导出配置",
                        subtitle = "把权重、标签、星标打包成 JSON 并分享出去",
                        onClick = { controller.exportConfig() },
                    )
                    DividerLine(Modifier.padding(horizontal = 12.dp))
                    QActionRow(
                        icon = QIcons.copy,
                        title = "导入配置",
                        subtitle = "从 JSON 覆盖网格，合并权重、标签、星标",
                        onClick = { configPicker.launch(arrayOf("*/*")) },
                    )
                }
            }
            Spacer(Modifier.height(12.dp))

            // 外观
            Panel(padding = 16.dp) {
                Column(Modifier.fillMaxWidth()) {
                    Text("外观", style = QType.sub, color = c.ink)
                    Spacer(Modifier.height(10.dp))
                    Segmented(
                        options = listOf("浅色", "深色", "跟随系统"),
                        selected = when (controller.modeSetting) {
                            ModeSetting.Light -> 0
                            ModeSetting.Dark -> 1
                            ModeSetting.System -> 2
                        },
                        onSelect = {
                            controller.setMode(
                                when (it) {
                                    0 -> ModeSetting.Light
                                    1 -> ModeSetting.Dark
                                    else -> ModeSetting.System
                                }
                            )
                        },
                        modifier = Modifier.fillMaxWidth(),
                    )
                    Spacer(Modifier.height(14.dp))
                    Text("强调色", style = QType.label, color = c.inkSoft)
                    Spacer(Modifier.height(8.dp))
                    WrapRow(h = 8.dp, v = 8.dp) {
                        ACCENTS.forEach { a ->
                            val pal = remember(a, c.dark) { buildPalette(a, c.dark) }
                            val selected = a.id == controller.accentId
                            Row(
                                modifier = Modifier
                                    .clip(CircleShape)
                                    .background(if (selected) pal.container else c.surfaceLow)
                                    .border(
                                        if (selected) 1.5.dp else 1.dp,
                                        if (selected) pal.primary else c.line,
                                        CircleShape,
                                    )
                                    .clickable(
                                        interactionSource = remember { MutableInteractionSource() },
                                        indication = ripple(color = pal.primary),
                                    ) { controller.setAccent(a.id) }
                                    .padding(horizontal = 12.dp, vertical = 9.dp),
                                verticalAlignment = Alignment.CenterVertically,
                            ) {
                                Box(Modifier.size(14.dp).clip(CircleShape).background(pal.primary))
                                Spacer(Modifier.width(7.dp))
                                Text(a.name, style = QType.label, color = if (selected) pal.onContainer else c.ink)
                                if (selected) {
                                    Spacer(Modifier.width(5.dp))
                                    Icon(QIcons.check, contentDescription = null, tint = pal.primary, modifier = Modifier.size(13.dp))
                                }
                            }
                        }
                    }
                }
            }
            Spacer(Modifier.height(20.dp))
            Row(Modifier.fillMaxWidth(), horizontalArrangement = Arrangement.spacedBy(12.dp)) {
                QButton(
                    text = "取消",
                    onClick = { controller.cancelSettings() },
                    modifier = Modifier.weight(1f),
                    variant = BtnVariant.Outlined,
                    size = BtnSize.Lg,
                )
                QButton(
                    text = "保存",
                    onClick = { controller.saveSettings() },
                    modifier = Modifier.weight(1f),
                    variant = BtnVariant.Filled,
                    size = BtnSize.Lg,
                )
            }
        }
    }
}

@Composable
private fun GridPreview(rows: Int, cols: Int) {
    val c = LocalQ.current
    Box(
        modifier = Modifier
            .fillMaxWidth()
            .height(76.dp)
            .clip(RoundedCornerShape(QRadius.md))
            .background(c.surfaceLow),
        contentAlignment = Alignment.Center,
    ) {
        Column(
            modifier = Modifier.fillMaxSize().padding(10.dp),
            verticalArrangement = Arrangement.spacedBy(4.dp),
        ) {
            repeat(rows) {
                Row(
                    modifier = Modifier.fillMaxWidth().weight(1f),
                    horizontalArrangement = Arrangement.spacedBy(4.dp),
                ) {
                    repeat(cols) {
                        Box(
                            modifier = Modifier
                                .weight(1f)
                                .fillMaxHeight()
                                .clip(RoundedCornerShape(QRadius.xs))
                                .background(c.primary.copy(alpha = 0.28f)),
                        )
                    }
                }
            }
        }
    }
}

@Composable
private fun Stepper(
    label: String,
    value: Int,
    range: IntRange,
    onChange: (Int) -> Unit,
    modifier: Modifier = Modifier,
) {
    val c = LocalQ.current
    Column(modifier) {
        Text(label, style = QType.label, color = c.inkSoft)
        Spacer(Modifier.height(6.dp))
        Row(
            modifier = Modifier.fillMaxWidth().clip(CircleShape).background(c.surfaceLow).padding(4.dp),
            verticalAlignment = Alignment.CenterVertically,
        ) {
            QIconButton(
                icon = QIcons.minus,
                onClick = { onChange((value - 1).coerceIn(range)) },
                enabled = value > range.first,
                size = 40.dp,
                iconSize = 18.dp,
                contentDescription = "减少$label",
            )
            Text(
                "$value",
                style = QType.num.copy(fontSize = 20.sp, lineHeight = 24.sp),
                color = c.ink,
                textAlign = TextAlign.Center,
                modifier = Modifier.weight(1f),
            )
            QIconButton(
                icon = QIcons.plus,
                onClick = { onChange((value + 1).coerceIn(range)) },
                enabled = value < range.last,
                size = 40.dp,
                iconSize = 18.dp,
                contentDescription = "增加$label",
            )
        }
    }
}
