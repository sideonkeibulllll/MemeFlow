package com.meme.random.ui

import android.app.Activity
import androidx.compose.animation.AnimatedVisibility
import androidx.compose.animation.core.tween
import androidx.compose.animation.fadeIn
import androidx.compose.animation.fadeOut
import androidx.compose.animation.slideInVertically
import androidx.compose.animation.slideOutVertically
import androidx.compose.foundation.Canvas
import androidx.compose.foundation.background
import androidx.compose.foundation.isSystemInDarkTheme
import androidx.compose.foundation.layout.Box
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.fillMaxSize
import androidx.compose.foundation.layout.navigationBarsPadding
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.layout.size
import androidx.compose.foundation.layout.width
import androidx.compose.foundation.shape.CircleShape
import androidx.compose.material3.Icon
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.DisposableEffect
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.SideEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.setValue
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.draw.clip
import androidx.compose.ui.geometry.Offset
import androidx.compose.ui.graphics.Brush
import androidx.compose.ui.graphics.Color
import androidx.compose.ui.platform.LocalView
import androidx.compose.ui.unit.dp
import androidx.core.view.WindowCompat
import com.meme.random.theme.ACCENTS
import com.meme.random.theme.LocalQ
import com.meme.random.theme.ModeSetting
import com.meme.random.theme.QIcons
import com.meme.random.theme.QType
import com.meme.random.theme.QinglanTheme
import kotlinx.coroutines.delay

/** 柔光背景：一层底色 + 两团主色径向光晕，静态绘制，不做模糊。 */
@Composable
private fun Backdrop(modifier: Modifier = Modifier) {
    val c = LocalQ.current
    Canvas(modifier) {
        drawRect(brush = Brush.verticalGradient(listOf(c.bg, c.bg)))
        val r1 = size.width * 1.05f
        drawCircle(
            brush = Brush.radialGradient(
                colors = listOf(c.primary.copy(alpha = if (c.dark) 0.12f else 0.10f), Color.Transparent),
                center = Offset(size.width * 0.94f, size.height * 0.04f),
                radius = r1,
            ),
            radius = r1,
            center = Offset(size.width * 0.94f, size.height * 0.04f),
        )
        val r2 = size.width * 0.95f
        drawCircle(
            brush = Brush.radialGradient(
                colors = listOf(c.primary.copy(alpha = if (c.dark) 0.07f else 0.06f), Color.Transparent),
                center = Offset(size.width * 0.02f, size.height * 0.56f),
                radius = r2,
            ),
            radius = r2,
            center = Offset(size.width * 0.02f, size.height * 0.56f),
        )
    }
}

@Composable
fun MemeFlowApp(controller: MemeFlowController) {
    val systemDark = isSystemInDarkTheme()
    val dark = when (controller.modeSetting) {
        ModeSetting.Light -> false
        ModeSetting.Dark -> true
        ModeSetting.System -> systemDark
    }
    val accent = ACCENTS.firstOrNull { it.id == controller.accentId } ?: ACCENTS.first()

    QinglanTheme(accent = accent, dark = dark) {
        val c = LocalQ.current
        val view = LocalView.current
        SideEffect {
            (view.context as? Activity)?.window?.let { w ->
                val insets = WindowCompat.getInsetsController(w, view)
                insets.isAppearanceLightStatusBars = !dark
                insets.isAppearanceLightNavigationBars = !dark
            }
        }
        LaunchedEffect(Unit) { controller.start() }
        DisposableEffect(Unit) {
            onDispose { controller.dispose() }
        }

        Box(Modifier.fillMaxSize().background(c.bg)) {
            Backdrop(Modifier.fillMaxSize())
            HomeScreen(controller)
            SheetHost(controller)
            ToastHost(controller)
        }
    }
}

@Composable
private fun SheetHost(controller: MemeFlowController) {
    when (controller.sheet) {
        Sheet.Search -> SearchSheet(controller)
        Sheet.Settings -> SettingsSheet(controller)
        Sheet.TagEdit -> TagEditSheet(controller)
        Sheet.None -> Unit
    }
}

@Composable
private fun ToastHost(controller: MemeFlowController) {
    val c = LocalQ.current
    val text = controller.toastText
    val seq = controller.toastSeq
    var lastText by remember { mutableStateOf("") }
    if (text != null) lastText = text
    LaunchedEffect(seq) {
        if (text != null) {
            delay(1500)
            controller.clearToast(seq)
        }
    }
    Box(
        modifier = Modifier.fillMaxSize().navigationBarsPadding().padding(bottom = 92.dp),
        contentAlignment = Alignment.BottomCenter,
    ) {
        AnimatedVisibility(
            visible = text != null,
            enter = fadeIn(tween(160)) + slideInVertically(tween(240)) { it / 2 },
            exit = fadeOut(tween(140)) + slideOutVertically(tween(180)) { it / 2 },
        ) {
            Row(
                modifier = Modifier
                    .padding(horizontal = 24.dp)
                    .clip(CircleShape)
                    .background(c.ink)
                    .padding(horizontal = 16.dp, vertical = 11.dp),
                verticalAlignment = Alignment.CenterVertically,
            ) {
                Icon(QIcons.check, contentDescription = null, tint = c.bg, modifier = Modifier.size(14.dp))
                Spacer(Modifier.width(8.dp))
                Text(lastText, style = QType.label, color = c.bg, maxLines = 2)
            }
        }
    }
}
