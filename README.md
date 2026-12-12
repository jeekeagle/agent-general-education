# 《面向经管专业的智能体通识》官方网站

作者：**王益国**（中国海洋大学管理学院）

一本书的专属站点。设计母题取自第一章标题——**「管理的坐标」**，全站以一套坐标系贯穿：三次能力外化是同一条轴上的三个点，轴顶一条橙色虚线标出「责任边界：必须由人承担」。

- 线上地址：https://jeekeagle.github.io/agent-general-education/
- 全书脉络：https://jeekeagle.github.io/agent-general-education/book.html
- 课程资源：https://jeekeagle.github.io/agent-general-education/resources.html
- 从引言读起：https://jeekeagle.github.io/agent-general-education/preface.html
- 第一章全文：https://jeekeagle.github.io/agent-general-education/chapter-01.html

## 文件结构

```
index.html            首页：门面（书名 + 一句主张 + 书封 + 铁律 + 十二章清单 + 资源预告 + 作者）
book.html             全书脉络：坐标图 / 五步分工 / 商业证据 / 四象限
resources.html        课程资源：课件 / 案例 / 作业 / 平台（接口页）
read.html             全书阅读页：十三章全稿一页到底，左侧可展开的章节目录树（约 13.5 万字）
preface.html          旧地址跳转桩 → read.html#p-preface
guide.html            旧地址跳转桩 → read.html#p-guide
chapter-01..12.html   旧地址跳转桩 → read.html#p-chapter-NN
build.py              书稿构建脚本：Markdown → read.html + 14 个跳转桩
assets/reader.js      阅读页脚本：目录树展开 / 滚动同步 / 进度条 / 插图放大
assets/fig/*.svg      前三章配图，15 张 16:9 矢量图（1280×720）
assets/system.css     设计系统（变量、字体、顶栏、通用组件、阅读页版式、插图）
assets/site.css       三种新页面的专属版式（首页 / 全书 / 资源），不含设计系统
assets/favicon.svg    Logo 图标
direction-approved.md 设计方向决策记录
```

**`read.html` 与 14 个跳转桩全部由 `build.py` 生成，不要手改。** 手改会在下次构建时被覆盖。

**分工原则**：`system.css` 只管设计系统与阅读页，`site.css` 只管首页/全书/资源三种版式。改版式时按此边界改，阅读页不必回归测试。

## 首页为什么这么短

旧版首页把全部论点与商业数据一次摊开（坐标图、五步分工、沃尔玛数据、四象限），读起来像产品落地页，而不像一本书的门口。现在首页只做一件事：**让人想翻开**。

| 首页保留 | 迁往何处 / 理由 |
|---|---|
| 书名 + 一句主张 + 书封 | — |
| 一句铁律（引文带） | 独占一屏留白，给视线一个停靠点 |
| 十二章清单 + 开卷两篇 | 书的厚度感，单列长列表而非两列 |
| 课程资源预告 | 接口位，四类资源标「筹备中」 |
| 作者（王益国 / 中国海洋大学管理学院） | — |
| ~~坐标图、五步分工、商业证据、四象限~~ | → `book.html`「全书脉络」 |

## 课程资源的接口怎么用

`resources.html` 按「真会有内容」的版式搭好，后续开放某项资源时**只需填链接与状态，不必重排版面**：

1. 四张卡固定对应：课件 / 案例与材料 / 作业与项目 / 上课平台；
2. 每张卡里有 `.res-list`（预告将来有哪些内容）与 `.res-foot`（状态位）；
3. 资源就绪时，把 `.res-tag` 的「筹备中」改成 `<a class="res-link" href="...">下载 / 访问</a>`，并给卡片加 `class="res-card ready"`；
4. 首页 `#resources` 的四栏同步改 `.up-state` 文案即可。

新增一类资源时，复制一张 `.res-card` 并调整 `.res-grid` 的列数。

阅读模式的两栏骨架参考自 `jeekeagle/zero-perspective-book` 的 `.bk-book` / `.bk-toc`，按本书设计语言重做（类名统一 `rd-*`），并补上参考实现没有的章内小节锚点与滚动高亮。

## 书稿怎么更新

书稿与配图的源文件都在 `C:/Users/Lenovo/Downloads`（`引言.md`、`编写说明与阅读指南.md`、`1 (1).md` … `12.md`，配图 `fig1-1.svg` … `fig3-5.svg`）。改完源稿后：

```bash
cd agent-book-site
python build.py          # 重新生成 read.html 与 14 个跳转桩
```

`build.py` 里有两张表决定产出：

**`BOOK`** —— 顺序即阅读顺序。每项含源文件名、`slug`、侧栏编号、篇名、侧栏短名。加一章就在这里加一行，侧栏目录树、锚点前缀、篇序会一起更新。

**`FIG`** —— 图挂在哪。两种锚点：

| 写法 | 含义 |
|---|---|
| `("sec", "s-112", "fig1-1.svg", "图题")` | 插在该小节最后一个块之后（下一个同级标题之前） |
| `("para", "见表 1-1", "fig1-1.svg", "图题")` | 插在含该文本片段的段落之后 |

同一小节要放两张图时（第一章 1.1.2 就是），用 `para` 精确到段，否则两张会挤在一起。

**解析器覆盖的 Markdown 子集**：标题 `#`–`####`、段落、有序/无序列表（**支持任意层嵌套**，书稿练习里出现过 `* → 1. → *` 三层）、表格、`**粗体**`、`*斜体*`、`` `代码` ``、`[文字](链接)`。

**四个自动识别的特殊块**，靠标题文字匹配，不靠标记：

| 源稿标题 | 产出 |
|---|---|
| `### 本章学习目标` | `.doc-note` 框 + 有序列表 |
| `### 本章核心概念` | 按「；」切成 `.concepts` 胶囊 |
| `## 配套在线实践练习（EXP-0N）` | `.doc-note` 框，`EXP-0N` 进小标签 |
| `### 参考文献` 下连续的 `[n] …` 段落 | 合并成一个 `.refs` 悬挂缩进列表 |

**锚点命名**：`1.1.1` → `s-111`；`开篇导引` → `s-intro`；`本章小结` → `s-sum`；`参考文献` → `s-ref-l`（其余见 `FIXED_ID`）。**输出时统一加篇目前缀**——`chapter-01-s-111`、`preface-s-full`——因为全书画在一页，各篇自带的 `s-intro` / `s-sum` 会撞 id。`FIG` 表里仍写不带前缀的短锚点，前缀在渲染时补。

**侧栏条目**：节取「编号 + 冒号前标题」，超 20 字截断；小节超 17 字截断。编号单独成一列（`1.2.3` 与标题分开排），标题里不再重复编号。

**插图版式**：图是 1280×720 整版图，正文栏 706px 装不住它按 1280 设计的字号。桌面端让 `.fig` 向两侧各破 48px（到 796px，左侧栏间 56px gap 兜得住），窄屏回落满栏；图下一条「点击放大」，点开进 `.figbox` 按视口铺满——矢量图放到整屏仍然锐利。

## 设计系统

| 项目 | 规格 |
|---|---|
| 底色 | `#FFFFFF` 纯白；区块底 `#F7F7F5` |
| 正文墨色 | `#17191D` / 次级 `#3D4149` / 弱 `#6B7079` / 极弱 `#969BA4` |
| 唯一强调色 | 赭橙 `#C2410C`（全站只用于强调与状态，不做装饰） |
| 全站字体 | **霞鹜文楷 LXGW WenKai**（SIL OFL 1.1），中英文同一字体 |
| 字重 | 仅 400 / 700 两档实录字重，标题与强调一律用 700 |
| 字号 | 正文 17.5px / 行高 2.05；标题按 `clamp()` 自适应 |

**Logo**：L 形双轴（坐标系）+ 三个渐次上升的点，第三个点亮赭橙并带光环——语义即三次能力外化，第三点代表当下。纯 SVG，可任意缩放。

### 字体：为什么只有 400 和 700

霞鹜文楷的实录字重只有 Regular 与 Medium。若写 `font-weight:900`，浏览器会对楷体做**合成加粗**，把起笔收笔的笔锋填平，字形反而退回黑体观感——这是全站字体统一后最容易踩的坑。所有标题层级改由字号和字距体现，不再靠字重堆叠。

### 三个字体变量与「等宽」的真相

| 变量 | 第一顺位 | 用途 |
|---|---|---|
| `--sans` | 霞鹜文楷 | 标题、界面文字 |
| `--serif` | 霞鹜文楷 | 正文长段 |
| `--mono` | 霞鹜文楷 | **技术微文本**（编号、标签、字数统计），不是等宽 |
| `--code` | `ui-monospace` 系统栈 | 仅键帽这类纯拉丁小元件，真等宽 |

`--mono` 的第一项也是霞鹜文楷，但它承载的内容本来就不需要等宽，因为**楷体的字宽规律是**：

| 字符类 | 字宽 (upm=1000) | 结果 |
|---|---|---|
| 汉字 | 统一 1000 | 全角，天然对齐 |
| 数字 0–9 | 统一 **600** | 等宽数字，`01` 与 `10` 同为 1200，编号列对齐完好 |
| 拉丁字母 | A=690 / I=304 / M=855 | **不等宽**，只有这类位置需要 `--code` |

所以别看到 `var(--mono)` 就以为退化——中文标签（读者/机器/本章学习目标）与 `01–10` 编号在楷体下依然整齐。真正要处理的是纯拉丁位置，以及**为黑体设计的字距**：楷体笔画曲、拉丁字母带书写斜势，`-.045em` 会把 40px 的 `6`/`8` 挤到相触，`.06em` 会让 10.5px 的英文长串散成一片。四处字距因此单独调过，见 `system.css` 中的注释。

### 字体文件（自托管）

`assets/fonts/` 下是两个子集化后的 WOFF2：

| 文件 | 内容 | 体积 |
|---|---|---|
| `wenkai-regular.woff2` | 400 字重 | ≈1.5 MB |
| `wenkai-bold.woff2` | 700 字重 | ≈1.6 MB |

子集按「站点用字 + GB2312 全部 6763 个简体常用字」裁切，覆盖后续章节写作，缺字自动回落到系统楷体/宋体。原始分片版共 194 个文件、8.8 MB，子集化后降到 3.1 MB。

**重新生成子集**（例如新增大量生僻字后）：

```bash
# 需要 fonttools 与 brotli
python -m pip install fonttools brotli
# 取官方完整字体
# https://github.com/lxgw/LxgwWenKai/releases → LXGWWenKai-Regular.ttf / -Medium.ttf
pyftsubset LXGWWenKai-Regular.ttf --text-file=chars.txt \
  --flavor=woff2 --output-file=assets/fonts/wenkai-regular.woff2
```

两个页面都加了 `<link rel="preload">` 预载 regular，`font-display:swap` 保证加载期间不白屏。

## 页面形态

**首页 `index.html`**：门面。四段——首屏（书名 + 一句主张 + 书封）/ 铁律引文 / 开卷两篇 + 十二章清单 / 资源预告 + 作者。

**全书脉络 `book.html`**：承接论证内容。页头（面包屑 + 标题 + 页内跳转）、坐标图、五步分工、商业证据（深色）、四象限、全稿入口。

**课程资源 `resources.html`**：接口页。页头 + 整理说明条 + 2×2 资源卡（`.res-grid`）。

**阅读页 `read.html`**：全书一页到底，左侧是可展开的目录树，两栏。

| 区域 | 类名 | 行为 |
|---|---|---|
| 顶栏 | `.rd-top` | 书标 + 全书阅读进度线 + 当前篇名；窄屏出现「目录」按钮 |
| 左栏 | `.rd-side` | 粘顶常驻，独立滚动；目录树 + 快捷键提示 |
| 目录树 | `.sb` / `.sb-part` | 十四篇各一行，带箭头；点开只展开这一篇（节 `.sb-sub` → 小节 `.sb-sub2`）。手风琴式，当前篇由脚本自动展开，其余收起 |
| 章名行 | `.sb-hd` | `编号 + 短名 + 箭头`；当前篇 `.on` 加赭橙底、编号转赭橙、箭头 `-90°` 旋转成朝下 |
| 正文 | `.rd-main` | 706px；每篇一个 `<article class="part" id="p-<slug>">` |
| 篇首 | `.part-hd` | 赭橙短发线 + 篇名小标 + 大标题 + 字数时长；上一篇之后有一条通栏细线切章 |
| 篇末 | `.part-end` | 细线夹一行「第 N 章　完」 |
| 插图 | `.fig` | 桌面端向两侧各破 48px（802px 宽，距侧栏 8px）；点击进 `.figbox` 按视口铺满 |
| 抽屉遮罩 | `.rd-scrim` | ≤1024px 时启用，点遮罩 / Esc / 点小节均收起 |

键盘：`J` 下一节、`K` 上一节、`Esc` 收起目录；插图可 Tab 聚焦后回车放大。

**为什么是一页而不是十四章**：分页时侧栏只能显示当前章的小节，读到哪里要重新找位置，章与章之间也得整页重载。合成一页后目录树是完整的，点章展开、点小节直接滚过去，浏览器 Ctrl+F 能搜全书，打印也天然是整本。

**站点导航固定为四项**：首页 / 全书 / 课程资源 / 开始阅读。新增页面时同步改四个页面的 `.nav` 与页脚 `.foot-meta`，否则会出现断链。

## 如何更新

**改书稿**：改 `Downloads` 里的 Markdown，跑 `python build.py`，再提交推送。构建规则见「书稿怎么更新」。

**改首页 / 全书 / 资源页**：这三页是手写的，直接编辑文件（它们不由 `build.py` 生成）。

**推送即上线**：`git add -A && git commit -m "..." && git push`，GitHub Pages 自动构建。

## 本地预览

```bash
python -m http.server 8000
```

访问 http://localhost:8000 。

## 排版验证的九个坑

**1. 别用截图判断滚动位置**
URL 里带 `#片段` 直接截图会得到一张纯白图——不是 sticky 不重绘，任何高度的页面都一样（已用最小用例复现）。绕法是写个外层探针页，把目标页塞进同源 iframe，由外层算好位置再 `contentWindow.scrollTo`。
另外 `html{scroll-behavior:smooth}` 在 `--virtual-time-budget` 下动画不推进，外层 `scrollTo` 会停在半路（只滚了 90px），探针里要先把 `documentElement.style.scrollBehavior` 临时改成 `auto`。

**2. `scroll-behavior` 会污染 `behavior:'auto'`**
`html` 上设了 `smooth` 后，`scrollTo({behavior:'auto'})` 依然是平滑滚动，而首屏的平滑会被浏览器丢弃。带锚点直达必须先临时把 `documentElement.style.scrollBehavior` 置为 `auto`。

**3. 目录常驻的三个前提**（改布局时务必守住，缺一条目录就会滚走）

- `html` 与 `body` 上**都不能有** `overflow-x: hidden`：它会让该元素成为滚动容器，`position: sticky` 当场失效。防横向溢出要靠具体区块的 `min-width: 0`，实测各档宽度本来就无溢出。
- 侧栏高度预算必须扣掉**顶栏 62px + 页脚约 104px**：`max-height: calc(100dvh - 62px - 104px)`。sticky 元素的底边不能越过容器底边，而容器底边正是页脚顶边；预算超了，滚到页面末尾时浏览器会把整栏上推，目录标题就被顶出屏幕。
- 给 `.rd-side` 明写 `width` 与 `flex: 0 0 264px`，否则 flex 下会被正文挤扁。

**4. 缩略图会骗人，字形要像素级验证**
楷体在小字号缩略图里很像黑体。判断字体是否真生效：把同一句话分别用 `var(--serif)`、直接指定字体、雅黑、宋体渲染，再做像素差比对。实测 serif 变量与直接指定差 6.6%（同一字体），与雅黑差 26.1%、与宋体差 18.4%，即可确认楷体已生效。

**5. headless 的三个硬性约束**（都踩过）

- 量 iframe 内部布局时，必须加 `--allow-file-access-from-files`，否则 `contentDocument` 为 `null`，报 `Cannot read properties of null`。
- `--screenshot` 要写**绝对路径**（如 `%TEMP%`），写相对路径会 `拒绝访问 (0x5)`。
- 截图 URL 必须补全 `file:///` 绝对 URI，只写文件名会 `ERR_NAME_NOT_RESOLVED`。

**6. 线上验证：`curl` 验内容，截图必加 `--no-proxy-server`**

`curl` 比对字节数与关键规则是否出现，最快：

```bash
curl -s https://jeekeagle.github.io/agent-general-education/assets/system.css \
  | grep -c -- '--code:ui-monospace'
```

要截图看真实渲染，headless Chrome 必须加 **`--no-proxy-server`**。Chrome 默认继承环境的 `http_proxy`，走沙箱代理连 `github.io` 会被拖到 4 分钟以上且不落盘；加了这个 flag 后同一张 1400×3200 截图 8 秒完成。本地 `file:///` 不受影响。

**7. `grep` 抓探针输出会命中脚本源码**
`grep -o 'RESULT ...'` 会连页面里的 JS 源码字符串一起抓出来，看着像真实结果。正确做法：`--dump-dom` 落文件，再用正则取 `<pre>` 或 `<div id="rep">` 的内容。

**8. headless 的窗口宽度有下限，不能直接验窄屏**
`--window-size=390` 时 `window.innerWidth` 实际返回 **512**，截图却按 390 裁切 —— 看起来像"右侧文字被切掉"，其实是裁切假象，页面并没有溢出。窄屏验证要用 iframe 模拟：

```html
<iframe src="index.html" style="width:390px;height:3000px;border:0"></iframe>
```

再用 `--window-size=390,3000` 截。判断是否真溢出，看这两个数是否相等：`documentElement.scrollWidth` 与 `clientWidth`。

**9. 提交已完成但 `git push` 全网络失败时的兜底**
`github.com:443` 被阻断时（`api.github.com` 仍通），可用 Git Data API 重建提交并移动 ref：
blob → tree（`base_tree` + 变更项）→ commit（沿用原 author/committer 时间与 message）→ `PATCH /git/refs/heads/main`。
只要元数据完全一致，算出的 **SHA 与原提交逐位相同**，本地与远端不会分叉。脚本思路见 `.workbuddy/memory` 当日记录。

