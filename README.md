# 《面向经管专业的智能体通识》书籍官网

一本书的专属网站：展示书籍介绍、目录、写作进度与试读样章。

- 在线阅读：https://jeekeagle.github.io/agent-general-education/
- 样章：[第一章 · 智能体是什么：从工具到协作者](https://jeekeagle.github.io/agent-general-education/chapter-01.html)

## 结构

```
index.html        首页（关于本书 / 特色 / 目录 / 样章入口 / 作者）
chapter-01.html   第一章样章阅读页
assets/style.css  全站样式（白底编辑部风格）
assets/main.js    滚动动效
```

## 如何更新

- 改目录：编辑 `index.html` 中的 `toc-list` 区块，调整章节名与状态标签（`status-sample` / `status-doing` / `status-plan`）。
- 新增章节：复制 `chapter-01.html` 为 `chapter-02.html`，替换正文，并在首页目录中加上链接。
- 推送后 GitHub Pages 自动更新。

## 本地预览

任选其一：

```bash
python -m http.server 8000
npx serve .
```

然后访问 http://localhost:8000 。
