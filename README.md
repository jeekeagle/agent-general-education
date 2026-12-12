# 《面向经管专业的智能体通识》官方网站

一本书的专属站点。设计母题取自第一章标题——**「管理的坐标」**，全站以一套坐标系贯穿：三次能力外化是同一条轴上的三个点，轴顶一条橙色虚线标出「责任边界：必须由人承担」。

- 线上地址：https://jeekeagle.github.io/agent-general-education/
- 第一章全文：https://jeekeagle.github.io/agent-general-education/chapter-01.html

## 文件结构

```
index.html           首页：首屏 / 坐标图 / 五步分工 / 商业证据 / 四象限 / 目录 / 样章 / 作者
chapter-01.html      第一章阅读页（全文约 1.2 万字，含三张表、参考文献、思考题、实践练习）
assets/system.css    全站设计系统（单一样式表，含阅读页排版）
assets/favicon.svg   Logo 图标
direction-approved.md 设计方向决策记录
```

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

## 如何更新

**改目录**：编辑 `index.html` 中 `.toc` 区块，每一项是 `.toc-item`，含 `.toc-n`（编号）/ `.toc-t`（标题）/ `.toc-s`（状态）。已成稿的章节加 class `on` 并用 `<a>` 包起来。

**新增章节**：
1. 复制 `chapter-01.html` 为 `chapter-02.html`；
2. 替换 `.doc-head` 里的章节号、标题、字数；
3. 替换 `.doc` 内正文；
4. 首页目录中把该章改成 `<a class="toc-item on" href="chapter-02.html">`。

**推送即上线**：`git add -A && git commit -m "..." && git push`，GitHub Pages 会自动构建。

## 本地预览

```bash
python -m http.server 8000
```

访问 http://localhost:8000 。
