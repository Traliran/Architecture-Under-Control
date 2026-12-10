#!/usr/bin/env python3
"""Build a large-print PDF book from the project's Markdown."""
import html
import os
import re
import textwrap

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import inch
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
    Preformatted, Table, TableStyle, PageBreak, HRFlowable,
    KeepTogether,
)
from reportlab.platypus.tableofcontents import TableOfContents

SRC = "Архитектура-под-контролем.md"
OUT = "Архитектура-под-контролем.pdf"
COVER = "cover.png"
COVER_SVG = "cover.svg"

PAGE_W, PAGE_H = 4.1 * inch, 5.6 * inch
MARGIN_X = 16
MARGIN_TOP = 22
MARGIN_BOTTOM = 26
CONTENT_W = PAGE_W - 2 * MARGIN_X

SERIF = "Serif"
SERIF_B = "SerifBold"
SERIF_I = "SerifItalic"
SERIF_BI = "SerifBI"
MONO = "FiraMono"

BASE = "/usr/share/fonts/liberation-serif-fonts/"
pdfmetrics.registerFont(TTFont(SERIF, BASE + "LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont(SERIF_B, BASE + "LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont(SERIF_I, BASE + "LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont(SERIF_BI, BASE + "LiberationSerif-BoldItalic.ttf"))
pdfmetrics.registerFontFamily(
    SERIF, normal=SERIF, bold=SERIF_B, italic=SERIF_I, boldItalic=SERIF_BI)
pdfmetrics.registerFont(TTFont(
    MONO, "/usr/share/fonts/firacode-nerd-font/"
          "FiraCodeNerdFontMono-Regular.ttf"))
MONO_L = "FiraMonoLight"
pdfmetrics.registerFont(TTFont(
    MONO_L, "/usr/share/fonts/firacode-nerd-font/"
            "FiraCodeNerdFontMono-Light.ttf"))

body = ParagraphStyle(
    "Body", fontName=SERIF, fontSize=10.4, leading=15.2,
    alignment=TA_LEFT, spaceBefore=0, spaceAfter=5.5,
    textColor=colors.HexColor("#111111"), allowWidows=1,
)
bullet = ParagraphStyle(
    "Bullet", parent=body, leftIndent=13, bulletIndent=1,
    spaceBefore=1, spaceAfter=3, bulletFontName=SERIF,
    bulletFontSize=10.4,
)
num = ParagraphStyle("Num", parent=bullet)
quote = ParagraphStyle(
    "Quote", parent=body, leftIndent=9, rightIndent=4,
    textColor=colors.HexColor("#333333"), fontName=SERIF_I,
    spaceBefore=3, spaceAfter=6, borderPadding=(4, 6, 4, 6),
    backColor=colors.HexColor("#f4f4f2"),
)
h1 = ParagraphStyle(
    "H1", fontName=SERIF_B, fontSize=17, leading=21,
    spaceBefore=0, spaceAfter=10, textColor=colors.HexColor("#0d1b2a"),
    keepWithNext=1,
)
h1part = ParagraphStyle(
    "H1Part", fontName=SERIF_B, fontSize=18, leading=24,
    alignment=TA_CENTER, spaceBefore=0, spaceAfter=10,
    textColor=colors.HexColor("#0d1b2a"), keepWithNext=1,
)
h2 = ParagraphStyle(
    "H2", fontName=SERIF_B, fontSize=13, leading=16.5,
    spaceBefore=13, spaceAfter=5, textColor=colors.HexColor("#0d1b2a"),
    keepWithNext=1,
)
h3 = ParagraphStyle(
    "H3", fontName=SERIF_B, fontSize=11.2, leading=14.5,
    spaceBefore=9, spaceAfter=3, textColor=colors.HexColor("#1b263b"),
    keepWithNext=1,
)
h4 = ParagraphStyle(
    "H4", fontName=SERIF_BI, fontSize=10.4, leading=13.5,
    spaceBefore=7, spaceAfter=2, textColor=colors.HexColor("#1b263b"),
    keepWithNext=1,
)
code = ParagraphStyle(
    "Code", fontName=MONO, fontSize=7.6, leading=9.4,
    spaceBefore=3, spaceAfter=7, leftIndent=0,
    backColor=colors.HexColor("#f3f3f0"),
    textColor=colors.HexColor("#101010"),
)
tcell = ParagraphStyle(
    "TCell", fontName=SERIF, fontSize=8.7, leading=10.9,
    alignment=TA_LEFT, textColor=colors.HexColor("#111111"),
)
thead = ParagraphStyle("THead", parent=tcell, fontName=SERIF_B)
toc0 = ParagraphStyle(
    "TOC0", fontName=SERIF_B, fontSize=9.2, leading=12,
    spaceBefore=4, spaceAfter=1,
)
toc1 = ParagraphStyle(
    "TOC1", parent=toc0, fontName=SERIF, fontSize=8.6,
    leftIndent=10, spaceBefore=0,
)


def inline(text):
    """Very small Markdown inline converter."""
    parts = re.split(r"(`[^`]*`)", text)
    out = []
    for part in parts:
        if len(part) > 1 and part.startswith("`") and part.endswith("`"):
            inner = html.escape(part[1:-1], quote=False)
            out.append('<font face="%s" size="8.8">%s</font>'
                       % (MONO_L, inner))
            continue
        s = html.escape(part, quote=False)
        s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
        s = re.sub(r"(?<!\*)\*([^*\n]+)\*(?!\*)", r"<i>\1</i>", s)
        s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
        out.append(s)
    return "".join(out)


def is_diagram(text):
    return any(ch in text for ch in "┌┐└┘│─├┤┬┴┼▶◀▲▼")


def code_flowable(block):
    lines = block.rstrip("\n").split("\n")
    if not lines:
        return Spacer(1, 2)
    maxlen = max(len(line) for line in lines)
    diag = is_diagram(block)
    st = ParagraphStyle("CodeX", parent=code)
    avail = CONTENT_W - 9
    if diag:
        if maxlen * 0.6 * st.fontSize > avail:
            size = max(5.6, avail / (maxlen * 0.6))
            st.fontSize = size
            st.leading = size * 1.24
    else:
        limit = int(avail / (0.6 * st.fontSize))
        wrapped = []
        for line in lines:
            if len(line) <= limit:
                wrapped.append(line)
            else:
                indent = len(line) - len(line.lstrip(" "))
                sub = " " * min(indent + 2, 10)
                wrapped.extend(textwrap.wrap(
                    line, width=limit, subsequent_indent=sub,
                    break_long_words=True, break_on_hyphens=False,
                ) or [""])
        lines = wrapped
    return Preformatted("\n".join(lines), st, maxLineLength=None)


def make_table(rows):
    ncols = max(len(r) for r in rows)
    rows = [r + [""] * (ncols - len(r)) for r in rows]
    weights = []
    mins = []
    for c in range(ncols):
        col = [r[c] for r in rows]
        m = max(len(x) for x in col)
        words = [len(w) for cell in col for w in cell.split()]
        mw = max(words) if words else 6
        weights.append(max(m, 6) ** 0.75)
        mins.append(mw * 8.7 * 0.56 + 8)
    total = sum(weights)
    widths = [CONTENT_W * w / total for w in weights]
    widths = [max(w, mn) for w, mn in zip(widths, mins)]
    s = sum(widths)
    if s > CONTENT_W:
        widths = [w * CONTENT_W / s for w in widths]
    elif s < CONTENT_W:
        extra = CONTENT_W - s
        tw = sum(weights)
        widths = [w + extra * wt / tw
                  for w, wt in zip(widths, weights)]
    data = []
    for i, row in enumerate(rows):
        style = thead if i == 0 else tcell
        data.append([Paragraph(inline(c), style) for c in row])
    table = Table(data, colWidths=widths, repeatRows=1, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#e8e8e4")),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b8b8b2")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 3),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
    ]))
    return table


class Book(BaseDocTemplate):
    def __init__(self, filename, **kwargs):
        BaseDocTemplate.__init__(
            self, filename, pagesize=(PAGE_W, PAGE_H),
            leftMargin=MARGIN_X, rightMargin=MARGIN_X,
            topMargin=MARGIN_TOP, bottomMargin=MARGIN_BOTTOM,
            title="Архитектура под контролем",
            author="Учебное пособие",
            subject="KISS-управление ИИ-командой разработчиков",
            **kwargs)
        self._hcount = 0
        self._seen_h1 = False
        self._seen_h2 = False
        frame = Frame(MARGIN_X, MARGIN_BOTTOM, CONTENT_W,
                      PAGE_H - MARGIN_TOP - MARGIN_BOTTOM,
                      leftPadding=0, rightPadding=0,
                      topPadding=0, bottomPadding=0, id="main")
        self.addPageTemplates([PageTemplate(
            id="page", frames=[frame], onPage=self.decorate)])

    def build(self, flowables, **kwargs):
        self._hcount = 0
        self._seen_h1 = False
        self._seen_h2 = False
        return BaseDocTemplate.build(self, flowables, **kwargs)

    def decorate(self, canv, doc):
        if doc.page == 1:
            if os.path.exists(COVER):
                canv.drawImage(COVER, 0, 0, width=PAGE_W,
                               height=PAGE_H, mask="auto")
            return
        if doc.page == 2:
            self.draw_license(canv)
            return
        canv.saveState()
        canv.setFont(SERIF, 8)
        canv.setFillColor(colors.HexColor("#777777"))
        canv.drawCentredString(PAGE_W / 2, 13, "— %d —" % doc.page)
        canv.restoreState()

    def draw_license(self, canv):
        """Bottom-anchored CC BY-NC-SA notice on the title page."""
        lic = ParagraphStyle(
            "Lic", fontName=SERIF, fontSize=5.1, leading=6.1,
            textColor=colors.HexColor("#555555"))
        lic_b = ParagraphStyle("LicB", parent=lic, fontName=SERIF_B,
                               textColor=colors.HexColor("#333333"))
        lic_li = ParagraphStyle(
            "LicLi", parent=lic, leftIndent=7, bulletIndent=0,
            bulletFontName=SERIF, bulletFontSize=5.1,
            spaceBefore=0, spaceAfter=0.6)
        items = [
            Paragraph("© 2026 Traliran.", lic_b),
            Paragraph(
                "Это произведение распространяется на условиях лицензии "
                "Creative Commons «Attribution-NonCommercial-ShareAlike» "
                "(«Атрибуция — Некоммерческое использование — На тех же "
                "условиях») 4.0 Всемирная (CC BY-NC-SA 4.0).", lic),
            Spacer(1, 1.6),
            Paragraph("Вы можете свободно:", lic_b),
            Paragraph(
                "делиться (копировать и распространять материал на любом "
                "носителе и в любом формате);", lic_li, bulletText="•"),
            Paragraph(
                "адаптировать (делать ремиксы, переводить, видоизменять "
                "и создавать новое, опираясь на этот материал).",
                lic_li, bulletText="•"),
            Paragraph("При соблюдении следующих условий:", lic_b),
            Paragraph(
                "<b>Атрибуция</b> — вы должны обеспечить соответствующее "
                "указание авторства, предоставить ссылку на лицензию и "
                "обозначить изменения, если таковые были сделаны.",
                lic_li, bulletText="•"),
            Paragraph(
                "<b>Некоммерческое использование</b> — вы не вправе "
                "использовать этот материал в коммерческих целях "
                "(включая продажу копий и переводов).",
                lic_li, bulletText="•"),
            Paragraph(
                "<b>На тех же условиях</b> — если вы перерабатываете или "
                "переводите этот материал, вы должны распространять "
                "производную работу под той же лицензией (CC BY-NC-SA 4.0).",
                lic_li, bulletText="•"),
            Spacer(1, 1.2),
            Paragraph(
                "Разрешается свободное использование книги в учебных "
                "заведениях, кружках и образовательных программах без "
                "получения дополнительного разрешения автора, при условии "
                "сохранения указания авторства и некоммерческого характера "
                "распространения.", lic),
            Paragraph(
                "Полный текст лицензии: "
                "https://creativecommons.org/licenses/by-nc-sa/4.0/deed.ru",
                lic),
        ]
        gap = 0.6
        heights = [item.wrap(CONTENT_W, PAGE_H)[1] for item in items]
        total = sum(heights) + gap * (len(items) - 1)
        y = 7 + total
        for item, h in zip(items, heights):
            y -= h
            item.drawOn(canv, MARGIN_X, y)
            y -= gap

    def afterFlowable(self, flowable):
        if not isinstance(flowable, Paragraph):
            return
        name = flowable.style.name
        if name not in ("H1", "H1Part", "H2", "H3"):
            return
        text = flowable.getPlainText()
        level = {"H1": 0, "H1Part": 0, "H2": 1, "H3": 2}[name]
        if level == 1 and not self._seen_h1:
            return
        if level == 2 and not self._seen_h2:
            return
        if level == 0:
            self._seen_h1 = True
            self._seen_h2 = False
        elif level == 1:
            self._seen_h2 = True
        key = "h-%d-%d" % (level, self._hcount)
        self._hcount += 1
        self.canv.bookmarkPage(key)
        self.canv.addOutlineEntry(text, key, level=level, closed=(level > 0))
        if name in ("H1", "H1Part"):
            level = 1 if (text.startswith("Глава")
                          or text.startswith("Приложение")) else 0
            self.notify("TOCEntry", (level, text, self.page))


def cover():
    story = [Spacer(1, 24)]
    title = ParagraphStyle(
        "Title", fontName=SERIF_B, fontSize=23, leading=27,
        alignment=TA_CENTER, spaceAfter=14,
        textColor=colors.HexColor("#0d1b2a"))
    sub = ParagraphStyle(
        "Sub", fontName=SERIF, fontSize=12.5, leading=17,
        alignment=TA_CENTER, spaceAfter=8,
        textColor=colors.HexColor("#22333b"))
    tag = ParagraphStyle(
        "Tag", fontName=SERIF_I, fontSize=10.2, leading=14.5,
        alignment=TA_CENTER, textColor=colors.HexColor("#333333"))
    story.append(Paragraph("Архитектура<br/>под контролем", title))
    story.append(HRFlowable(width="55%", thickness=0.9,
                            color=colors.HexColor("#0d1b2a"),
                            spaceBefore=2, spaceAfter=14, hAlign="CENTER"))
    story.append(Paragraph("KISS-управление<br/>ИИ-командой разработчиков", sub))
    story.append(Spacer(1, 10))
    story.append(Paragraph(
        "Как проектировать ПО, писать ТЗ<br/>и управлять агентами так, чтобы<br/>"
        "получать предсказуемый результат", tag))
    return story


def build_story(md):
    story = [Spacer(1, 2), PageBreak()]
    story.extend(cover())
    story.append(PageBreak())
    start = md.index("## Аннотация")
    lines = md[start:].split("\n")
    i = 0
    in_code = False
    buf = []
    buf_kind = None
    table_rows = []
    skip_toc = False

    def flush():
        nonlocal buf, buf_kind
        if not buf:
            return
        text = " ".join(x.strip() for x in buf).strip()
        if not text:
            buf, buf_kind = [], None
            return
        if buf_kind == "quote":
            story.append(Paragraph(inline(text), quote))
        elif buf_kind == "bullet":
            story.append(Paragraph(inline(text), bullet, bulletText="•"))
        elif buf_kind == "num":
            marker, text = text.split("|", 1)
            story.append(Paragraph(inline(text), num, bulletText=marker))
        else:
            story.append(Paragraph(inline(text), body))
        buf, buf_kind = [], None

    def flush_table():
        nonlocal table_rows
        if table_rows:
            story.append(Spacer(1, 3))
            story.append(make_table(table_rows))
            story.append(Spacer(1, 6))
            table_rows = []

    while i < len(lines):
        raw = lines[i]
        line = raw.rstrip()
        if in_code:
            if line.startswith("```"):
                in_code = False
                story.append(code_flowable("\n".join(code_lines)))
            else:
                code_lines.append(raw)
            i += 1
            continue
        if line.startswith("```"):
            flush()
            flush_table()
            in_code = True
            code_lines = []
            i += 1
            continue
        if skip_toc:
            if line.strip() == "---":
                skip_toc = False
            i += 1
            continue
        if not line.strip():
            flush()
            flush_table()
            i += 1
            continue
        if line.startswith("|"):
            flush()
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                i += 1
                continue
            table_rows.append(cells)
            i += 1
            continue
        flush_table()
        if line.startswith("#### "):
            flush()
            story.append(Paragraph(inline(line[5:].strip()), h4))
        elif line.startswith("### "):
            flush()
            story.append(Paragraph(inline(line[4:].strip()), h3))
        elif line.startswith("## "):
            flush()
            heading = line[3:].strip()
            story.append(Paragraph(inline(heading), h2))
            if heading.lower().startswith("оглавление"):
                story.append(Spacer(1, 4))
                toc = TableOfContents()
                toc.levelStyles = [toc0, toc1]
                toc.dotsMinLevel = 0
                story.append(toc)
                skip_toc = True
        elif line.startswith("# "):
            flush()
            if story and not isinstance(story[-1], PageBreak):
                story.append(PageBreak())
            heading = line[2:].strip()
            if heading.startswith("Часть "):
                story.append(Spacer(1, 80))
                story.append(Paragraph(inline(heading), h1part))
                story.append(HRFlowable(
                    width="35%", thickness=1,
                    color=colors.HexColor("#0d1b2a"),
                    spaceBefore=2, spaceAfter=6, hAlign="CENTER"))
            else:
                story.append(Paragraph(inline(heading), h1))
                story.append(HRFlowable(
                    width="100%", thickness=0.7,
                    color=colors.HexColor("#9aa5b1"),
                    spaceBefore=1, spaceAfter=9))
        elif line.strip() == "---":
            flush()
            story.append(Spacer(1, 3))
            story.append(HRFlowable(width="80%", thickness=0.5,
                                    color=colors.HexColor("#999999"),
                                    hAlign="CENTER"))
            story.append(Spacer(1, 4))
        elif line.startswith("> "):
            flush()
            if buf_kind not in (None, "quote"):
                pass
            buf_kind = "quote"
            buf.append(line[2:])
        elif re.match(r"^\s*[-*] ", line):
            flush()
            buf_kind = "bullet"
            buf.append(re.sub(r"^\s*[-*] ", "", line))
        elif re.match(r"^\s*\d+\. ", line):
            flush()
            m = re.match(r"^\s*(\d+)\. (.*)$", line)
            buf_kind = "num"
            buf.append(m.group(1) + ".|" + m.group(2))
        else:
            if buf_kind in ("bullet", "num") and raw.startswith("  "):
                buf.append(line)
            elif buf_kind == "quote":
                buf.append(line)
            else:
                if buf_kind not in (None, "para"):
                    flush()
                buf_kind = "para"
                buf.append(line)
        i += 1
    flush()
    flush_table()
    return story


def ensure_cover():
    if not os.path.exists(COVER_SVG):
        return
    fresh = (os.path.exists(COVER)
             and os.path.getmtime(COVER) >= os.path.getmtime(COVER_SVG))
    if fresh:
        return
    try:
        import cairosvg
    except ImportError as exc:
        raise SystemExit(
            "Install cairosvg or provide cover.png: %s" % exc)
    cairosvg.svg2png(url=COVER_SVG, write_to=COVER,
                     output_width=1230, output_height=1681)


def main():
    ensure_cover()
    with open(SRC, encoding="utf-8") as fh:
        md = fh.read()
    doc = Book(OUT)
    story = build_story(md)
    doc.multiBuild(story)
    print("written", OUT)


if __name__ == "__main__":
    main()
