---
name: memeflow-push-release
description: MemeFlow（表情包随机/推荐）项目的提交、推送与发布流程。当用户要求发版时使用。强制规则：推送必须打版本标签且不发 GitHub Release；推送前用 build_all.ps1 构建 Full/Lite 两个 APK 放到 release/，APK 不入库不推送。
---

# MemeFlow 推送与发布流程

## 仓库信息
- 远程：`origin` -> `https://github.com/sideonkeibulllll/MemeFlow.git`
- 主分支：`main`

## 版本号规则
- `versionName` 格式：`大版本.中版本.小更新`（如 `2.0.5`），标签带 `v` 前缀，如 `v2.0.5`
- `versionCode`：Full 后缀 20、Lite 后缀 21（`2.0.5` → Full `22050` / Lite `22051`）
- 每升一小版本：Full +10、Lite 再 +1，保证 Lite 能覆盖 Full、下一版 Full 又能覆盖回来
- 标签版本必须与 `app/build.gradle` 的 `versionName` 一致

## 硬性规则
1. 每次推送必须打标签，只推标签，不创建 GitHub Release（不要执行 `gh release create`）
2. 每次推送前必须构建 APK：`powershell -ExecutionPolicy Bypass -File build_all.ps1`（先编 Lite 并内嵌进 Full，再编 Full）
3. APK 不入库：`*.apk` 已在 `.gitignore` 中，不提交、不推送，产物只放 `release/`
4. 提交信息用中文，说明本次改动
5. 产物放 `release/` 文件夹方便查找：`meme-random-full-v<版本>.apk`、`meme-random-lite-v<版本>.apk`

## 操作步骤
1. 修改 `app/build.gradle`：更新 `versionName` 与 Full/Lite 的 `versionCode`
2. 构建：`powershell -ExecutionPolicy Bypass -File build_all.ps1`，确认 `release/` 下生成两个新版本 APK
3. 检查改动：`git status`、`git diff --stat`，确认没有误提交 build 产物、`local.properties`、出厂素材（`app/src/full/assets/assets/`、`app/src/full/assets/lite/`）和 `labeling/Emoji` 等大目录
4. 提交：`git add -A` 后 `git commit -m "<中文说明>"`
5. 打标签：`git tag v<versionName>`
6. 推送代码与标签：`git push origin main`，再 `git push origin v<versionName>`
7. 汇报：版本号、标签名、提交哈希、APK 本地路径（不入库）
8. 可选（设备连着 adb 时）：`adb -s <serial> install -r release/meme-random-full-v<版本>.apk`，装完用 `adb -s <serial> shell dumpsys package com.meme.random` 核对 `versionName`

## 实测经验（2026-12-31，v2.0.5 跑通）

### 环境
- 本机 JDK 21 可直接跑 AGP 8.12.3；`local.properties` 不入库，新机需手写 `sdk.dir=C\:\\Users\\tianming\\AppData\\Local\\Android\\Sdk`
- 依赖：Compose BOM 2025.10.01 · Activity Compose 1.11.0 · Coil 2.7.0
- Full 约 214 MB（含 1988 张出厂图 + 内嵌 Lite），Lite 约 12 MB；`build_all.ps1` 编的是 debug 变体，已自动签名可直接装机

### 构建与装机
- 一键构建：`powershell -ExecutionPolicy Bypass -File build_all.ps1`（全量）；只改了 Kotlin/资源且内嵌 Lite 没变时可用 `-SkipLite`
- 产物：`release/meme-random-full-v<版本>.apk`、`release/meme-random-lite-v<版本>.apk`
- 局域网下载：`python _fileserve.py`，地址 `http://192.168.10.41:8903/`
- 装机：`adb -s 7dd683dd install -r <apk 路径>`；Full 与 Lite 同 applicationId，只能按 versionCode 升级，降级会报 `INSTALL_FAILED_VERSION_DOWNGRADE`
- 设备：`7dd683dd`（OPPO / ColorOS，Android 16，1080×2400）

### 注意
- 调试截图 `.tmp_*.png`、临时解包目录提交前删干净
- 推 tag 前先 `git ls-remote --tags origin` 确认没重名，重名就顺延小版本
- 版本记录：
  - v2.0.0 原生重写起步（扫/列/放、青岚设计语言）
  - v2.0.1 更新不重复复制、不删用户导入图、分享计数改为实际跳转后计数
  - v2.0.2 无间隙方格 + 1dp 分隔线、等比缩放
  - v2.0.3 新图标
  - v2.0.4 原生重写 MemeFlow（Kotlin + Compose + 青岚）
  - v2.0.5 冷启动优化（IO 线程化、标签拆文件、Lite 解包缓存、预加载瘦身）+ 自研推荐算法
