# MemeFlow「随机表情包」· 安卓复刻规格书

> 依据仓库 `C:\Users\tianming\Desktop\test\picture-awa-manual` 的**当前源码**整理，基准版本 `v1.5.6`（`versionCode 20560`）。
> 目标：另一支团队只看这份文档，从零写出的安卓 App 在**功能、交互逻辑、数据、原生集成**上与现版达到「神似」。界面布局、视觉风格、控件形态由新前端自由设计，本文不做约束。
> 仓库里 `README.md` / `README_CN.md` / `DEVELOPER_GUIDE.md` / `信息.md` 停留在旧版本（描述的还是 Electron 桌面端、四情绪分类、图片打包进 APK），以本规格书为准。

---

## 0. 一页速览

| 项 | 值 |
|---|---|
| 应用名 | 随机表情包 |
| 包名 | `com.meme.random` |
| 形态 | 单 Activity + WebView（Capacitor 8）承载前端；界面由新前端自行设计 |
| 核心玩法 | 按设定行列铺满表情图；点一下 → 调起系统分享把这张图发出去；权重 +1，越常用越容易被抽到 |
| 功能入口 | 一屏表情网格 + 刷新 + 搜索（标签 / 星标 / 分类 / 排序）+ 设置 + 标签编辑 + 星标 |
| 数据 | `localStorage` 存权重/标签/使用记录/网格配置/星标/常显开关；图片与索引存应用私有目录 `files/meme/` |
| 图库 | 出厂约 1988 张精选图打进 Full APK；Lite APK（约 4.4 MB）不带图，启动后由 Full 内嵌的 Lite 覆盖安装切换 |
| 人格体系 | P1~P5 五个人格分类，`persona.json` 提供每张图的五维分、描述、标签；首次启动自动合并进标签库 |
| 系统集成 | 可接收其他 App 分享来的图片（单张/多张），存到 `meme/share/`；长按刷新键 500 ms 返回上一页 |
| 最低系统 | Android 7.0（minSdk 24），compileSdk/targetSdk 36 |

**功能闭环（按优先级）**：
1. 网格刷新 + 加权随机 + 同屏去重 + 历史页后退/前进；
2. 点格子调系统分享、权重/使用记录累加；
3. 长按格子 500 ms 编辑标签（文本 + P1~P5 + 星标）；
4. 搜索（标签关键词 / 星标筛选 / 分类筛选 / 三种排序分页）；
5. 设置（行列 1~6 × 1~4、常显描述开关、ZIP 导入、配置导入导出、重建索引）；
6. 系统分享接收、出厂图同步、Full/Lite 双包机制。

---

## 1. 产品定位

一个「个人表情包发射器」：
- 打开即是一屏随机表情（1×1 到 6×4 可选），不用翻相册；
- 点哪张就把哪张通过系统分享面板发到微信/QQ 等任意 App；
- 用得越多权重越高，下次更容易出现；
- 支持按人格状态（P1~P5）筛出一池图，随机或按顺序/最多使用/最近使用翻看；
- 支持从系统相册/其他 App 直接把图「分享到」本 App 入库；
- 支持 ZIP 批量导入、配置导出导入、重建索引去重。

---

## 2. 版本与工程基线

| 项 | 值 |
|---|---|
| 应用版本 | `1.5.6`，`versionCode 20560`（规则：`20000 + 版本数字`，如 1.5.6 → 20560） |
| 框架 | Capacitor `^8.4.2`（`@capacitor/core`、`@capacitor/android`、`@capacitor/cli`） |
| 原生插件 | `@capacitor/filesystem ^8.1.2`、`@capacitor/share ^8.0.1` |
| ZIP 解压 | `jszip.min.js`（原实现放在前端本地，可自选等效方案） |
| minSdk / compileSdk / targetSdk | 24 / 36 / 36 |
| JDK | 17+（构建脚本里用 JDK 21） |
| 权限 | `INTERNET`、`REQUEST_INSTALL_PACKAGES`（安装内嵌 Lite APK 用） |
| WebView 配置 | `androidScheme: "https"`，`webDir: "web"`，开启 WebContentsDebugging，控制台日志打到 logcat tag `WebView` |

原实现的前端全部写在 `web/index.html` 一个文件里（内联 CSS + JS，ES5 写法），新实现的技术栈与组织方式不限，只要行为符合本文档。

---

## 3. 功能与行为规格

### 3.1 启动流程

严格按顺序：
1. 读取 `localStorage`：权重 `meme-weights`、标签 `meme-tags`、网格 `meme-grid-config`、常显开关 `meme-show-cell-info`、使用记录 `meme-usage`、星标 `meme-starred`。
2. `loadMemes()`：
   - Android：循环最多 20 次、每次间隔 500 ms 读 `Data/meme/index.json`（`encoding:'utf8'`；若内容不是以 `{`/`[` 开头则按 base64 解码），拍平成 `folder/文件名` 列表并去重；只要非空就采用并返回；20 次都失败/为空 → 调 `regenerateIndex()` 全盘扫描。
   - 浏览器（调试）：`fetch('assets/memes.json')`，每个文件名前加 `默认/`。
3. `loadPersonaData()`：先 `fetch('assets/persona.json')`，Android 再尝试读 `Data/meme/persona.json`（能解析出合法 JSON 就覆盖）；最终无 `items` 或 `items` 为空则置 `fallback = true`。
4. `mergePersonaIntoTags()`：把人格标注合并进标签库（规则见 3.15）。
5. 按当前行列生成一屏空格子。
6. 应用常显描述状态。
7. `refreshAll()` 填充第一屏。
8. Android 且图库非空：500 ms 后启动预加载（`preloadPages(20)`）。

### 3.2 网格与刷新

- 格子总数 = `rows × cols`，行 1~6、列 1~4（保存设置与输入时夹紧）。
- 每格对应一张图（或空位）；同时携带三个信息：图片、权重值（`weights[name] || 1`，空位为 `-`）、描述文本（`memeTags[name].text || ''`）。
- 权重与描述默认**按住格子时才显示**；设置里开启「格子常显描述」后改为一直显示（该状态影响全部格子）。
- 重建网格时 `currentMemes` 重置为等长 `null` 数组。
- 刷新入口：用户触发刷新；切换筛选/排序、保存设置、导入、重建索引也会触发 `refreshAll()`。
- 刷新后：更新每格的图片、权重、描述，并 `saveCurrentPageToHistory()`。

### 3.3 随机算法

**单张抽取 `getRandomMeme(useWeight)`**：
1. 候选池 = 全部 `memes`；若 `currentFilter.type === 'category'`，过滤为 `memeTags[m] && memeTags[m].category === value` 的图；若 `currentFilter.type === 'sort'` 返回 `null`（走排序分支）。
2. 池空返回 `null`。
3. 若 `useWeight === true` 且 `weights` 非空：`total = Σ (weights[m] || 1)`，`r = Math.random() * total`，按顺序累减，首次 `r <= 0` 即选中（即按权重比例抽取）。
4. 否则等概率随机一张。

**整页生成 `generateRandomPage(count)`**：
- `hasPureRandom = count > 3 && !currentFilter`（多格且未筛选时，**第 0 格纯随机**，不乘权重；其余格走加权）。
- **同屏去重**：某格抽到本页已出现过的图，最多重抽 10 次（`guard < 10`）；仍重复就接受。
- 过滤模式下若池子为空，该格为 `null`（空格）。

**刷新主流程 `refreshAll()`**：
1. 若当前处于历史中间（`currentHistoryIndex < pageHistory.length - 1`）→ 调 `goForwardPage()` 并结束（刷新当「前进」用）。
2. 若当前是排序模式：`getSortedMemes(sort, total)` 取当前页，然后 `sortPageOffset++`。
3. 随机模式且 Android：尝试从预加载队列取一页（`takePreloadPage()`），命中则直接用（名字 + dataUrl），未命中再走生成。
4. 生成后 Android 端用 `Filesystem.readFile` 并行读取 base64（带内存缓存）渲染；浏览器端用相对路径 `assets/<basename>?t=时间戳`。
5. `refreshCount++` → 存历史 → 更新历史位置指示（见 3.5）。
6. 随机模式且 Android：100 ms 后检查预加载队列，不足阈值则补充。

**排序分页 `getSortedMemes(sortType, count)`**：
- 对全库每张取 `{name, count, lastUsed}`（无记录按 `{0, 0}`）；
- `order` 按 `name.localeCompare` 升序；`most` 按 `count` 降序；`recent` 按 `lastUsed` 降序；
- `start = sortPageOffset * count`；若 `start >= 总数` 则 `sortPageOffset = 0; start = 0`；返回 `[start, start+count)` 的切片（不足则少几格）。
- 切筛选/排序/清筛选时 `sortPageOffset` 归零。

### 3.4 分享（点击格子）

`shareMeme(index)`：
- 取 `memeName = currentMemes[index]`，空则忽略。
- **Android**：
  1. `Filesystem.readFile({ path: 'meme/' + memeName, directory: 'Data' })` 取 base64；
  2. `Filesystem.writeFile({ path: 'meme_' + Date.now() + '.' + ext, data: base64, directory: 'Cache' })`；
  3. `Share.share({ title, url: writeResult.uri })` 调起系统分享面板（标题文案自定）；
  4. 分享面板正常弹出即算成功（不关心用户最终发到哪）：`weights[memeName] = (weights[memeName] || 1) + 1`，`saveWeights()`；`recordMemeUsage`（`count++`、`lastUsed = Date.now()`）；该格权重显示同步更新；
  5. 报错信息含 `canceled` 则静默返回；其他错误给用户失败提示（含原因）。
- **非 Android**：只做第 4 步（权重 +1、记使用、刷新权重显示），不调分享。
- 权重没有上限（旧版曾有 10 上限，当前源码已无）。

### 3.5 历史页面（后退 / 前进）

- 最多保存 **10 页**，每页是 `currentMemes` 的数组快照（`folder/文件名` 或 `null`）。
- `saveCurrentPageToHistory()`：
  - 全空页不保存；
  - 计算页面哈希（对每格字符串做 `h = ((h << 5) - h) + charCode; h = h & h` 累加）；与历史最后一页哈希相同 → 不重复保存，只把索引对齐到末尾；
  - 若当前不在末尾（理论上不发生）截断未来；push 后若超 10 页删最旧；`currentHistoryIndex = length - 1`。
- **长按刷新 500 ms**（触摸按下起定时，抬起/滑动取消）→ `goBackPage()`：
  - `currentHistoryIndex <= 0` → 提示已是第一页；
  - 否则索引 -1、恢复该页（图片、权重、描述），并提示当前处于第 i/总 页。
  - 防连退：距上次后退不足 500 ms 不触发；长按触发后的那次点击不执行刷新。
- 回看历史时再刷新 → `goForwardPage()`：已在末尾返回 `false`（改为生成新页）；否则索引 +1、恢复该页，并提示继续浏览位置。
- 恢复页时 Android 必须走 base64（WebView 读不到 `Data/meme/` 相对路径）；异步加载回来前先校验 `currentMemes[idx] === name`，防止快速切换错位。
- 当历史 > 1 页且当前不在末尾时，需让用户看到当前所处的历史位置与「正在回看历史」的状态；回到最新页后该状态消失。
- 网页调试环境可用鼠标右键触发后退（原实现行为，安卓端不需要）。

### 3.6 标签编辑与星标

- 触发：**长按格子 500 ms**（触摸）。按下起 500 ms 定时器 → 置长按标记并打开该格的标签编辑；抬起/滑动取消定时器；长按后抬手的那次点击不触发分享。
- 打开时回填：该图已有标签的 `text`、`category`、星标状态；未选分类则不选中任何分类。
- 可编辑项：
  - 标签描述（文本输入）；
  - 分类（P1~P5 单选，语义见 3.15；可留空）；
  - 星标（开关）。星标切换**即时**写入 `memeStarred[memeName]` 并 `saveStarred()`，不依赖保存操作。
- 点保存 `saveTag()`：
  - 取输入文本 trim、选中的分类；
  - 文本或分类任一非空 → 写入 `memeTags[name] = { text, category: category || null, tags: prev.tags || [], src: 'user' }`（保留 AI 标签数组，标记为用户编辑，之后 AI 合并不会覆盖）；
  - 两者都空 → 删除该图标签（`delete memeTags[name]`）；
  - 保存到 `meme-tags`；更新该格描述显示；关闭编辑；给成功提示。
- 点取消：直接关闭，不改标签数据，`currentTagEditIndex = -1`（星标若已点过则保留）。

### 3.7 搜索（标签与星标）

搜索提供两种模式：**标签搜索**与**分类筛选**（分类筛选见 3.8）。

标签搜索行为：
- 打开搜索时清空输入、关闭星标筛选、默认进入标签搜索模式、聚焦输入框。
- 输入即时触发 `performSearch()`：
  - 星标筛选激活时：忽略关键词，列出所有 `memeStarred[m]` 为真的图；
  - 否则关键词为空 → 显示空态提示；
  - 否则遍历全库，仅看有 `memeTags[m]` 的图：`tag.text` 包含关键词（不区分大小写）或 `tag.tags[]` 任一包含关键词 → 命中。
- 星标筛选是一个可开关的状态：开启后需有明确的已启用反馈，再操作关闭；关闭后回到关键词搜索。
- 结果条目需展示：缩略图（或等效图片）、星标状态、完整名（`folder/文件名`）、标签文本（没有则显示「无标签」）、分类名称（无则留空）。
- 无结果时显示空态提示。
- 点击某条结果 → `showMemeFromSearch(name)`：关闭搜索，把**第 0 格**替换为该图（Android base64 / 浏览器相对路径），同步该格权重与描述显示。不写历史、不记录使用。

### 3.8 分类筛选与排序

- 选某个分类 `selectCategory(P)`：
  - 统计当前池子里 `memeTags[m].category === P` 的数量 `n`（AI 合并的标签也算）；
  - `n === 0` → 提示该状态还没有图、不切换；
  - 否则设 `currentFilter = { type:'category', value:P }`，关闭搜索；`n < 6` 时额外提示「这个状态只有 n 张」；然后 `refreshAll()`。
- 选排序 `selectSort(sort)`：`currentFilter = { type:'sort', value:sort }`（`order` 顺序浏览 / `most` 最多使用 / `recent` 最近使用），`sortPageOffset = 0`，关闭搜索，`refreshAll()`。
- 当前处于筛选或排序时，需持续可见当前模式，并提供**一键清除筛选**回到「全部」：`clearFilter()` → `currentFilter = null`，`sortPageOffset = 0`，`refreshAll()`。
- 筛选/排序状态不持久化（重启回「全部」）。

### 3.9 设置

设置项与行为：
1. **排列方式**：显示当前 `行 × 列`；可展开自定义，输入行数（1~6）与列数（1~4），输入时即时夹紧范围并更新预览。
2. **格子常显描述**：开关，点击即切换并写入 `meme-show-cell-info`（`'1'` / `'0'`），立即生效，无需保存。说明文案大意：开启后每格的描述和权重一直显示，关闭则按住格子才出现。
3. **导入表情包 (zip)**：见 3.10。
4. **配置管理**：导出配置、导入配置（见 3.11）、重新生成索引（见 3.12）。
5. **保存 / 取消**：
   - 保存 `saveSettings()`：夹紧后写入 `meme-grid-config` → 清空预加载队列 → 重建网格 → `refreshAll()` → Android 500 ms 后 `preloadPages(20)` → 关闭设置；
   - 取消：关闭设置，不保存行列改动（常显开关已即时保存）。

### 3.10 ZIP 导入

- 选 zip 文件后：
  - 目标文件夹名 `import-YYYY-MM-DD-HH-mm`（当前时间）；
  - 读取 `file.arrayBuffer()` → `JSZip.loadAsync`（先提示正在读取）；
  - 提示正在解压到该文件夹；
  - 遍历 zip 内所有非目录条目，扩展名属于 `.jpg/.jpeg/.png/.gif/.webp` 的取 basename，`entry.async('base64')`，Android 写 `Data/meme/<folderName>/<basename>`（`recursive: true`），计数成功张数；
  - `count > 0`：提示导入成功与张数 → `regenerateIndex()` → `refreshAll()` → 500 ms 后补预加载 → 提示完成；
  - `count === 0`：提示未找到可导入的图片；
  - 异常：提示导入失败原因；最后清空文件选择以便重复选同一文件。
- 未选文件：给出提示。

### 3.11 配置导出 / 导入

**导出**：
- 生成 JSON：`{ version: '1.0', exportTime: ISO时间, gridConfig, weights, tags, usage, starred }`，文件名 `memeflow-config-<毫秒时间戳>.json`，2 空格缩进。
- Android：先写 `Data/meme/<文件名>`（base64 UTF-8），提示已保存到应用目录；再写 `Cache/<文件名>` 并调起系统分享把该 JSON 发出去（分享标题/说明/选择器标题文案自定），成功后同样提示已保存到应用目录；分享取消静默；其他分享异常提示已保存到应用目录（分享取消）。
- 浏览器：Blob 下载，提示已导出。
- 外层异常（非取消）：提示导出失败原因。

**导入**：
- 选 `.json` 文件后（先提示正在读取）：
- Android 用 `Filesystem.readFile({ path: file.uri })`，先尝试 base64 解码（`decodeURIComponent(escape(atob(data)))`），失败则按明文；浏览器 `file.text()`。
- `JSON.parse` 后校验 `version` 存在，否则提示配置文件格式无效。
- 合并规则：
  - `gridConfig`：**覆盖**，夹紧 1~6 / 1~4，保存；
  - `weights`、`tags`、`usage`：逐 key **覆盖合并**，保存；
  - `starred`：只合并值为真的 key，保存；
- 完成后重建网格 → `refreshAll()` → 提示已导入；异常提示失败原因；清空文件选择。

### 3.12 重新生成索引

- 触发后（先提示正在重建、不影响权重/标签/使用记录）→ `regenerateIndex()` → 重建网格 → `refreshAll()` → 提示已重新生成。
- `regenerateIndex()` 细节：
  - 非 Android：`memes = []` 直接返回；
  - 确保 `Data/meme` 存在；`readdir('meme')`：
    - 子目录 → 读取其中图片文件，记为 `{folder: 子目录名, name, size}`；
    - 根目录下的图片文件 → 记为 `{folder: 'default', name, size}`；
  - **内容去重** `dropDuplicateContent(entries)`：按 `size` 分组，只有同尺寸 ≥ 2 张的组才处理；组内按 `preferNewName` 排序（文件名带 `_<8位hex>.` 的优先，其次字典序）；逐张读 base64 算 `quickContentHash`（`h = ((h<<5)+h+code)&0xffffffff`，返回 `长度:h`），哈希已见则该张丢弃；
  - 用保留项构建 `indexData = { folder: [name...] }` 与 `memes = ['folder/name'...]`；
  - 写 `Data/meme/index.json`（UTF-8，`recursive: true`）；
  - 清空预加载队列；
  - 结果提示包含最终张数；有去重时额外报告去掉的重复副本数；
  - 异常时 `memes = []`。

### 3.13 接收系统分享（`onShareReceived`）

- 由原生 `MainActivity.handleShareIntent` 调起：`evaluateJavascript("if(typeof onShareReceived === 'function') { onShareReceived('share'); }")`。
- 前端 `onShareReceived(folderName)`：
  1. 提示已收到分享的图片、正在刷新；
  2. `await regenerateIndex()`（全盘重建索引，新图自动进池）；
  3. 重建网格、`refreshAll()`；
  4. 提示分享图片已导入到 `[share]` 文件夹。

### 3.14 预加载与内存缓存

- 内存图片缓存 `imageCache`：`{ 'folder/name': 'data:image/<ext>;base64,...' }`，上限 `IMAGE_CACHE_MAX = 200`；超限时**整体清空**再存入（近似 LRU）。
- 预加载队列 `preloadQueue`：元素为一页 `[{ name, dataUrl }, ...]`。
- 常量：每次预加载 `preloadPageSize = 20` 页；队列长度 ≤ `preloadRefillThreshold = 10` 时补 `preloadRefillCount = 10` 页；同一时刻只跑一个预加载（`isPreloading`）。
- 触发时机：启动后 500 ms、保存设置后 500 ms、ZIP 导入后 500 ms；每次从队列取页刷新后 100 ms 检查补充。
- 仅随机模式使用预加载队列；排序/筛选分页不走队列。

### 3.15 人格标注合并（AI 标签 → 本地标签）

**人格分类对照**（数据语义，界面显示方式由前端自定）：

| ID | 人格名 | 语义（原版自述） |
|---|---|---|
| P1 | 限量热情者 | 想主动热一下 |
| P2 | 少年音点火者 | 这个我好喜欢 |
| P3 | 过载透明者 | 我快没电了 |
| P4 | 温柔锋刃 | 到此为止 |
| P5 | 浪漫纵火者 | 想认真说点 |

- `mergePersonaIntoTags()`：
  - 仅在 `personaIndex` 就绪（`!fallback` 且 `items` 非空）时执行；
  - 遍历 `memes`：若已有标签且 `src === 'user'` → **跳过**（用户手改优先）；
  - 否则查 `lookupPersona(name)`，命中则取：分类 `c`（没有则取五维分最高项）、描述 `d`、标签数组 `t`；
  - 三者全空跳过；否则覆盖写入 `memeTags[name] = { text: d, category: c || null, tags: t, src: 'ai' }`；
  - 有增改则 `saveTags()`。
- `lookupPersona(name)` 三层匹配：
  1. `items[完整路径]`；
  2. `items[basename]`；
  3. 从文件名抽 8 位 hash（`_([0-9a-f]{8})\.` 或 `^([0-9a-f]{8})[0-9a-f]{24}\.`），经 `personaIndex.hash[hash8]` 得 basename 再查 `items`。

---

## 4. 数据模型

### 4.1 localStorage（WebView 域下）

| key | 结构 | 说明 |
|---|---|---|
| `meme-weights` | `{ "folder/name": number }` | 权重，缺省视为 1；每次成功分享 +1 |
| `meme-tags` | `{ "folder/name": { text, category, tags, src } }` | `category ∈ P1..P5 \| null`；`tags` 为 AI 标签数组；`src ∈ 'ai' \| 'user'` |
| `meme-usage` | `{ "folder/name": { count, lastUsed } }` | 使用次数与最后使用毫秒时间戳 |
| `meme-grid-config` | `{ rows, cols }` | 默认 `{1,1}` |
| `meme-show-cell-info` | `'1' \| '0'` | 格子权重/描述是否常显，默认 `'0'`（按住才显示） |
| `meme-starred` | `{ "folder/name": true }` | 星标集合 |

所有读写包 try/catch，解析失败回退空对象/默认值。

### 4.2 应用私有目录（`getFilesDir()`，Capacitor `directory: 'Data'`）

```
files/meme/
├── index.json                 # 索引 { "default": ["01_xxx.jpg", ...], "share": [...], "import-2026-...": [...] }
├── persona.json               # 可选，覆盖内置 assets/persona.json
├── .manifest.json             # 上一版出厂清单（文件名数组），用于增量清理
├── default/                   # 出厂图（由 MainActivity 从 APK assets 复制）
├── share/                     # 系统分享进来的图（share_<毫秒>_<原名>）
├── import-YYYY-MM-DD-HH-mm/   # ZIP 导入的图
└── memeflow-config-<ts>.json  # 导出的配置备份
```

### 4.3 `index.json`

```json
{
  "default": ["01_000121f7.png", "01_00a1e1fb.jpg"],
  "share": ["share_1764467200000_abc.jpg"],
  "import-2026-10-17-12-30": ["foo.png", "bar.gif"]
}
```

前端会把每个 `folder + '/' + name` 拍平为 `memes` 数组；`weights/tags/usage/starred` 的 key 都使用这个完整路径。`default/` 里文件名与 `assets/` 出厂名一致（`NN_<hash8>.<ext>` 或纯 md5 命名）。

### 4.4 `persona.json`（构建产物，源 `assets/persona.json` 与 `web/assets/persona.json` 同步）

```json
{
  "version": 2,
  "fallback": false,
  "generatedAt": "2026-12-27T...",
  "source": { "parts": 240, "partsDone": 88, "total": 6946, "labeled": 3674, "kept": 1983, "unsure": 976, "dropped": 1691, "noDesc": 0, "noTags": 0, "noCategory": 0 },
  "stats": { "P1": 0, "P2": 0, "P3": 0, "P4": 0, "P5": 0 },
  "byCategory": { "P1": 640, "P2": 539, "P3": 493, "P4": 148, "P5": 163 },
  "bySymbol": { "regress": 1322, "neutral": 1770, "rift": 447, "softdef": 103, "negative": 32 },
  "items": {
    "01_0d3ebf5a.jpg": {
      "p": { "P1": 0.75, "P2": 0.2, "P3": 0.1, "P4": 0.05, "P5": 0.15 },
      "d": "捧杯热饮冲你温柔坏笑，想悄悄示好或者道晚安的时候发",
      "t": ["示好", "日常关心", "道晚安"],
      "c": "P1",
      "s": "regress"
    }
  },
  "hash": { "0d3ebf5a": "01_0d3ebf5a.jpg" }
}
```

- `p`：P1~P5 五维分（0~1）；`d` 描述（作为格子描述文本与搜索结果标签文本的来源）；`t` 标签（≤6 个，参与关键词搜索）；`c` 主分类；`s` 符号（regress/rift/softdef/neutral/negative，可缺省）。
- 当前规模：`items` 约 1983 条，文件约 443 KB。
- 前端只依赖 `items`、`hash`、`fallback` 三个字段。

### 4.5 配置文件（导出/导入）

```json
{
  "version": "1.0",
  "exportTime": "2026-12-27T12:00:00.000Z",
  "gridConfig": { "rows": 2, "cols": 3 },
  "weights": { "default/01_0d3ebf5a.jpg": 4 },
  "tags": { "default/01_0d3ebf5a.jpg": { "text": "晚安", "category": "P1", "tags": ["示好"], "src": "user" } },
  "usage": { "default/01_0d3ebf5a.jpg": { "count": 3, "lastUsed": 1764467200000 } },
  "starred": { "default/01_0d3ebf5a.jpg": true }
}
```

---

## 5. Android 原生层规格

`MainActivity` 继承 `com.getcapacitor.BridgeActivity`，只做四件事：出厂图同步、Lite APK 内嵌安装、接收分享、快捷方式。

### 5.1 清单与组件

- `applicationId` / namespace：`com.meme.random`；label `随机表情包`；`launchMode="singleTask"`；`configChanges` 覆盖旋转/键盘/屏幕尺寸/语言/uiMode/导航/密度等。
- Intent filter：
  - `MAIN` + `LAUNCHER`；
  - `ACTION_SEND` + `DEFAULT` + `image/*`；
  - `ACTION_SEND_MULTIPLE` + `DEFAULT` + `image/*`。
- `<meta-data android:name="android.app.shortcuts" android:resource="@xml/shortcuts"/>`，内容为一个 share-target：`targetClass="com.meme.random.MainActivity"`，`mimeType="image/*"`，`category="com.meme.random.category.SHARE_TARGET"`。
- `androidx.sharetarget.ChooserTargetServiceCompat` 服务（exported=true）。
- `FileProvider`：`authorities="${applicationId}.fileprovider"`，`file_paths.xml` 暴露 `external-path` 与 `cache-path` 根目录。
- 动态快捷方式：启动时用 `ShortcutManagerCompat.setDynamicShortcuts` 注册一个 id `meme_share_shortcut`、图标 `android.R.drawable.ic_menu_add`、categories `com.meme.random.category.SHARE_TARGET` 的快捷方式（短/长标签文案自定）。
- `onCreate`：`super.onCreate` → 开 WebView 调试 → 设 WebChromeClient 把 console 打到 logcat `WebView` → 建快捷方式 → 起后台线程执行 `syncAssetsToData()`、`installLiteApkIfNeeded()` → `handleShareIntent(getIntent())`。
- `onNewIntent`：`super` 后 `handleShareIntent(intent)`。

### 5.2 出厂图同步 `syncAssetsToData()`（后台线程）

数据源：APK 内 `assets/public/assets/memes.json`（JSON 字符串数组，出厂图片文件名清单；当前约 1988 张图 + 2 个 json）。

1. `migrateFolderNames()`：把旧中文目录迁成英文——`默认 → default`、`分享 → share`、`导入<后缀> → import-<后缀>`（只改名，不覆盖已存在的目标目录）。
2. 读 `memes.json` 全量文本（必须循环读到 EOF，**不能用 `available()`**，否则大文件截断），解析为数组，按出现顺序去重得到 `wanted`。
3. **Lite 判定**：尝试 `getAssets().open("public/assets/" + wanted.get(0))`，打不开说明当前是 Lite 包（无图）→ 直接返回，不做同步。
4. 指纹 `hash = md5(memesJson文本 + "#" + wanted.size())`；与 `SharedPreferences("MemeFlowPrefs").getString("assets_hash_v3", "")` 比较：相同且 `index.json` 存在 → 直接返回（零开销）。
5. **增量清理**：读 `files/meme/.manifest.json`（上一版出厂清单），删除 `default/` 里「旧清单有、新清单没有」的文件；`.manifest.json` 不存在或解析失败则不删。用户自己放进 `default/` 的图不在任何清单里，永不误删。
6. **补齐复制**：对 `wanted` 每张：`default/<name>` 已存在 → 记 existed；否则从 `assets/public/assets/<name>` 16 KB 缓冲流式复制到 `files/meme/default/<name>`，记 copied / failed；成功的进 `okFiles`。
7. **合并 index**：读取旧 `index.json`，保留除 `default` 外的所有文件夹；`default` 重建为 `okFiles`（保持出厂顺序）∪ `default/` 目录下其他图片文件，整体 `Collections.sort` 字典序；写回 `index.json`（UTF-8）。
8. 写 `.manifest.json` = 本次 `wanted` 数组。
9. 存 `assets_hash_v3 = hash`、`assets_copied = true`。
10. 若 `copied > 0`：在主线程 `getBridge().getWebView().reload()`，让前端拿完整索引重渲染（解决首装时前端先读到空库/半成品索引）。
11. 全程 try/catch 记日志，tag `MemeFlow`。

### 5.3 Lite APK 内嵌升级 `installLiteApkIfNeeded()`（后台线程）

设计目的：Full 包带图体积大（约 126~198 MB），Lite 包只有约 4.4 MB（同一套代码、不带图、不内嵌 lite）。Full 包里内嵌一个 Lite APK（`assets/lite/app-lite.apk`），首次启动 Full 后自动提示安装 Lite 覆盖它，从而「瘦身」，图库已在 `files/meme/` 不受影响。

1. 尝试打开 `assets/lite/app-lite.apk`；不存在（当前已是 Lite）→ 返回。
2. 提取到 `getCacheDir()/lite/app-lite.apk`。
3. 用 `PackageManager.getPackageArchiveInfo` 读内嵌包 versionCode，与自身比较；`liteCode <= selfCode` → 跳过（避免系统报「已安装更高版本」）。
4. 主线程：`FileProvider.getUriForFile(..., getPackageName() + ".fileprovider", liteApkFile)` → `Intent(ACTION_VIEW)`，`setDataAndType(uri, "application/vnd.android.package-archive")`，加 `FLAG_GRANT_READ_URI_PERMISSION | FLAG_ACTIVITY_NEW_TASK` → `startActivity`。
5. 每次启动都会检查，直到用户装上 Lite（Lite 包里没有 `assets/lite/`，之后不再触发）。

**版本号配合规则**（`build-lite.js`）：Lite 的 `versionCode = Full + 1`（如 Full 20560 → Lite 20561），这样「Full 装完 → Lite 能覆盖」，下一版 Full（+100）又能覆盖回来。

### 5.4 接收系统分享 `handleShareIntent(Intent)`

1. 仅处理 `type != null && type.startsWith("image/")`。
2. `ACTION_SEND`：取 `EXTRA_STREAM` 单 Uri；`ACTION_SEND_MULTIPLE`：取 `EXTRA_STREAM` 列表逐个处理。
3. 保存目录 `files/meme/share/`；文件名 `share_<System.currentTimeMillis()>_<原文件名>`；原文件名通过 `MediaStore.Images.Media.DISPLAY_NAME` 查询，查不到从 Uri 路径取扩展名（兜底 `image.jpg`）；重名加 `_1`、`_2` 后缀；流式复制 8 KB 缓冲。
4. 成功 `count > 0`：主线程 `webView.evaluateJavascript("if(typeof onShareReceived === 'function') { onShareReceived('share'); }", null)`。

### 5.5 图片读取与分享的 Capacitor 侧约定

- 读图：`Filesystem.readFile({ path: 'meme/' + 'folder/name', directory: 'Data' })` → base64；拼 `data:image/<ext>;base64,<data>`（ext 为原扩展名，如 `jpg`/`gif`）。
- 分享：写 `Cache/meme_<ts>.<ext>`（data 直接传 base64），`Share.share({ title, url: writeResult.uri })`。
- 写索引/配置：`Filesystem.writeFile({ path: 'meme/...', data: ..., directory: 'Data', recursive: true, encoding: 'utf8' })`。

---

## 6. 素材与标注流水线（理解数据来源即可，复刻可整体略过）

复刻 App 不需要重跑这条线，但需要知道图库怎么来的，以及 `persona.json` 的字段语义。

- `Emoji/partA001 … partZ…` 共 240 个分区，每区一批图（命名 `NN_<md5前8位>.<ext>`）+ `_meta.json` + `labels.json`。
- `labels.json` 结构：`{ part, batch, task, status: 'done', finished_at, items: [{ file, desc, category, tags[], symbol, intensity, mood, personas{P1..P5}, negatives[], confidence, verdict: 'keep'|'unsure'|'drop' }] }`。
- 台账：`Emoji/INDEX.csv`（`part,seq,file,md5,ext,w,h,bytes,source,pack,month,batch,src_path`）与 `Emoji/REJECTED.csv`（墓碑清单，防被否决的图重新流入）。
- 脚本（仓库根目录）：
  - `import_emoji.js`：从源目录导入，三道闸（INDEX 去重 / REJECTED 拦截 / 同名冲突）；
  - `append_to_part.js`：追加到新分区或补满旧分区；
  - `merge_emoji.js`：Emoji 并入 `assets/`，按 md5 去重，重建 `web/assets/memes.json`；
  - `reject_and_tombstone.js`：把 `verdict=drop` 移出分区并登记墓碑；
  - `absorb_to_emoji.js`、`audit_md5.js`、`build_persona.js`（汇总 labels → `assets/persona.json` + `web/assets/persona.json`，带健康检查与原子写）；
  - `select_curated.js`：`cap sync` 后把 `android/.../public/assets/` 裁成 `verdict ∈ {keep, unsure}` 的精选集并重写 `memes.json`；
  - 标注画廊：`gallery.html` + `gallery_server.js` + `标注画廊.bat`（本地 8901 端口）。
- 当前数字（快照）：`assets/` 6869 张 / 约 855 MB；已标注 3674，进候选池 1983，drop 1691；APK 内精选约 1988 张。

---

## 7. 构建与发布

### 7.1 构建命令

```bash
npm install
npm run prepare:web          # node build-web.js：扫 assets/ → web/assets/memes.json（全量索引）
node build_persona.js        # Emoji/part*/labels.json → assets/persona.json + web/assets/persona.json
npx cap sync android         # 把 web/ 同步到 android/app/src/main/assets/public/
node select_curated.js       # 裁剪 android 内图片为 keep/unsure 并重写 memes.json（--dry 可预览）
node build-lite.js           # 移走图片 → 改 versionCode=Full+1 → 编 Lite APK → 嵌入 assets/lite/ → 恢复
cd android && ./gradlew.bat assembleDebug   # 编 Full APK（含内嵌 Lite）
```

`python build_all.py` 封装了以上流程：
- `full`：`-qq-vv-awa/` 复制到 `assets/` → `prepare:web` + `cap sync` → `build-lite.js` → 编 Full APK → 编 Windows EXE（EXE 已废弃，可忽略）；
- `lite`：清空 `assets/` → sync → 编 Lite APK；
- `apk`：快速编 Full（不重新编 Lite）。

产物复制到 `release/`：`meme-random-full-v<ver>.apk`、`meme-random-lite-v<ver>.apk`（历史文件命名还有 `meme-random-v<ver>.apk`）。`build_all.py` 里 `JAVA_HOME` 写死本机路径，换机器需改；`ANDROID_SDK_ROOT` 取 `%LOCALAPPDATA%\Android\Sdk`。

### 7.2 发布物

| 包 | 大小（参考） | 内容 |
|---|---|---|
| Full APK | 125~198 MB | 前端 + 约 1988 张出厂图 + 内嵌 `app-lite.apk` |
| Lite APK | 约 4.4 MB | 前端 + `memes.json`/`persona.json`，无图；`versionCode = Full + 1` |

---

## 8. 复刻验收清单（功能向）

**核心玩法**
- [ ] 点格子 → 系统分享面板出现该图片；返回后该格权重 +1；杀进程重开权重仍在。
- [ ] 长按格子 500 ms → 进入标签编辑；保存后该格描述更新、搜索能搜到；星标即时保存。
- [ ] 刷新单击换一页；长按刷新 500 ms 回上一页；历史最多 10 页；回到中间后单击刷新 = 前进；历史位置可见。
- [ ] 多格（>3 格）无筛选时第 0 格纯随机、其余加权；同一屏内尽量不重复（最多重抽 10 次）。
- [ ] 权重与描述默认按住格子才显示；设置里开「常显」后一直显示，关闭恢复。

**搜索与筛选**
- [ ] 标签搜索按 `text` 与 AI `tags` 子串匹配；星标筛选可单独列出全部星标；点结果替换第 0 格。
- [ ] 分类筛选：5 个分类按标签库过滤，池空时提示且不切换；少于 6 张时提示数量。
- [ ] 排序：顺序浏览 / 最多使用 / 最近使用三种分页翻页，越界回第一页。
- [ ] 筛选/排序状态在界面可见，并可一键清除回到全部；重启后回默认全部。

**设置与数据**
- [ ] 改行列（1~6 × 1~4）保存后立即按新网格重绘；取消不保存。
- [ ] 导入 ZIP 后新图出现在随机池，文件夹名 `import-YYYY-MM-DD-HH-mm`。
- [ ] 导出配置生成 JSON（含 gridConfig/weights/tags/usage/starred）；导入后覆盖网格、合并其余项；无效文件被拒绝。
- [ ] 重新生成索引报告最终张数与去重数量。
- [ ] `files/meme/index.json` 为 `{ folder: [文件名] }`，key 与 `weights/tags/usage/starred` 的 `folder/name` 对应。
- [ ] `meme-tags` 记录含 `text/category/tags/src`；用户保存过的 `src='user'`，重新合并 AI 标签不覆盖。
- [ ] 首装后约 1 秒内完成出厂图复制并自动刷新一次，不出现「一张图都没有」。

**系统集成**
- [ ] 从相册/其他 App 分享图片到本 App（单张/多张）→ 图片落入 `meme/share/`，App 提示并刷新，新图可被抽到。
- [ ] share-target 快捷方式可用（系统分享面板/桌面快捷入口）。
- [ ] Full 包首次启动后弹出内嵌 Lite 安装界面；装上 Lite 后不再弹；Lite 启动后能读到 Full 复制好的图。
- [ ] 出厂图更新（换新版 APK 覆盖安装）后新增图补齐、旧出厂图清理、用户导入的图不丢。

---

## 9. 明确不做 / 已知取舍

- 桌面 Electron 端（`main.js`、根目录 `index.html`、`build:win`）已停止维护，复刻不涉及。
- iOS 无实现。
- 无云同步、无账号、无网络请求（`INTERNET` 权限只为 WebView 本地服务与潜在安装器需要）。
- GIF 原样播放，不需要专门的播放控制。
- 无单元测试 / E2E；无 CI。
- 筛选/排序状态不持久化；搜索只搜标签文本与 AI 标签。
- 旧文档的「快乐/悲伤/震惊/社交」四分类已被 P1~P5 人格分类取代，逻辑以 3.15 为准。
- 旧文档的「长按空格自动刷新 / 按 S 搜索」是桌面端快捷键，安卓端没有。
- 根目录的 `main.js` 桌面端行为（左键复制剪贴板、右键编辑标签）与安卓端不同，复刻安卓时忽略。

---

## 附录 A 源文件地图（复刻时对照）

| 路径 | 作用 |
|---|---|
| `web/index.html` | 原前端源码：全部界面、样式与逻辑（与 `android/app/src/main/assets/public/index.html` 字节一致） |
| `web/jszip.min.js` | ZIP 解压库 |
| `web/assets/memes.json` | 全量图名索引（浏览器调试兜底） |
| `web/assets/persona.json` | 人格标注（构建产物） |
| `android/app/src/main/java/com/meme/random/MainActivity.java` | 全部原生逻辑（同步、Lite 安装、分享接收、快捷方式） |
| `android/app/src/main/AndroidManifest.xml` | 组件、intent-filter、权限 |
| `android/app/src/main/res/xml/shortcuts.xml` | share-target 快捷方式定义 |
| `android/app/src/main/res/xml/file_paths.xml` | FileProvider 路径 |
| `android/app/src/main/res/values/strings.xml` | `app_name = 随机表情包` |
| `android/app/build.gradle` | 包名、versionCode/Name、依赖 |
| `android/variables.gradle` | minSdk 24 / compileSdk 36 / targetSdk 36 |
| `capacitor.config.json` | `appId com.meme.random`、`appName 随机表情包`、`webDir web`、`androidScheme https` |
| `build-web.js` | 生成 `web/assets/memes.json` |
| `build_persona.js` | 汇总标注生成 `persona.json` |
| `select_curated.js` | 裁剪 APK 内精选图 |
| `build-lite.js` | 构建并嵌入 Lite APK |
| `build_all.py` | 一键构建脚本 |
| `Emoji/`、`-qq-vv-awa/`、`assets/` | 素材与标注工作区 |
| `index.html`、`main.js` | 旧桌面端（忽略） |

## 附录 B 关键常量速查

| 常量 | 值 |
|---|---|
| 长按格子 / 长按刷新 时长 | `500 ms` |
| 历史页数上限 | `10` |
| 同屏去重重抽次数 | `10` |
| 纯随机首格条件 | 格数 `> 3` 且无筛选 |
| 行 / 列范围 | `1~6` / `1~4` |
| 常显描述默认 | 关（按住格子才显示权重与描述） |
| 图片缓存上限 | `200` 张（超限整体清空） |
| 预加载 | 启动/设置/导入后 500 ms 触发；一次 `20` 页；队列 `≤10` 补 `10`；取页后 100 ms 检查 |
| 启动读索引重试 | `20` 次 × `500 ms`（最长 10 秒） |
| 图片格式 | `jpg / jpeg / png / gif / webp` |
| 出厂文件夹名 | `default` / `share` / `import-YYYY-MM-DD-HH-mm` |
| Lite versionCode | `Full + 1` |
| 分享缓存文件名 | `Cache/meme_<毫秒>.<ext>` |
| 分享接收文件名 | `meme/share/share_<毫秒>_<原名>`（重名加 `_N`） |
| 导出配置文件名 | `meme/memeflow-config-<毫秒>.json` |
| 人格分类 | P1 限量热情者 / P2 少年音点火者 / P3 过载透明者 / P4 温柔锋刃 / P5 浪漫纵火者 |
