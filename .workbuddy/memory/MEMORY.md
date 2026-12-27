# MemeFlow 项目长期约定

## 角色边界
- 打标流程：读 skill → 处理一个分区 → 更新任务标志。
- 记忆里不要写「本 AI / 其他 AI」这种角色对立句 —— 记忆会注入每个会话，只会让执行方分心。

## 打标数据契约（极简版，2026-10-19 起）
- 唯一权威定义：`Emoji/LABELING_PROMPT.md`（119 行）。v2 / v3 存档在同目录，**不用读**。
- **一个判据**：「如果是我，我会发这张吗？」会 → keep，不会 → drop，犹豫 → drop。
- **唯一门槛**：keep 必须能写出一句 ≤20 字、第一人称、我真会打出去的话。
  写不出、或写完觉得别扭 → drop。两张 keep 的台词不能重复（重复说明一张是多余的）。
- **三类不发**：不是我的东西（真人/截图/素材/水印/糊）、不值得发（不难看但说不出好在哪）、
  显得廉价（讨好/索取/发疯/爹味/用力过猛的可爱）。
- 字段只要 8 个：`file` / `verdict` / `desc` / `category` / `symbol` / `mood` / `intensity` / `tags`。
  **不写 `personas`**——`build_persona.js` 的 `inferPersonas()` 会用 symbol+mood+intensity 推。
  drop 只写 `why`，四选一：`不是我的东西` / `不值得发` / `显得廉价` / `我会犹豫`。
- **任务标志 = `labels.json` 顶层 `status`**：`pending` / `done` / `failed`(+`error`)。
- **AI 只做粗筛，主人手动终审** —— 这是产品前提，不要为了提高命中率把规则越堆越细。
  规则一多，AI 就从"判断"退化成"勾选清单"，反而更像机器。
- 不移动 / 不重命名 / 不删除任何图片；不改 `_meta.json` / `INDEX.csv` / `BATCHES.md`。
- **存量 4004 张是 v2 判的，不再重筛**（主人拍板）。新旧两套标准并存，账面对不上是正常的。

## 判重（网络收集的图库必踩）
- **md5 判不出「同一张图的不同分辨率」** —— 尺寸不同 hash 必不同（126px vs 200px 是常态）。
- 正确做法：两张都 `resize` 到同尺寸后 `ImageChops.difference`，**`getbbox()` 为 None 才是真重复**；
  bbox 非 None 说明只是缩放差异（同姿势不同分辨率）→ 同样按 `可替代` drop，保留分辨率高/更清晰的那张。
- 每个分区开工前先跑一遍判重，比逐张看图省一半时间。

## 同一角色成套图的筛选要点
- 网络收集常出现「同一角色整套表情」（20~30 张一个 chibi）。这类分区**同功能的多个姿势要互相做增量检验**，
  否则能塞进 6 张同义「累瘫」把 P3 刷爆。
- 做法：同一功能族（累瘫/躺平/懵/点赞）只留**场景最独立**的 1~2 张，其余按 `可替代` drop。

## 产品形态（重要，别做过头）
- **人格状态 = 筛选条件**，与原有 `category` 筛选同级，不是独立的「一发入魂」页面。
- 用户在网格里扫一屏随机图，自己挑 —— **不是我挑随机，是随机给一批我来挑**。
- 曾经做过「1 张主推 + 3 张备选 + 熔断」的舞台形态，被主人否掉（采样空间太小、算法替人做决定）。
- 入口在「搜索 → 分类」，5 个按钮用自述文案（「我快没电了」）。
- 长按格子的编辑弹窗：描述框显示 `desc`，分类按钮是 P1~P5。

## 数据流
```
Emoji/partXXX/labels.json  (打标 AI 产出)
        ↓  npm run build:persona
assets/persona.json + web/assets/persona.json
        ↓
web/index.html 人格模式（Android 走 Data/meme/，浏览器走 web/assets/）
```

## 产品定位
- 不是「表情包管理器」，是「人格外挂 / 人设守门人」。
- 核心交互是「3 秒决策，一发入魂」，不是「浏览收藏」。
- 五个人格侧面 = 电量 × 关系浓度 二维场，不是五个文件夹。

## 双 APK 架构（图片怎么进手机）
- **Full APK**（大 App）= `assets/public/assets/` 里打包全部图片 + 内嵌 `assets/lite/app-lite.apk`
- 首次启动 `MainActivity.copyAssetsToData()`：按 `assets/public/assets/memes.json` 的数组，
  把图复制到 `getFilesDir()/meme/默认/`，写出 `index.json`，用 SharedPreferences 的
  `assets_copied` 标记防重复
- 复制完 `installLiteApkIfNeeded()` 弹装 **Lite APK**（小 App，不含图，包名相同 → 共享私有目录）
- 结论：要让图进 App，**只需放进 `web/assets/` 并更新 `memes.json`**，不需要额外开发

## 图片源唯一化
- **`Emoji/` 是唯一内容源**（6946 张 / 238 分区，含补录的 partF001~F004）。
  skill 的 AI 只看这里就够，不用去别处找图。
- `assets/` 与 `web/assets/` 是发布副本（6968 文件 / 847MB），全部硬链接，不额外占空间。
- `node merge_emoji.js`：Emoji → assets 去重合并（硬链接）+ 重写 memes.json
- `node absorb_to_emoji.js`：assets 独有内容 → 补进新的 partF 分区（含 _meta/labels 预置）
- 两个脚本都幂等，可反复跑。
- 命名有两套且都要支持：Emoji 用 `NN_hash8.ext`，旧 assets 用纯 md5 `md5.ext`。

## 体积红线（改图前先想清楚）
- 图片 847MB → APK 约 813MB → 装后占用约 1.7GB（APK + 私有目录）
- `du` 对硬链接会去重，算真实体积必须用 `fs.statSync` 累加

## 构建
- 安卓为主战场（`npm run build:android`）。Electron 桌面端为附带。
- 网页端本地预览：在项目根起静态服务，访问 `/web/index.html`（`assets/` 路径依赖根目录）。
- `web/assets/memes.json` 由 `merge_emoji.js` 或 `node build-web.js` 生成。
