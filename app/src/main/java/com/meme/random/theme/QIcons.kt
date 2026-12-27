package com.meme.random.theme

import androidx.compose.ui.graphics.Color
import androidx.compose.ui.graphics.SolidColor
import androidx.compose.ui.graphics.StrokeCap
import androidx.compose.ui.graphics.StrokeJoin
import androidx.compose.ui.graphics.vector.ImageVector
import androidx.compose.ui.unit.dp
import androidx.compose.ui.graphics.vector.addPathNodes

/**
 * 青岚图标集：24×24 网格、1.7 单线描边、圆头圆角，全部在本文件里以路径手绘。
 * 图鉴第 06 章展示的正是这一套。
 */
private fun qIcon(name: String, vararg strokes: String, fills: List<String> = emptyList()): ImageVector {
    val builder = ImageVector.Builder(
        name = name,
        defaultWidth = 24.dp,
        defaultHeight = 24.dp,
        viewportWidth = 24f,
        viewportHeight = 24f,
    )
    strokes.forEach { d ->
        builder.addPath(
            pathData = addPathNodes(d),
            fill = null,
            stroke = SolidColor(Color.Black),
            strokeLineWidth = 1.7f,
            strokeLineCap = StrokeCap.Round,
            strokeLineJoin = StrokeJoin.Round,
        )
    }
    fills.forEach { d ->
        builder.addPath(
            pathData = addPathNodes(d),
            fill = SolidColor(Color.Black),
            stroke = null,
        )
    }
    return builder.build()
}

object QIcons {
    val search: ImageVector by lazy { qIcon("search", "M11,4.5 A6.5,6.5 0 1,0 11,17.5 A6.5,6.5 0 1,0 11,4.5", "M15.8,15.8 L20.5,20.5") }
    val menu: ImageVector by lazy { qIcon("menu", "M4,7 H20", "M4,12 H15", "M4,17 H20") }
    val close: ImageVector by lazy { qIcon("close", "M6,6 L18,18", "M18,6 L6,18") }
    val check: ImageVector by lazy { qIcon("check", "M5,12.5 L10,17.5 L19,7") }
    val plus: ImageVector by lazy { qIcon("plus", "M12,5 V19", "M5,12 H19") }
    val minus: ImageVector by lazy { qIcon("minus", "M5,12 H19") }
    val arrowRight: ImageVector by lazy { qIcon("arrowRight", "M4,12 H20", "M14,6 L20,12 L14,18") }
    val arrowLeft: ImageVector by lazy { qIcon("arrowLeft", "M20,12 H4", "M10,6 L4,12 L10,18") }
    val arrowUp: ImageVector by lazy { qIcon("arrowUp", "M12,20 V4", "M6,10 L12,4 L18,10") }
    val chevronDown: ImageVector by lazy { qIcon("chevronDown", "M5,9 L12,16 L19,9") }
    val chevronRight: ImageVector by lazy { qIcon("chevronRight", "M9,5 L16,12 L9,19") }
    val heart: ImageVector by lazy {
        qIcon(
            "heart",
            "M12,20 C12,20 3.5,14.5 3.5,8.8 C3.5,5.9 5.7,3.8 8.3,3.8 C10,3.8 11.4,4.8 12,6 C12.6,4.8 14,3.8 15.7,3.8 C18.3,3.8 20.5,5.9 20.5,8.8 C20.5,14.5 12,20 12,20 Z",
        )
    }
    val star: ImageVector by lazy {
        qIcon("star", "M12,3.5 L14.6,9 L20.5,9.8 L16.2,14 L17.2,20 L12,17.2 L6.8,20 L7.8,14 L3.5,9.8 L9.4,9 Z")
    }
    val starFill: ImageVector by lazy {
        qIcon("starFill", fills = listOf("M12,3.5 L14.6,9 L20.5,9.8 L16.2,14 L17.2,20 L12,17.2 L6.8,20 L7.8,14 L3.5,9.8 L9.4,9 Z"))
    }
    /** 换一批：双弧循环箭头，与青岚图标同规格（24 网格 / 1.7 描边 / 圆头） */
    val refresh: ImageVector by lazy {
        qIcon(
            "refresh",
            "M3.8,12 A8.2,8.2 0 0,1 12,3.8 A8.8,8.8 0 0,1 18.2,6.4 L20.4,8.4",
            "M20.4,3.8 V8.4 H15.8",
            "M20.2,12 A8.2,8.2 0 0,1 12,20.2 A8.8,8.8 0 0,1 5.8,17.6 L3.6,15.6",
            "M3.6,20.2 V15.6 H8.2",
        )
    }
    val bell: ImageVector by lazy {
        qIcon("bell", "M6,17 V11 C6,7.5 8.5,5 12,5 C15.5,5 18,7.5 18,11 V17", "M4,17 H20", "M10,20 C10.6,21 13.4,21 14,20")
    }
    val message: ImageVector by lazy {
        qIcon(
            "message",
            "M4,6.5 C4,5.1 5.1,4 6.5,4 H17.5 C18.9,4 20,5.1 20,6.5 V14.5 C20,15.9 18.9,17 17.5,17 H10 L5.5,20.5 V17 H6.5 C5.1,17 4,15.9 4,14.5 Z",
        )
    }
    val send: ImageVector by lazy { qIcon("send", "M20.5,3.5 L3.5,10.5 L10,13 L13.5,19.5 Z", "M10,13 L20.5,3.5") }
    val sliders: ImageVector by lazy {
        qIcon(
            "sliders",
            "M4,7 H11", "M17,7 H20", "M4,17 H7", "M13,17 H20",
            fills = listOf("M15.5,4.5 A3,3 0 1,0 15.5,10.5 A3,3 0 1,0 15.5,4.5 Z", "M10,14.5 A3,3 0 1,0 10,20.5 A3,3 0 1,0 10,14.5 Z"),
        )
    }
    val lock: ImageVector by lazy {
        qIcon(
            "lock",
            "M7,11 V8 C7,5.2 9.2,3 12,3 C14.8,3 17,5.2 17,8 V11",
            "M5.5,11 H18.5 C19.3,11 20,11.7 20,12.5 V19.5 C20,20.3 19.3,21 18.5,21 H5.5 C4.7,21 4,20.3 4,19.5 V12.5 C4,11.7 4.7,11 5.5,11 Z",
            "M12,15 V17.5",
        )
    }
    val person: ImageVector by lazy {
        qIcon("person", "M12,12 A4,4 0 1,0 12,4 A4,4 0 1,0 12,12 Z", "M4.5,20.5 C5.5,16.5 8.5,14.5 12,14.5 C15.5,14.5 18.5,16.5 19.5,20.5")
    }
    val moon: ImageVector by lazy { qIcon("moon", "M20,14.5 A8.5,8.5 0 1,1 9.5,4 A7,7 0 0,0 20,14.5 Z") }
    val sun: ImageVector by lazy {
        qIcon(
            "sun",
            "M12,7.5 A4.5,4.5 0 1,0 12,16.5 A4.5,4.5 0 1,0 12,7.5 Z",
            "M12,2.5 V4.5", "M12,19.5 V21.5", "M2.5,12 H4.5", "M19.5,12 H21.5",
            "M5.3,5.3 L6.7,6.7", "M17.3,17.3 L18.7,18.7", "M18.7,5.3 L17.3,6.7", "M6.7,17.3 L5.3,18.7",
        )
    }
    val droplet: ImageVector by lazy {
        qIcon(
            "droplet",
            "M12,3.5 C12,3.5 5.8,10.4 5.8,14.6 C5.8,18.1 8.6,20.8 12,20.8 C15.4,20.8 18.2,18.1 18.2,14.6 C18.2,10.4 12,3.5 12,3.5 Z",
            "M8.9,14.9 C8.9,16.8 10.2,18.3 12,18.5",
        )
    }
    val layers: ImageVector by lazy {
        qIcon("layers", "M12,3.5 L21,8.5 L12,13.5 L3,8.5 Z", "M4,12.5 L12,17 L20,12.5", "M4,16 L12,20.5 L20,16")
    }
    val clock: ImageVector by lazy { qIcon("clock", "M12,3.5 A8.5,8.5 0 1,0 12,20.5 A8.5,8.5 0 1,0 12,3.5 Z", "M12,7.5 V12 L15.5,14") }
    val camera: ImageVector by lazy {
        qIcon(
            "camera",
            "M4,8.5 C4,7.4 4.9,6.5 6,6.5 H8.5 L10,4.5 H14 L15.5,6.5 H18 C19.1,6.5 20,7.4 20,8.5 V18 C20,19.1 19.1,20 18,20 H6 C4.9,20 4,19.1 4,18 Z",
            "M12,10 A3.5,3.5 0 1,0 12,17 A3.5,3.5 0 1,0 12,10 Z",
        )
    }
    val download: ImageVector by lazy { qIcon("download", "M12,4 V15", "M7,10.5 L12,15.5 L17,10.5", "M4.5,19.5 H19.5") }
    val copy: ImageVector by lazy {
        qIcon(
            "copy",
            "M9,8.5 H18 C19.1,8.5 20,9.4 20,10.5 V19 C20,20.1 19.1,21 18,21 H9 C7.9,21 7,20.1 7,19 V10.5 C7,9.4 7.9,8.5 9,8.5 Z",
            "M4,16.5 V5 C4,3.9 4.9,3 6,3 H16",
        )
    }
    val sparkle: ImageVector by lazy {
        qIcon(
            "sparkle",
            "M11,4 L12.6,9.4 L18,11 L12.6,12.6 L11,18 L9.4,12.6 L4,11 L9.4,9.4 Z",
            "M18.5,15 L19.3,17.2 L21.5,18 L19.3,18.8 L18.5,21 L17.7,18.8 L15.5,18 L17.7,17.2 Z",
        )
    }
    val grid: ImageVector by lazy {
        qIcon("grid", "M4.5,4.5 H10 V10 H4.5 Z", "M14,4.5 H19.5 V10 H14 Z", "M4.5,14 H10 V19.5 H4.5 Z", "M14,14 H19.5 V19.5 H14 Z")
    }
    val code: ImageVector by lazy { qIcon("code", "M8,7 L3,12 L8,17", "M16,7 L21,12 L16,17", "M13.5,5 L10.5,19") }
    val book: ImageVector by lazy {
        qIcon(
            "book",
            "M4,5.5 C4,4.7 4.7,4 5.5,4 H10 C10.8,4 11.4,4.4 12,5 C12.6,4.4 13.2,4 14,4 H18.5 C19.3,4 20,4.7 20,5.5 V18 C20,18.8 19.3,19.5 18.5,19.5 H14 C13.2,19.5 12.6,19.9 12,20.5 C11.4,19.9 10.8,19.5 10,19.5 H5.5 C4.7,19.5 4,18.8 4,18 Z",
            "M12,5 V20.5",
        )
    }
    val play: ImageVector by lazy { qIcon("play", "M8,5.2 L19,12 L8,18.8 Z") }
    val eye: ImageVector by lazy {
        qIcon(
            "eye",
            "M3,12 C5.5,7 8.7,5 12,5 C15.3,5 18.5,7 21,12 C18.5,17 15.3,19 12,19 C8.7,19 5.5,17 3,12 Z",
            "M12,9 A3,3 0 1,0 12,15 A3,3 0 1,0 12,9 Z",
        )
    }
    val shield: ImageVector by lazy {
        qIcon("shield", "M12,3 L19.5,6 V11.5 C19.5,16 16.3,19.4 12,21 C7.7,19.4 4.5,16 4.5,11.5 V6 Z", "M8.8,12 L11.2,14.4 L15.4,9.8")
    }
    val globe: ImageVector by lazy {
        qIcon(
            "globe",
            "M12,3.5 A8.5,8.5 0 1,0 12,20.5 A8.5,8.5 0 1,0 12,3.5 Z",
            "M3.8,9.5 H20.2", "M3.8,14.5 H20.2", "M12,3.5 C9,6.5 9,17.5 12,20.5 C15,17.5 15,6.5 12,3.5 Z",
        )
    }
    val bookmark: ImageVector by lazy { qIcon("bookmark", "M6,4 H18 V20.5 L12,16.3 L6,20.5 Z") }
    val share: ImageVector by lazy { qIcon("share", "M12,15.5 V3.5", "M7.5,8 L12,3.5 L16.5,8", "M5,13.5 V19.5 C5,20.3 5.7,21 6.5,21 H17.5 C18.3,21 19,20.3 19,19.5 V13.5") }
    val volume: ImageVector by lazy { qIcon("volume", "M4,9.5 H8 L13,5.5 V18.5 L8,14.5 H4 Z", "M16.5,9 C17.6,9.8 17.6,14.2 16.5,15", "M18.5,6.5 C21,8.5 21,15.5 18.5,17.5") }
    val more: ImageVector by lazy {
        qIcon(
            "more",
            fills = listOf(
                "M5.6,10.2 A1.8,1.8 0 1,0 5.6,13.8 A1.8,1.8 0 1,0 5.6,10.2 Z",
                "M12,10.2 A1.8,1.8 0 1,0 12,13.8 A1.8,1.8 0 1,0 12,10.2 Z",
                "M18.4,10.2 A1.8,1.8 0 1,0 18.4,13.8 A1.8,1.8 0 1,0 18.4,10.2 Z",
            ),
        )
    }
    val info: ImageVector by lazy {
        qIcon(
            "info",
            "M12,3.5 A8.5,8.5 0 1,0 12,20.5 A8.5,8.5 0 1,0 12,3.5 Z",
            "M12,11 V16.5",
            fills = listOf("M12,7.1 A1.2,1.2 0 1,0 12,9.5 A1.2,1.2 0 1,0 12,7.1 Z"),
        )
    }

    /** 图标章节展示用的有序清单（名称 → 图形） */
    val gallery: List<Pair<String, ImageVector>> by lazy {
        listOf(
            "search" to search, "message" to message, "send" to send, "heart" to heart,
            "star" to star, "bell" to bell, "camera" to camera, "bookmark" to bookmark,
            "person" to person, "sliders" to sliders, "droplet" to droplet, "layers" to layers,
            "clock" to clock, "lock" to lock, "shield" to shield, "globe" to globe,
            "moon" to moon, "sun" to sun, "book" to book, "code" to code,
            "copy" to copy, "share" to share, "download" to download, "sparkle" to sparkle,
            "grid" to grid, "eye" to eye, "play" to play, "volume" to volume,
        )
    }
}
