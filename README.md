# 《面向经管专业的智能体通识》官方网站

作者：**王益国**（中国海洋大学管理学院）

一本书的专属站点。设计母题取自第一章标题——**「管理的坐标」**，全站以一套坐标系贯穿：三次能力外化是同一条轴上的三个点，轴顶一条橙色虚线标出「责任边界：必须由人承担」。

- 线上地址：https://jeekeagle.github.io/agent-general-education/
- 全书脉络：https://jeekeagle.github.io/agent-general-education/book.html
- 课程资源：https://jeekeagle.github.io/agent-general-education/resources.html
- 第一章全文：https://jeekeagle.github.io/agent-general-education/chapter-01.html

## 文件结构

```
index.html            首页：门面（书名 + 一句主张 + 书封 + 铁律 + 十章清单 + 资源预告 + 作者）
book.html             全书脉络：坐标图 / 五步分工 / 商业证据 / 四象限
resources.html         课程资源：课件 / 案例 / 作业 / 平台（接口页，当前为筹备中）
chapter-01.html       第一章阅读页（左侧小节目录 + 右侧正文；全文约 1.2 万字，含三表、参考文献、思考题、实践练习）
assets/system.css     设计系统（变量、字体、顶栏、通用组件、阅读页版式）
assets/site.css       三种新页面的专属版式（首页 / 全书 / 资源），不含设计系统
assets/favicon.svg    Logo 图标
direction-approved.md 设计方向决策记录
```

**分工原则**：`system.css` 只管设计系统与阅读页，`site.css` 只管首页/全书/资源三种版式。改版式时按此边界改，阅读页不必回归测试。

## 首页为什么这么短

旧版首页把全部论点与商业数据一次摊开（坐标图、五步分工、沃尔玛数据、四象限），读起来像产品落地页，而不像一本书的门口。现在首页只做一件事：**让人想翻开**。

| 首页保留 | 迁往何处 / 理由 |
|---|---|
| 书名 + 一句主张 + 书封 | — |
| 一句铁律（引文带） | 独占一屏留白，给视线一个停靠点 |
| 十章清单 | 书的厚度感，单列长列表而非两列 |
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

**首页 `index.html`**：门面。四段——首屏（书名 + 一句主张 + 书封）/ 铁律引文 / 十章清单 / 资源预告 + 作者。

**全书脉络 `book.html`**：承接论证内容。页头（面包屑 + 标题 + 页内跳转）、坐标图、五步分工、商业证据（深色）、四象限、样章入口。

**课程资源 `resources.html`**：接口页。页头 + 筹备说明条 + 2×2 资源卡（`.res-grid`）+ 使用说明。

**阅读页 `chapter-01.html`**：书稿阅读模式，两栏。

| 区域 | 类名 | 行为 |
|---|---|---|
| 顶栏 | `.rd-top` | 书标 + 阅读进度线 + 章节状态；窄屏出现「目录」按钮 |
| 左栏 | `.rd-side` | 粘顶常驻，独立滚动；三段：本章小节 → 全书十章 → 快捷键 |
| 小节清单 | `.rd-out` | 18 个锚点，h2 / h3 两级缩进（`.lv3`）；滚动自动高亮当前节 |
| 全书十章 | `.rd-chap` | 位置参照；已成稿用 `<a class="rd-chap-i on">`，未写用 `<span class="rd-chap-i off">` |
| 正文 | `.rd-main` | 706px；顶栏偏移 78px，标题用 `scroll-margin-top:84px` |
| 抽屉遮罩 | `.rd-scrim` | ≤1024px 时启用，点遮罩 / Esc / 点小节均收起 |

键盘：`J` 下一节、`K` 上一节、`Esc` 收起目录。

**站点导航固定为四项**：首页 / 全书 / 课程资源 / 读第一章。新增页面时同步改四个页面的 `.nav` 与页脚 `.foot-meta`，否则会出现断链。

## 如何更新

**改首页目录**：编辑 `index.html` 的 `.toc` 区块，每项含 `.toc-n`（编号）/ `.toc-t`（标题）/ `.toc-s`（状态）。已成稿的章加 class `on` 并用 `<a>` 包起来。

**新增一章**（五步，缺一步左栏就会错）：

1. 复制 `chapter-01.html` 为 `chapter-0N.html`；
2. 改 `.doc-head` 里的标题、字数、阅读时长，以及 `<title>` 和顶栏 `.rd-state`、面包屑 `.rd-crumb`；
3. **给每个 `h2` / `h3` 加锚点 id**（如 `<h2 id="s-21">`），id 全局唯一；
4. **重写左栏 `.rd-out` 清单**——每个 `<a href="#s-21">` 对应第 3 步的 id，h3 项加 `<li class="lv3">`。这一步漏了，左栏会是空的；
5. 把 `.rd-chap` 里对应那一章的 `<span class="rd-chap-i off">` 换成 `<a class="rd-chap-i on" href="chapter-0N.html">`，并把上一章的 `on` 改回 `off`（同时更新首页 `.toc`）。

> 锚点 id 命名沿用 `s-<章>-<节>` 的短写法即可（`s-11`、`s-123`），只要页内不重复。

**推送即上线**：`git add -A && git commit -m "..." && git push`，GitHub Pages 自动构建。

## 本地预览

```bash
python -m http.server 8000
```

访问 http://localhost:8000 。

## 排版验证的九个坑

**1. 别用截图判断滚动位置**
headless 里滚动后截图会全白（sticky 元素不重绘）。改用注入脚本 + `--dump-dom` 读 `window.scrollY` 和 `getBoundingClientRect().top`。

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

