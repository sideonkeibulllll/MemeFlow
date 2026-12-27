﻿﻿# 一键构建 Full / Lite 两个 APK 并复制到 release/
# 规则：先编 Lite（versionCode = Full + 1），嵌进 Full 的 assets/lite/app-lite.apk，再编 Full。
# 用法：powershell -ExecutionPolicy Bypass -File build_all.ps1 [-SkipLite]
param(
    [switch]$SkipLite
)
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $root

$versionName = ([regex]::Match((Get-Content (Join-Path $root 'app\build.gradle') -Raw), 'versionName\s+"([^"]+)"')).Groups[1].Value
if (-not $versionName) { throw '未能从 app/build.gradle 读取 versionName' }
$gradlew = Join-Path $root 'gradlew.bat'
$liteOut = Join-Path $root 'app\build\outputs\apk\lite\debug\app-lite-debug.apk'
$fullOut = Join-Path $root 'app\build\outputs\apk\full\debug\app-full-debug.apk'
$release = Join-Path $root 'release'
New-Item -ItemType Directory -Force $release | Out-Null

if (-not $SkipLite) {
    Write-Host '=== [1/3] 构建 Lite APK ==='
    & $gradlew :app:assembleLiteDebug --console=plain
    if ($LASTEXITCODE -ne 0) { throw 'Lite 构建失败' }
    Copy-Item $liteOut (Join-Path $root 'app\src\full\assets\lite\app-lite.apk') -Force
    Copy-Item $liteOut (Join-Path $release "meme-random-lite-v$versionName.apk") -Force
} else {
    Write-Host '=== [1/3] 跳过 Lite 构建，沿用已内嵌的 app-lite.apk ==='
    if (-not (Test-Path (Join-Path $root 'app\src\full\assets\lite\app-lite.apk'))) {
        throw '缺少 app\src\full\assets\lite\app-lite.apk，请去掉 -SkipLite 重新构建'
    }
}

Write-Host '=== [2/3] 构建 Full APK（含 1988 张出厂图 + 内嵌 Lite）==='
& $gradlew :app:assembleFullDebug --console=plain
if ($LASTEXITCODE -ne 0) { throw 'Full 构建失败' }
Copy-Item $fullOut (Join-Path $release "meme-random-full-v$versionName.apk") -Force

Write-Host '=== [3/3] 产物 ==='
Get-ChildItem $release -Filter "*.apk" | Sort-Object Name | ForEach-Object {
    '{0,-38} {1,8:N1} MB' -f $_.Name, ($_.Length / 1MB)
}
Write-Host '完成。运行 python _fileserve.py 可局域网下载 release/ 里的 APK。'
