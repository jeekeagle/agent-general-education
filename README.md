# 《面向经管专业的智能体通识》官方网站

一本书的专属站点。设计母题取自第一章标题——**「管理的坐标」**，全站以一套坐标系贯穿：三次能力外化是同一条轴上的三个点，轴顶一条橙色虚线标出「责任边界：必须由人承担」。

- 线上地址：https://jeekeagle.github.io/agent-general-education/
- 第一章全文：https://jeekeagle.github.io/agent-general-education/chapter-01.html

## 文件结构

```
index.html            首页：首屏 / 坐标图 / 五步分工 / 商业证据 / 四象限 / 目录 / 样章 / 作者
chapter-01.html       第一章阅读页（左侧小节目录 + 右侧正文；全文约 1.2 万字，含三表、参考文献、思考题、实践练习）
assets/system.css     全站设计系统（单一样式表，含阅读模式与窄屏抽屉）
assets/favicon.svg    Logo 图标
direction-approved.md 设计方向决策记录
```

阅读模式的两栏骨架参考自 `jeekeagle/zero-perspective-book` 的 `.bk-book` / `.bk-toc`，按本书设计语言重做（类名统一 `rd-*`），并补上参考实现没有的章内小节锚点与滚动高亮。

## 设计系统

| 项目 | 规格 |
|---|---|
| 底色 | `#FFFFFF` 纯白；区块底 `#F7F7F5` |
| 正文墨色 | `#17191D` / 次级 `#3D4149` / 弱 `#6B7079` / 极弱 `#969BA4` |
| 唯一强调色 | 赭橙 `#C2410C`（全站只用于强调与状态，不做装饰） |
| 标题字体 | 无衬线（PingFang SC / HarmonyOS Sans SC），字重 900，字距 −0.03em |
| 正文字体 | 宋体（Songti SC / Noto Serif SC），18px 级别的阅读字号 |
| 数据与编号 | 等宽字（SF Mono / Cascadia Mono） |

**Logo**：L 形双轴（坐标系）+ 三个渐次上升的点，第三个点亮赭橙并带光环——语义即三次能力外化，第三点代表当下。纯 SVG，可任意缩放。

## 页面形态

**首页 `index.html`**：首屏 / 坐标图 / 五步分工 / 商业证据 / 四象限 / 目录 / 样章 / 作者。

**阅读页 `chapter-01.html`**：书稿阅读模式，两栏。

| 区域 | 类名 | 行为 |
|---|---|---|
| 顶栏 | `.rd-top` | 书标 + 阅读进度线 + 章节状态；窄屏出现「目录」按钮 |
| 左栏 | `.rd-side` | 粘顶（`top:62px`）、独立滚动；三段：本章小节 → 全书十章 → 快捷键 |
| 小节清单 | `.rd-out` | 18 个锚点，h2 / h3 两级缩进（`.lv3`）；滚动自动高亮当前节 |
| 全书十章 | `.rd-chap` | 位置参照；已成稿用 `<a class="rd-chap-i on">`，未写用 `<span class="rd-chap-i off">` |
| 正文 | `.rd-main` | 706px；顶栏偏移 78px，标题用 `scroll-margin-top:84px` |
| 抽屉遮罩 | `.rd-scrim` | ≤1024px 时启用，点遮罩 / Esc / 点小节均收起 |

键盘：`J` 下一节、`K` 上一节、`Esc` 收起目录。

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

## 排版验证的两个坑

- **别用截图判断滚动位置**：headless 里滚动后截图会全白（sticky 元素不重绘）。改用注入脚本 + `--dump-dom` 读 `window.scrollY` 和 `getBoundingClientRect().top`。
- **`scroll-behavior` 会污染 `behavior:'auto'`**：`html` 上设了 `smooth` 后，`scrollTo({behavior:'auto'})` 依然是平滑滚动，而首屏的平滑会被浏览器丢弃。带锚点直达必须先临时把 `documentElement.style.scrollBehavior` 置为 `auto`。

