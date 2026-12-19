#!/usr/bin/env python3
"""Turns a v2rayNG checkout into Pixly (blue pixel galaxy). Usage: python3 pixly_patch.py <v2rayNG-root>"""
import os, re, sys
from PIL import Image, ImageDraw

ROOT = sys.argv[1]
A = ROOT + '/V2rayNG/app'
M = A + '/src/main'
K = M + '/java/com/v2ray/ang'
R = M + '/res'

def rd(p):
    with open(p, encoding='utf-8') as f:
        return f.read()

def wr(p, s):
    with open(p, 'w', encoding='utf-8') as f:
        f.write(s)

def sub(path, old, new, all_=False):
    s = rd(path)
    assert old in s, 'not found in %s: %s' % (path, old[:70])
    wr(path, s.replace(old, new) if all_ else s.replace(old, new, 1))

def rx(path, pat, new):
    s = rd(path)
    t, n = re.subn(pat, lambda m: new, s, count=1, flags=re.S)
    assert n == 1, 'regex miss in %s: %s' % (path, pat[:60])
    wr(path, t)

# ---------- identity ----------
sub(A + '/build.gradle.kts', 'applicationId = "com.v2ray.ang"', 'applicationId = "app.pixly.client"')
sub(K + '/util/Utils.kt', 'fun isXray(): Boolean = BuildConfig.APPLICATION_ID.startsWith("com.v2ray.ang")', 'fun isXray(): Boolean = true')
sub(R + '/values/strings.xml', '<string name="app_name" translatable="false">v2rayNG</string>', '<string name="app_name" translatable="false">Pixly</string>')
sub(R + '/values/strings.xml', '<string name="title_pref_promotion">Promotion</string>', '<string name="title_pref_promotion">Pixell_CH Channel</string>')

# ---------- links ----------
sub(K + '/AppConfig.kt', 'const val TG_CHANNEL_URL = "https://t.me/github_2dust"', 'const val TG_CHANNEL_URL = "https://t.me/Pixell_CH"')
sub(K + '/AppConfig.kt', 'const val APP_PROMOTION_URL = "aHR0cHM6Ly85LjIzNDQ1Ni54eXovYWJjLmh0bWw="', 'const val APP_PROMOTION_URL = "aHR0cHM6Ly90Lm1lL1BpeGVsbF9DSA=="')
sub(K + '/AppConfig.kt', 'const val APP_URL = "$GITHUB_URL/2dust/v2rayNG"', 'const val APP_URL = "$GITHUB_URL/pixelCH/Pixel_clinetv2ray"')

# ---------- subscriptions: auto update on by default, every 6 hours ----------
sub(K + '/dto/entities/SubscriptionItem.kt', 'var autoUpdate: Boolean = false,', 'var autoUpdate: Boolean = true,')
sub(K + '/dto/entities/SubscriptionItem.kt', 'var updateInterval: Long = 1440, // in minutes, default to 24 hours', 'var updateInterval: Long = 360, // in minutes, default to 6 hours')

# ---------- theme ----------
T = K + '/ui/mobile/compose/Theme.kt'
DARK = '''private val DarkColor = darkColorScheme(
    primary = Color(0xFF4DA3FF),
    onPrimary = Color(0xFF001B3D),
    primaryContainer = Color(0xFF0B2A6B),
    onPrimaryContainer = Color(0xFFD6E8FF),
    secondary = Color(0xFF7CC4FF),
    onSecondary = Color(0xFF00243F),
    secondaryContainer = Color(0xFF12305E),
    onSecondaryContainer = Color(0xFFD6E8FF),
    tertiary = Color(0xFF2FE0D2),
    onTertiary = Color(0xFF00201D),
    tertiaryContainer = Color(0xFF0B4F55),
    onTertiaryContainer = Color(0xFFB9FFF8),
    error = Color(0xFFFF6B8A),
    errorContainer = Color(0xFF5B1230),
    onError = Color(0xFF33000F),
    onErrorContainer = Color(0xFFFFD9E1),
    background = Color(0xFF02060A),
    onBackground = Color(0xFFE6F0FF),
    surface = Color(0xFF050B14),
    onSurface = Color(0xFFE6F0FF),
    surfaceVariant = Color(0xFF14223A),
    onSurfaceVariant = Color(0xFFA9C0E0),
    outline = Color(0xFF4A678F),
    outlineVariant = Color(0xFF1E3358),
    inverseSurface = Color(0xFFE6F0FF),
    inverseOnSurface = Color(0xFF050B14),
    inversePrimary = Color(0xFF1F5FBF),
    scrim = Color(0xFF000000),
    surfaceTint = Color(0xFF4DA3FF),
    surfaceContainerLowest = Color(0xFF02060A),
    surfaceContainerLow = Color(0xB3081224),
    surfaceContainer = Color(0xB30B1A33),
    surfaceContainerHigh = Color(0xE6102446),
    surfaceContainerHighest = Color(0xF2163058),
)
'''
LIGHT = '''private val LightColor = lightColorScheme(
    primary = Color(0xFF1F5FBF),
    onPrimary = Color(0xFFFFFFFF),
    primaryContainer = Color(0xFFD6E8FF),
    onPrimaryContainer = Color(0xFF001B3D),
    secondary = Color(0xFF2563EB),
    tertiary = Color(0xFF0B8F86),
    background = Color(0xFFF6FAFF),
    surface = Color(0xFFF6FAFF),
    onSurface = Color(0xFF0B1A33),
    surfaceVariant = Color(0xFFDDE8F7),
    surfaceTint = Color(0xFF1F5FBF),
)
'''
rx(T, r'private val DarkColor = darkColorScheme\(.*?\n\)\n', DARK)
rx(T, r'private val LightColor = lightColorScheme\(.*?\n\)\n', LIGHT)
sub(T, 'val colorPing = Color(0xFF009966) // Green', 'val colorPing = Color(0xFF2FE0D2)')
sub(T, 'val colorConfigType = Color(0xFFf97910) // Orange', 'val colorConfigType = Color(0xFF7CC4FF)')
sub(T, 'val colorFabActive = Color(0xFFf97910) // Orange', 'val colorFabActive = Color(0xFF4DA3FF)')
sub(T, 'decodeSettingsString(AppConfig.PREF_UI_MODE_NIGHT, "0") ?: "0"', 'decodeSettingsString(AppConfig.PREF_UI_MODE_NIGHT, "2") ?: "2"', True)
sub(T, 'decodeSettingsBool(AppConfig.PREF_DYNAMIC_COLOR, true)', 'decodeSettingsBool(AppConfig.PREF_DYNAMIC_COLOR, false)', True)
sub(K + '/ui/tv/settings/TvSettingsForm.kt', 'rememberMmkvBool(AppConfig.PREF_DYNAMIC_COLOR, true)', 'rememberMmkvBool(AppConfig.PREF_DYNAMIC_COLOR, false)')
sub(T, '            Box(modifier = Modifier.fillMaxSize()) {\n                AppNotificationBridge()', '            Box(modifier = Modifier.fillMaxSize()) {\n                PixlyGalaxy()\n                AppNotificationBridge()')
with open(T, 'a', encoding='utf-8') as f:
    f.write('''

@Composable
fun PixlyGalaxy() {
    androidx.compose.foundation.Canvas(modifier = Modifier.fillMaxSize()) {
        drawRect(color = Color(0xFF02060A))
        val w = size.width
        val h = size.height
        val big = maxOf(w, h) * 0.55f
        listOf(
            Triple(0.2f, 0.15f, 0x334DA3FF),
            Triple(0.9f, 0.55f, 0x2E2563EB),
            Triple(0.4f, 0.98f, 0x2E2563EB)
        ).forEach { (fx, fy, c) ->
            val center = androidx.compose.ui.geometry.Offset(w * fx, h * fy)
            drawCircle(
                brush = androidx.compose.ui.graphics.Brush.radialGradient(
                    colors = listOf(Color(c), Color.Transparent),
                    center = center,
                    radius = big
                ),
                radius = big,
                center = center
            )
        }
        val rnd = kotlin.random.Random(7)
        repeat(140) {
            val s = if (rnd.nextBoolean()) 2.5f else 4f
            drawRect(
                color = Color.White.copy(alpha = 0.25f + rnd.nextFloat() * 0.6f),
                topLeft = androidx.compose.ui.geometry.Offset(rnd.nextFloat() * w, rnd.nextFloat() * h),
                size = androidx.compose.ui.geometry.Size(s, s)
            )
        }
    }
}
''')
sub(K + '/ui/mobile/main/component/MainScreen.kt', 'Scaffold(\n            contentWindowInsets = ScaffoldDefaults.contentWindowInsets,', 'Scaffold(\n            containerColor = androidx.compose.ui.graphics.Color.Transparent,\n            contentWindowInsets = ScaffoldDefaults.contentWindowInsets,')

# window background / status bar
for p in (R + '/values/themes.xml', R + '/values-night/themes.xml'):
    s = rd(p)
    s = re.sub(r'(<color name="window_background_(?:light|dark)">)#[0-9A-Fa-f]{6,8}(</color>)', r'\1#FF02060A\2', s)
    s = s.replace('<item name="android:windowLightStatusBar">true</item>', '<item name="android:windowLightStatusBar">false</item>')
    wr(p, s)

# ---------- icon: pixel P ----------
sub(R + '/values/ic_launcher_background.xml', '#FFFFFF', '#02060A')
P = ["1111.", "1...1", "1...1", "1111.", "1....", "1....", "1...."]

def pixel_p(size, bg=None, circle=False, scale=0.07):
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if bg:
        if circle:
            d.ellipse([0, 0, size - 1, size - 1], fill=bg)
        else:
            d.rounded_rectangle([0, 0, size - 1, size - 1], radius=int(size * 0.22), fill=bg)
    cell = size * scale
    ox = (size - cell * 5) / 2
    oy = (size - cell * 7) / 2
    gap = max(1, int(cell * 0.1))
    for r, row in enumerate(P):
        for c, ch in enumerate(row):
            if ch == '1':
                t = r / 6.0
                col = (int(143 - 80 * t), int(208 - 50 * t), 255, 255)
                x0 = int(ox + c * cell)
                y0 = int(oy + r * cell)
                d.rectangle([x0, y0, int(x0 + cell) - gap, int(y0 + cell) - gap], fill=col)
    return img

FG = {'mdpi': 108, 'hdpi': 162, 'xhdpi': 216, 'xxhdpi': 324, 'xxxhdpi': 432}
LG = {'mdpi': 48, 'hdpi': 72, 'xhdpi': 96, 'xxhdpi': 144, 'xxxhdpi': 192}
for dens in FG:
    d = R + '/mipmap-' + dens
    os.makedirs(d, exist_ok=True)
    pixel_p(FG[dens]).save(d + '/ic_launcher_foreground.png')
    pixel_p(LG[dens], bg=(2, 6, 10, 255), scale=0.09).save(d + '/ic_launcher.png')
    pixel_p(LG[dens], bg=(2, 6, 10, 255), circle=True, scale=0.085).save(d + '/ic_launcher_round.png')
print('Pixly patch applied')
