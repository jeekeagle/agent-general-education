# -*- coding: utf-8 -*-
"""
把书稿 Markdown 构建成站点的阅读页。

用法：
    python build.py

源稿目录默认 C:/Users/Lenovo/Downloads，输出到本文件所在目录。
首页 index.html、全书脉络 book.html、资源页 resources.html 不在此生成，
只有阅读页由本脚本产出，避免误伤手工排版的页面。
"""

import html
import os
import re
import sys

SRC = r"C:/Users/Lenovo/Downloads"
OUT = os.path.dirname(os.path.abspath(__file__))

# ---------------------------------------------------------------------------
# 全书目录：顺序即阅读顺序
#   f      源文件名
#   slug   输出文件名（不含 .html）
#   num    侧栏编号
#   name   导航用的篇名
#   short  侧栏短名
# ---------------------------------------------------------------------------
BOOK = [
    dict(f="引言.md", slug="preface", num="00", name="引言",
         short="当机器开始分担思考"),
    dict(f="编写说明与阅读指南.md", slug="guide", num="—", name="编写说明",
         short="本书怎么教、怎么读"),
    dict(f="1 (1).md", slug="chapter-01", num="01", name="第一章",
         short="管理的坐标"),
    dict(f="2.md", slug="chapter-02", num="02", name="第二章",
         short="企业的演进"),
    dict(f="3.md", slug="chapter-03", num="03", name="第三章",
         short="穿透技术本质"),
    dict(f="4.md", slug="chapter-04", num="04", name="第四章",
         short="能力边界与可信使用"),
    dict(f="5.md", slug="chapter-05", num="05", name="第五章",
         short="单智能体的构造"),
    dict(f="6.md", slug="chapter-06", num="06", name="第六章",
         short="从单体到协同"),
    dict(f="7.md", slug="chapter-07", num="07", name="第七章",
         short="目标设定与任务委托"),
    dict(f="8.md", slug="chapter-08", num="08", name="第八章",
         short="上下文与知识治理"),
    dict(f="9.md", slug="chapter-09", num="09", name="第九章",
         short="验收、评估与安全护栏"),
    dict(f="10.md", slug="chapter-10", num="10", name="第十章",
         short="职能部门落地（一）"),
    dict(f="11.md", slug="chapter-11", num="11", name="第十一章",
         short="职能部门落地（二）"),
    dict(f="12.md", slug="chapter-12", num="12", name="第十二章",
         short="企业级治理与实战"),
]

# ---------------------------------------------------------------------------
# 插图挂载：slug -> [(锚点类型, 锚点, 文件名, alt)]
#   ('sec',  's-112')   插在该小节末尾（下一个同级标题之前）
#   ('para', '文本片段') 插在含该片段的段落之后
# ---------------------------------------------------------------------------
FIG = {
    "chapter-01": [
        ("para", "见表 1-1", "fig1-1.svg",
         "图 1-1 三次能力外化：从体力、计算力到决策辅助力"),
        ("sec", "s-112", "fig1-2.svg",
         "图 1-2 确定性规则与概率性推理的分界坐标"),
        ("sec", "s-122", "fig1-3.svg",
         "图 1-3 人在回路：人机协同决策与责任归属闭环"),
        ("sec", "s-131", "fig1-4.svg",
         "图 1-4 生产率 J 曲线：通用技术落地的先蹲后跳规律"),
        ("sec", "s-133", "fig1-5.svg",
         "图 1-5 岗位任务四象限分工矩阵"),
    ],
    "chapter-02": [
        ("sec", "s-212", "fig2-1.svg",
         "图 2-1 企业演进三阶段与数据角色跃迁"),
        ("sec", "s-221", "fig2-2.svg",
         "图 2-2 软件交互范式跃迁：从人适应菜单到意图驱动协同"),
        ("sec", "s-222", "fig2-3.svg",
         "图 2-3 传统软件、RPA 与智能体的三层互补架构"),
        ("sec", "s-232", "fig2-4.svg",
         "图 2-4 数据孤岛的组织根源：康威定律与亚马逊接口破墙"),
        ("sec", "s-233", "fig2-5.svg",
         "图 2-5 企业业务智能化准备度四维体检雷达与行动矩阵"),
    ],
    "chapter-03": [
        ("sec", "s-312", "fig3-1.svg",
         "图 3-1 判别式与生成式人工智能的商业分工"),
        ("sec", "s-321", "fig3-2.svg",
         "图 3-2 词元概率接龙与有损压缩机理"),
        ("sec", "s-323", "fig3-3.svg",
         "图 3-3 大语言模型三阶段培养与企业育人映射"),
        ("sec", "s-331", "fig3-4.svg",
         "图 3-4 对话助手、嵌入式副驾驶与自主智能体形态光谱"),
        ("sec", "s-333", "fig3-5.svg",
         "图 3-5 企业级 AI 产品形态选型决策树与 Klarna 警示"),
    ],
}

# 固定锚点
FIXED_ID = {
    "开篇导引": "s-intro",
    "本章小结": "s-sum",
    "延伸阅读与参考文献": "s-ref",
    "延伸阅读推荐": "s-ref-r",
    "参考文献": "s-ref-l",
    "思考与讨论题": "s-ask",
}

# 不进目录的标题
SKIP_TOC = {"本章学习目标", "本章核心概念"}


# ---------------------------------------------------------------------------
# Markdown 解析
# ---------------------------------------------------------------------------
def is_list(line):
    return bool(re.match(r"^[*+-]\s+", line.strip()))


def is_ol(line):
    return bool(re.match(r"^\d+\.\s+", line.strip()))


def parse_list(lines, i):
    """递归解析列表。返回 (kind, items, next_i)。

    items 形如 [{'text': ..., 'children': [(kind, items), ...]}]，
    书稿里出现过「* → 1. → *」三层嵌套，必须递归才不会卡住。
    """
    n = len(lines)
    head = lines[i]
    ordered = is_ol(head)
    kind = "ol" if ordered else "ul"
    base = len(head) - len(head.lstrip())
    items = []

    while i < n:
        raw = lines[i]
        if not raw.strip():
            j = i + 1
            while j < n and not lines[j].strip():
                j += 1
            if j < n:
                ind = len(lines[j]) - len(lines[j].lstrip())
                same = is_ol(lines[j]) if ordered else is_list(lines[j])
                if ind == base and same:
                    i = j
                    continue
                if ind > base:
                    k2, it2, ni = parse_list(lines, j)
                    if ni <= j:
                        i = j
                        continue
                    if items:
                        items[-1]["children"].append((k2, it2))
                    i = ni
                    continue
            break

        cs = raw.strip()
        ind = len(raw) - len(raw.lstrip())
        mo = re.match(r"^(\d+)\.\s+(.*)$", cs)
        mu = re.match(r"^[*+-]\s+(.*)$", cs)

        if not (mo or mu):
            break
        if ind < base:
            break
        if ind > base:
            k2, it2, ni = parse_list(lines, i)
            if ni <= i:
                break
            if items:
                items[-1]["children"].append((k2, it2))
            i = ni
            continue
        # 同层但换了符号类型，交给上层
        if ordered and not mo:
            break
        if (not ordered) and mo:
            break

        items.append({"text": mo.group(2) if mo else mu.group(1),
                      "children": []})
        i += 1

    return kind, items, i


def parse(md):
    """把 md 切成块，返回 list[dict]。"""
    lines = md.replace("\r\n", "\n").replace("\r", "\n").split("\n")
    blocks = []
    i, n = 0, len(lines)

    while i < n:
        line = lines[i]
        s = line.strip()

        if not s:
            i += 1
            continue

        if s == "---":
            i += 1
            continue

        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            blocks.append({"t": "h", "lv": len(m.group(1)),
                           "text": m.group(2).strip()})
            i += 1
            continue

        if s.startswith("|"):
            rows = []
            while i < n and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            blocks.append({"t": "table", "rows": rows})
            continue

        if is_list(s) or is_ol(s):
            kind, items, ni = parse_list(lines, i)
            blocks.append({"t": kind, "items": items})
            i = ni if ni > i else i + 1
            continue

        # 段落
        buf = [s]
        i += 1
        while i < n:
            cs = lines[i].strip()
            if not cs:
                break
            if (re.match(r"^#{1,6}\s", cs) or cs.startswith("|")
                    or is_list(cs) or is_ol(cs) or cs == "---"):
                break
            buf.append(cs)
            i += 1
        blocks.append({"t": "p", "text": "".join(buf)})

    return blocks


# ---------------------------------------------------------------------------
# 行内标记
# ---------------------------------------------------------------------------
def inline(text):
    t = html.escape(text, quote=False)

    codes, bolds, italics = [], [], []

    def hold_code(m):
        codes.append(m.group(1))
        return "\x00%d\x00" % (len(codes) - 1)

    def hold_bold(m):
        bolds.append(m.group(1))
        return "\x01%d\x01" % (len(bolds) - 1)

    t = re.sub(r"`([^`]+)`", hold_code, t)
    t = re.sub(r"\*\*(.+?)\*\*", hold_bold, t)

    def hold_it(m):
        italics.append(m.group(1))
        return "\x02%d\x02" % (len(italics) - 1)

    t = re.sub(r"\*([^*]+)\*", hold_it, t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<a href="\2" target="_blank" rel="noopener">\1</a>', t)

    for k, v in enumerate(italics):
        t = t.replace("\x02%d\x02" % k, "<em>%s</em>" % v)
    for k, v in enumerate(bolds):
        t = t.replace("\x01%d\x01" % k, "<strong>%s</strong>" % v)
    for k, v in enumerate(codes):
        t = t.replace("\x00%d\x00" % k, "<code>%s</code>" % v)
    return t


def plain(text):
    """去掉标记后的纯文本，用于统计与 alt。"""
    t = re.sub(r"`([^`]+)`", r"\1", text)
    t = re.sub(r"\*\*(.+?)\*\*", r"\1", t)
    t = re.sub(r"\*([^*]+)\*", r"\1", t)
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", t)
    return t


# ---------------------------------------------------------------------------
# 锚点
# ---------------------------------------------------------------------------
def make_id(text, used):
    t = plain(text).strip()

    for k, v in FIXED_ID.items():
        if t.startswith(k):
            return v
    if t.startswith("配套在线实践练习"):
        return "s-exp"

    m = re.match(r"^(\d+(?:\.\d+)+)", t)
    if m:
        base = "s-" + m.group(1).replace(".", "")
    else:
        m = re.match(r"^([一二三四五六七八九十]+)、", t)
        if m:
            base = "s-p" + m.group(1)
        else:
            base = "s-" + re.sub(r"[^0-9a-zA-Z\u4e00-\u9fa5]", "", t)[:12]

    cand, k = base, 2
    while cand in used:
        cand = "%s-%d" % (base, k)
        k += 1
    return cand


def toc_label(text):
    """侧栏条目：编号 + 冒号前的标题。"""
    t = plain(text).strip()
    if t.startswith("配套在线实践练习"):
        return "配套在线实践练习"
    if "：" in t:
        head, tail = t.split("：", 1)
        if len(head) <= 22:
            t = head
    t = re.sub(r"（`?EXP-\d+`?）", "", t).strip()
    if len(t) > 18:
        t = t[:17] + "…"
    return t


# ---------------------------------------------------------------------------
# 块渲染
# ---------------------------------------------------------------------------
def render_table(rows, cap_no, cap_title):
    body = [r for r in rows if not re.match(r"^\|[\s:|-]+\|$", r)]
    if not body:
        return ""

    out = ['<div class="tbl-wrap">']
    if cap_no:
        out.append('<div class="tbl-cap">表 %s　%s<span>TABLE %s</span></div>'
                   % (cap_no, inline(cap_title), cap_no))
    out.append("<table>")

    head = [c.strip() for c in body[0].strip().strip("|").split("|")]
    out.append("<thead><tr>")
    for c in head:
        out.append("<th>%s</th>" % inline(c))
    out.append("</tr></thead><tbody>")

    for r in body[1:]:
        cells = [c.strip() for c in r.strip().strip("|").split("|")]
        out.append("<tr>")
        for c in cells:
            out.append("<td>%s</td>" % inline(c))
        out.append("</tr>")
    out.append("</tbody></table></div>")
    return "\n".join(out)


def render_list(kind, items):
    tag = "ol" if kind == "ol" else "ul"
    out = ["<%s>" % tag]
    for it in items:
        inner = "".join(render_list(k, ch) for k, ch in it["children"])
        out.append("<li>%s%s</li>" % (inline(it["text"]), inner))
    out.append("</%s>" % tag)
    return "".join(out)


def count_list(items):
    c = 0
    for it in items:
        c += len(plain(it["text"]))
        for _, ch in it["children"]:
            c += count_list(ch)
    return c


def render_fig(fname, alt):
    return (
        '<figure class="fig" data-src="assets/fig/%s" data-alt="%s" tabindex="0" '
        'role="button" aria-label="放大查看：%s">\n'
        '  <img src="assets/fig/%s" alt="%s" loading="lazy" width="1280" height="720">\n'
        '  <figcaption class="fig-hint">点击放大</figcaption>\n'
        '</figure>'
        % (fname, alt, alt, fname, alt)
    )


# ---------------------------------------------------------------------------
# 组装
# ---------------------------------------------------------------------------
def build_item(item, blocks):
    """渲染正文，返回 (html, toc, first_id, char_count)。"""
    # 标题锚点
    used = set()
    for b in blocks:
        if b["t"] == "h" and b["lv"] in (2, 3):
            b["id"] = make_id(b["text"], used)
            used.add(b["id"])

    # 图挂载
    figs = FIG.get(item["slug"], [])
    by_sec, by_para = {}, []
    for kind, anchor, fname, alt in figs:
        if kind == "sec":
            by_sec.setdefault(anchor, []).append((fname, alt))
        else:
            by_para.append((anchor, fname, alt))

    # 段落锚点：打标记，渲染时在其后插入
    for anchor, fname, alt in by_para:
        for idx, b in enumerate(blocks):
            if b["t"] == "p" and anchor in b["text"]:
                b.setdefault("after", []).append((fname, alt))
                break

    # 小节锚点：找该 id 标题之后、下一个同级或更高级标题之前的最后一个块
    for sid, items in by_sec.items():
        pos = None
        for idx, b in enumerate(blocks):
            if b["t"] == "h" and b.get("id") == sid:
                pos = idx
                break
        if pos is None:
            print("  !! 找不到小节 %s（%s）" % (sid, item["slug"]))
            continue
        lv = blocks[pos]["lv"]
        end = len(blocks)
        for idx in range(pos + 1, len(blocks)):
            b = blocks[idx]
            if b["t"] == "h" and b["lv"] <= lv:
                end = idx
                break
        blocks[end - 1].setdefault("after", []).extend(items)

    html_parts = []
    toc = []
    first_id = None
    nchar = 0
    mode = None          # 'goal' / 'concept' / 'exp'
    pending_cap = None   # (no, title)
    refs_open = False    # 参考文献合并进同一个 <ul class="refs">

    for idx, b in enumerate(blocks):
        t = b["t"]

        # 连续的 [n] 段落合成一张文献表；遇到别的块先收口
        cur_ref = (t == "p" and re.match(r"^\[\d+\]", plain(b["text"])))
        if refs_open and not cur_ref:
            html_parts.append("</ul>")
            refs_open = False
        if cur_ref and not refs_open:
            html_parts.append('<ul class="refs">')
            refs_open = True

        if t == "h":
            txt = plain(b["text"]).strip()
            nchar += len(txt)

            if b["lv"] == 1:
                continue                      # 页面大标题单独处理

            if b["lv"] == 2:
                mode = None

            # 章首两个固定框
            if b["lv"] == 3 and txt in SKIP_TOC:
                mode = "concept" if "概念" in txt else "goal"
                continue
            if mode == "goal" and t == "h":
                continue

            if b["lv"] == 4:
                m = re.match(r"^表\s*([\d.]+(?:-\d+)?)\s*(.*)$", txt)
                if m:
                    pending_cap = (m.group(1), m.group(2))
                continue

            # 练习节
            if txt.startswith("配套在线实践练习"):
                m = re.search(r"EXP-?\d+", b["text"])
                tag = m.group(0) if m else "实践练习"
                mode = "exp"
                html_parts.append(
                    '<h2 id="s-exp">配套在线实践练习</h2>\n<div class="doc-note">\n'
                    '<div class="doc-note-k">%s · 无代码</div>' % tag)
                continue

            if b["lv"] == 2:
                if not first_id:
                    first_id = b["id"]
                html_parts.append('<h2 id="%s">%s</h2>' % (b["id"], inline(b["text"])))
                toc.append((b["id"], toc_label(b["text"]), 2))
            elif b["lv"] == 3:
                if not first_id:
                    first_id = b["id"]
                html_parts.append('<h3 id="%s">%s</h3>' % (b["id"], inline(b["text"])))
                # 开篇导引排在第一个 h2 之前，视作一级
                has_h2 = any(x["t"] == "h" and x["lv"] == 2
                             for x in blocks[:idx])
                toc.append((b["id"], toc_label(b["text"]), 3 if has_h2 else 2))
            continue

        if mode == "goal":
            if t == "p":
                html_parts.append(
                    '<div class="doc-note">\n<div class="doc-note-k">本章学习目标</div>\n'
                    '<p style="font-family:inherit;font-size:15px;color:var(--ink-2);margin-bottom:12px;">%s</p>'
                    % inline(b["text"]))
                nchar += len(plain(b["text"]))
                mode = "goal-list"
            continue
        if mode == "goal-list":
            if t in ("ol", "ul"):
                html_parts.append(render_list(t, b["items"]) + "\n</div>")
                nchar += count_list(b["items"])
                mode = "goal-done"
            continue
        if mode == "goal-done":
            continue

        if mode == "concept":
            if t == "p":
                words = [w.strip() for w in re.split(r"[；;]", plain(b["text"])) if w.strip()]
                chips = "".join("<span>%s</span>" % html.escape(w) for w in words)
                html_parts.append(
                    '<div class="doc-note" style="background:var(--paper-soft);">\n'
                    '<div class="doc-note-k">本章核心概念</div>\n'
                    '<div class="concepts" style="margin-bottom:0">%s</div>\n</div>' % chips)
                nchar += len(plain(b["text"]))
                mode = "concept-done"
            continue
        if mode == "concept-done":
            continue

        if mode == "exp":
            if t in ("ul", "ol"):
                html_parts.append(render_list(t, b["items"]))
                nchar += count_list(b["items"])
            elif t == "p":
                html_parts.append("<p>%s</p>" % inline(b["text"]))
                nchar += len(plain(b["text"]))
            elif t == "h":
                pass
            continue

        # 普通块
        if t == "p":
            nchar += len(plain(b["text"]))
            if refs_open:
                html_parts.append('<li data-n="%s">%s</li>'
                                  % (plain(b["text"])[:plain(b["text"]).index("]") + 1],
                                     inline(re.sub(r"^\[\d+\]\s*", "", b["text"]))))
            else:
                html_parts.append("<p>%s</p>" % inline(b["text"]))

        elif t in ("ul", "ol"):
            html_parts.append(render_list(t, b["items"]))
            nchar += count_list(b["items"])

        elif t == "table":
            no, title = pending_cap if pending_cap else (None, "")
            html_parts.append(render_table(b["rows"], no, title))
            pending_cap = None
            for r in b["rows"]:
                nchar += len(plain(r))

        # 段后插图
        for fname, alt in b.get("after", []):
            html_parts.append(render_fig(fname, alt))

    # 练习框收尾
    if mode == "exp":
        html_parts.append("</div>")
    if refs_open:
        html_parts.append("</ul>")

    return "\n\n".join(html_parts), toc, first_id, nchar


def head_title(item, h1_text):
    return "%s · %s | 面向经管专业的智能体通识" % (item["name"], h1_text)


def page_h1(item, h1_raw):
    """页面大标题：去掉「第 N 章」「引言：」前缀，在冒号或逗号处断行。"""
    t = plain(h1_raw).strip()
    t = re.sub(r"^第\s*\d+\s*章\s*", "", t)
    t = re.sub(r"^引言[：:]\s*", "", t)

    if "：" in t:
        head, tail = t.split("：", 1)
        if len(head) + len(tail) > 16:
            return "%s：<br>%s" % (head, tail)
    if len(t) > 16 and "，" in t:
        head, tail = t.split("，", 1)
        return "%s，<br>%s" % (head, tail)
    return t


TEMPLATE = """<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="author" content="王益国">
<meta name="theme-color" content="#FFFFFF">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preload" href="assets/fonts/wenkai-regular.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="assets/system.css">
</head>
<body>

<header class="rd-top">
  <div class="rd-top-in">
    <a class="rd-brand" href="index.html">
      <svg class="rd-brand-logo" viewBox="0 0 40 40" fill="none" aria-hidden="true">
        <path d="M7 5v29h29" stroke="#17191D" stroke-width="2.4" stroke-linecap="square"/>
        <circle cx="15" cy="26" r="2.8" fill="#17191D"/>
        <circle cx="22.5" cy="20.5" r="2.8" fill="#17191D"/>
        <circle cx="31" cy="13.5" r="3.8" fill="#C2410C"/>
      </svg>
      <span class="rd-brand-txt">面向经管专业的智能体通识</span>
    </a>
    <div class="rd-progress"><i id="progressBar"></i></div>
    <div class="rd-top-r">
      <span class="rd-state">{state}</span>
      <button class="rd-menu" id="rdMenu" type="button" aria-label="打开目录" aria-expanded="false">
        <em aria-hidden="true"></em> 目录
      </button>
    </div>
  </div>
</header>

<div class="rd" id="rd">

  <aside class="rd-side" id="rdSide" aria-label="全书目录">
    <div class="rd-side-h">
      <span>目 录</span>
      <button class="rd-close" id="rdClose" type="button" aria-label="关闭目录">×</button>
    </div>

    {toc_block}

    <div class="rd-lbl" style="margin-top:30px;">全书</div>
    <ul class="rd-chap">
{books}
    </ul>

    <div class="rd-keys">
      <kbd>J</kbd><kbd>K</kbd> 上下节　<kbd>Esc</kbd> 收起目录
    </div>
  </aside>

  <div class="rd-scrim" id="rdScrim" hidden></div>

  <main class="rd-main">
    <nav class="rd-crumb" aria-label="位置">
      <a href="index.html">首页</a><s>／</s><a href="book.html">全书脉络</a><s>／</s><span>{name}</span>
    </nav>

    <article class="doc">

  <div class="doc-head">
    <h1>{h1}</h1>
    <div class="doc-meta">
      <span class="m-book">《面向经管专业的智能体通识》</span>
      <span class="m-facts"><i>约 {words} 字</i><i>阅读约 {mins} 分钟</i></span>
    </div>
  </div>

{body}

  <div class="doc-end">
    <div class="doc-end-k">{endk}</div>
    <p>{endp}</p>
  </div>

    <nav class="doc-nav">
      {prev}
      {next}
    </nav>

    </article>
  </main>
</div>

<footer class="foot">
  <div class="foot-in">
    <div class="foot-brand">
      <svg viewBox="0 0 40 40" fill="none" aria-hidden="true">
        <path d="M7 5v29h29" stroke="#6B7079" stroke-width="2" stroke-linecap="square"/>
        <circle cx="15" cy="26" r="2.6" fill="#6B7079"/>
        <circle cx="22.5" cy="20.5" r="2.6" fill="#6B7079"/>
        <circle cx="31" cy="13.5" r="3.2" fill="#C2410C"/>
      </svg>
      <span>《面向经管专业的智能体通识》</span>
    </div>
    <div class="foot-meta">
      <span>{name} · 王益国 著</span>
      <a href="index.html">全部目录</a>
    </div>
  </div>
</footer>

<div class="figbox" id="figBox" hidden aria-label="放大查看插图" role="dialog">
  <img id="figBoxImg" alt="">
  <div class="figbox-hint">点击任意处关闭　·　Esc</div>
</div>

<script>
(function(){{
  'use strict';

  var bar = document.getElementById('progressBar');
  function upd(){{
    if(!bar) return;
    var h = document.documentElement.scrollHeight - window.innerHeight;
    var p = h > 0 ? (window.scrollY / h) * 100 : 0;
    bar.style.width = Math.min(100, Math.max(0, p)) + '%';
  }}

  var rd = document.getElementById('rd');
  var menu = document.getElementById('rdMenu');
  var close = document.getElementById('rdClose');
  var scrim = document.getElementById('rdScrim');

  function setDrawer(on){{
    if(!rd) return;
    rd.classList.toggle('open', on);
    if(scrim) scrim.hidden = !on;
    if(menu) menu.setAttribute('aria-expanded', on ? 'true' : 'false');
    document.body.style.overflow = on ? 'hidden' : '';
  }}
  if(menu) menu.addEventListener('click', function(){{ setDrawer(!rd.classList.contains('open')); }});
  if(close) close.addEventListener('click', function(){{ setDrawer(false); }});
  if(scrim) scrim.addEventListener('click', function(){{ setDrawer(false); }});

  var links = [];
  var nodes = [];
  var outList = document.getElementById('rdOut');
  if(outList){{
    links = [].slice.call(outList.querySelectorAll('a'));
    nodes = links.map(function(a){{
      return document.getElementById(a.getAttribute('href').slice(1));
    }}).filter(Boolean);
  }}

  var active = null;

  function mark(idx){{
    var a = links[idx];
    if(!a || a === active) return;
    if(active) active.classList.remove('on');
    a.classList.add('on');
    active = a;
    var side = document.getElementById('rdSide');
    if(side && window.innerWidth > 1024){{
      var at = a.offsetTop, ah = a.offsetHeight;
      var st = side.scrollTop, sh = side.clientHeight;
      if(at - 90 < st) side.scrollTop = Math.max(0, at - 90);
      else if(at + ah + 90 > st + sh) side.scrollTop = at + ah + 90 - sh;
    }}
  }}

  function sync(){{
    upd();
    if(!nodes.length) return;
    var line = window.innerHeight * 0.28;
    var idx = 0;
    for(var i = 0; i < nodes.length; i++){{
      if(nodes[i].getBoundingClientRect().top <= line) idx = i;
    }}
    if(window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 4){{
      idx = nodes.length - 1;
    }}
    mark(idx);
  }}

  document.addEventListener('click', function(e){{
    var a = e.target.closest && e.target.closest('a[href^="#"]');
    if(!a) return;
    var id = a.getAttribute('href');
    if(!id || id.length < 2) return;
    var t = document.getElementById(id.slice(1));
    if(!t) return;
    e.preventDefault();
    var idx = links.indexOf(a);
    if(idx >= 0) mark(idx);
    var top = t.getBoundingClientRect().top + window.scrollY - 78;
    var reduce = window.matchMedia('(prefers-reduced-motion:reduce)').matches;
    window.scrollTo({{ top: top, behavior: reduce ? 'auto' : 'smooth' }});
    history.replaceState(null, '', id);
    if(window.innerWidth <= 1024) setDrawer(false);
  }});

  document.addEventListener('keydown', function(e){{
    if(e.metaKey || e.ctrlKey || e.altKey) return;
    var tag = (e.target.tagName || '').toLowerCase();
    if(tag === 'input' || tag === 'textarea' || e.target.isContentEditable) return;
    var k = e.key.toLowerCase();
    if(k !== 'j' && k !== 'k') return;
    if(!nodes.length) return;
    var i = links.indexOf(active);
    if(i < 0) i = 0;
    var next = k === 'j' ? Math.min(nodes.length - 1, i + 1) : Math.max(0, i - 1);
    if(next === i) return;
    e.preventDefault();
    var href = links[next].getAttribute('href');
    var t = document.getElementById(href.slice(1));
    if(!t) return;
    mark(next);
    var top = t.getBoundingClientRect().top + window.scrollY - 78;
    window.scrollTo({{ top: top, behavior: 'smooth' }});
    history.replaceState(null, '', href);
  }});

  window.addEventListener('scroll', sync, {{passive:true}});
  window.addEventListener('resize', function(){{
    if(window.innerWidth > 1024 && rd && rd.classList.contains('open')) setDrawer(false);
    sync();
  }});

  function jump(id){{
    var t = document.getElementById(id);
    if(!t) return;
    var root = document.documentElement;
    var prev = root.style.scrollBehavior;
    root.style.scrollBehavior = 'auto';
    var top = t.getBoundingClientRect().top + window.scrollY - 78;
    window.scrollTo(0, top);
    root.style.scrollBehavior = prev;
  }}
  window.addEventListener('load', function(){{
    if(location.hash.length > 1) jump(location.hash.slice(1));
    sync();
  }});
  if(location.hash.length > 1) jump(location.hash.slice(1));

  /* 插图放大 */
  var box = document.getElementById('figBox');
  var boxImg = document.getElementById('figBoxImg');
  function closeBox(){{
    if(!box) return;
    box.hidden = true;
    document.body.style.overflow = '';
  }}
  if(box){{
    box.addEventListener('click', closeBox);
    document.addEventListener('keydown', function(e){{
      if(e.key === 'Escape' && !box.hidden) closeBox();
    }});
  }}
  document.addEventListener('click', function(e){{
    var fig = e.target.closest && e.target.closest('.fig');
    if(!fig || !box || !boxImg) return;
    boxImg.src = fig.getAttribute('data-src');
    boxImg.alt = fig.getAttribute('data-alt') || '';
    box.hidden = false;
    document.body.style.overflow = 'hidden';
  }});
  document.addEventListener('keydown', function(e){{
    if((e.key === 'Enter' || e.key === ' ') && e.target.classList &&
       e.target.classList.contains('fig')){
      e.preventDefault();
      e.target.click();
    }}
  }});

  sync();
}})();
</script>

</body>
</html>
"""


def fill(tpl, **kw):
    """占位符替换。模板里的 {{ }} 是 JS 花括号，先藏起来再还原，
    避免 str.format 把整段脚本当作字段名解析。"""
    tpl = tpl.replace("{{", "\x01").replace("}}", "\x02")
    for k, v in kw.items():
        tpl = tpl.replace("{" + k + "}", str(v))
    return tpl.replace("\x01", "{").replace("\x02", "}")


def build_books_list(cur_slug):
    out = []
    for it in BOOK:
        if it["slug"] == cur_slug:
            out.append('<li><a class="rd-chap-i on" href="%s.html" aria-current="page">'
                       '<i>%s</i><b>%s</b></a></li>'
                       % (it["slug"], it["num"], html.escape(it["short"])))
        else:
            out.append('<li><a class="rd-chap-i" href="%s.html">'
                       '<i>%s</i><b>%s</b></a></li>'
                       % (it["slug"], it["num"], html.escape(it["short"])))
    return "\n".join(out)


def main():
    total = 0
    for i, item in enumerate(BOOK):
        path = os.path.join(SRC, item["f"])
        if not os.path.exists(path):
            print("缺文件：", path)
            continue

        with open(path, encoding="utf-8") as fh:
            md = fh.read()

        blocks = parse(md)

        h1_raw = ""
        for b in blocks:
            if b["t"] == "h" and b["lv"] == 1:
                h1_raw = b["text"]
                break

        body, toc, first_id, nchar = build_item(item, blocks)

        # 无标题的篇目（引言）补一个全文锚点
        if not toc:
            body = '<h2 id="s-full" class="sr-only">全文</h2>\n' + body
            toc = [("s-full", "全文", 2)]

        toc_html = []
        for tid, label, lv in toc:
            cls = ' class="lv3"' if lv == 3 else ""
            toc_html.append('<li%s><a href="#%s">%s</a></li>'
                            % (cls, tid, html.escape(label)))

        # 只有一条（引言这种整篇无小标题的）就不必占一块目录
        if len(toc_html) <= 1:
            toc_block = ""
        else:
            toc_block = ('<div class="rd-lbl">本篇小节</div>\n'
                         '    <ul class="rd-out" id="rdOut">\n%s\n    </ul>'
                         % "\n".join(toc_html))

        prev = BOOK[i - 1] if i > 0 else None
        nxt = BOOK[i + 1] if i + 1 < len(BOOK) else None

        prev_html = ('<a href="%s.html"><span aria-hidden="true">←</span> %s</a>'
                     % (prev["slug"], html.escape(prev["name"]))) if prev \
            else '<a href="index.html"><span aria-hidden="true">←</span> 返回首页</a>'

        next_html = ('<a class="nx" href="%s.html">%s · %s <span aria-hidden="true">→</span></a>'
                     % (nxt["slug"], html.escape(nxt["name"]),
                        html.escape(nxt["short"]))) if nxt \
            else '<a class="nx disabled" href="#" aria-disabled="true">全书十二章　完</a>'

        if nxt:
            endk = "本篇完" if item["num"] in ("00", "—") else "本章完"
            endp = ('接下来是%s《%s》。回到<a href="index.html">书页首页</a>可以查看全书目录。'
                    % (html.escape(nxt["name"]), html.escape(nxt["short"])))
        else:
            endk = "全书完"
            endp = ('十二章正文到此处结束。全书配套的课件、案例与作业会陆续放到'
                    '<a href="resources.html">课程资源</a>页。')

        words = int(round(nchar / 100.0)) * 100
        mins = max(1, int(round(nchar / 400.0)))

        title_h1 = page_h1(item, h1_raw) if h1_raw else item["short"]
        desc = "%s《%s》全文。%s" % (item["name"], plain(h1_raw),
                                    "王益国著，中国海洋大学管理学院。")

        out_html = fill(
            TEMPLATE,
            title=head_title(item, plain(h1_raw) or item["short"]),
            desc=html.escape(desc, quote=True),
            state="%s · 已成稿" % item["name"],
            toc_block=toc_block,
            books=build_books_list(item["slug"]),
            name=html.escape(item["name"]),
            h1=title_h1,
            words=words,
            mins=mins,
            body=body,
            endk=endk,
            endp=endp,
            prev=prev_html,
            next=next_html,
        )

        dst = os.path.join(OUT, item["slug"] + ".html")
        with open(dst, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(out_html)

        total += 1
        print("%-14s %6d 字  %2d 节  %5.1f KB  %s"
              % (item["slug"], nchar, len(toc),
                 os.path.getsize(dst) / 1024.0, plain(h1_raw)[:26]))

    print("\n共生成 %d 个页面。" % total)


if __name__ == "__main__":
    main()
