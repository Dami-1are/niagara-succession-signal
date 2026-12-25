#!/usr/bin/env python3
"""Build the research report as one PDF (Deliverable 4.2, brief section 9.2).

What it does
    Joins the report sections in outline order into one A4 PDF with a cover page,
    a contents page, running header and footer, PDF bookmarks, and the sections
    exactly as their authors wrote them. It never edits a section file.

How to run (from the repository root)
    pip install -r reports/research_report/requirements_report.txt
    python reports/research_report/build_report.py
    python reports/research_report/build_report.py --date 2026-12-12

Output
    reports/research_report/build/research_report_draft.pdf
    The script prints the section list, the page count, any characters the font
    cannot draw, and the SHA-256 of the PDF. The PDF is built with reportlab's
    "invariant" mode, so the same inputs and the same --date give the same bytes.

Decisions
    * Section order is the numeric order of the file names (00 to 07), then
      GLOSSARY.md and REFERENCES.md as appendices. A file that does not exist is
      skipped with a warning, so the build works while sections are still being
      merged.
    * The first "# " heading of each section file is replaced by the standard
      section title below, because authors format it differently. All other
      headings are kept as written.
    * Table and figure numbers are the authors' own (for example "Table 2" in
      section 04). They are NOT renumbered, because the figure register, the
      claim map and the findings register refer to them by those numbers.
    * Fonts: Arial on Windows (DejaVu Sans on Linux). Both draw the minus sign
      (U+2212) and the en dash (U+2013). If neither is found the script falls back
      to Helvetica and says so.
"""
import argparse
import datetime
import hashlib
import html
import re
import sys
import textwrap
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT, TA_RIGHT, TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, HRFlowable, Image, KeepTogether,
                                ListFlowable, ListItem, PageBreak, PageTemplate, Paragraph,
                                Preformatted, Spacer, Table, TableStyle)
from reportlab.platypus.tableofcontents import TableOfContents

rl_config.invariant = 1  # fixed timestamps and ids, so identical inputs give identical bytes

ROOT = Path(__file__).resolve().parent
OUT_DIR = ROOT / "build"
OUT_PDF = OUT_DIR / "research_report_draft.pdf"

REPORT_TITLE = "The Niagara Succession Signal"
REPORT_SUBTITLE = "Research report: what the data can and cannot show about small-business succession in Niagara Region"
CHALLENGE = "DataraFlow Founder Challenge 2026 | DF-FC-2026-001 | Cohort 2"
TEAM_LINE = "Team and authors: TO CONFIRM (named in the final release)"
STATUS_LINE = "DRAFT FOR REVIEW. Not released."

# (file name, title in the PDF, section number or None). Order = order in the PDF.
SECTIONS = [
    ("00_executive_summary.md", "Executive summary", None),
    ("01_background.md", "Background and scope", 1),
    ("02_data_sources.md", "Data sources and evidence base", 2),
    ("03_methods.md", "Methods and reproducibility", 3),
    ("04_findings_niagara.md", "Findings: the Niagara business landscape", 4),
    ("05_findings_succession_context.md", "Findings: succession context and benchmarks", 5),
    ("06_limitations.md", "Limitations, known gaps and uncertainty", 6),
    ("07_recommendations.md", "Recommendations", 7),
    ("08_forecast.md", "Model, validation, uncertainty, and benchmark-applied scenarios", 8),
    ("09_local_economy_impact.md", "Local economy impact findings", 9),
    ("GLOSSARY.md", "Glossary", "A"),
    ("REFERENCES.md", "References and licences", "B"),
    ("appendix_objectives_coverage.md", "Objectives coverage table (Brief Section 3)", "C"),
    ("SECTION6_CHECKLIST.md", "Section 6 checklist", "D"),
]

# ---------------------------------------------------------------- fonts
FONT_SETS = [
    # regular, bold, italic, bold-italic, mono
    ("C:/Windows/Fonts/arial.ttf", "C:/Windows/Fonts/arialbd.ttf", "C:/Windows/Fonts/ariali.ttf",
     "C:/Windows/Fonts/arialbi.ttf", "C:/Windows/Fonts/consola.ttf"),
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans-Oblique.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSans-BoldOblique.ttf",
     "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"),
    ("/System/Library/Fonts/Supplemental/Arial.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
     "/System/Library/Fonts/Supplemental/Arial Italic.ttf",
     "/System/Library/Fonts/Supplemental/Arial Bold Italic.ttf", "/System/Library/Fonts/Menlo.ttc"),
]
BODY, MONO = "Helvetica", "Courier"
UNICODE_FONT = False


def register_fonts():
    global BODY, MONO, UNICODE_FONT
    for reg, bold, ital, bi, mono in FONT_SETS:
        if all(Path(p).exists() for p in (reg, bold, ital, bi)):
            pdfmetrics.registerFont(TTFont("Body", reg))
            pdfmetrics.registerFont(TTFont("Body-Bold", bold))
            pdfmetrics.registerFont(TTFont("Body-Italic", ital))
            pdfmetrics.registerFont(TTFont("Body-BoldItalic", bi))
            pdfmetrics.registerFontFamily("Body", normal="Body", bold="Body-Bold",
                                          italic="Body-Italic", boldItalic="Body-BoldItalic")
            BODY, UNICODE_FONT = "Body", True
            if Path(mono).exists() and not mono.endswith(".ttc"):
                pdfmetrics.registerFont(TTFont("Mono", mono))
                MONO = "Mono"
            print(f"Fonts: {Path(reg).name} (+ bold, italic); mono: {MONO}")
            return
    print("WARNING: no Unicode TrueType font found. Falling back to Helvetica; the minus sign "
          "(U+2212) and some symbols will not draw. Install Arial or DejaVu Sans.")


def font_can_draw(ch):
    if UNICODE_FONT:
        return ord(ch) in pdfmetrics.getFont(BODY).face.charToGlyph
    try:
        ch.encode("cp1252")
        return True
    except UnicodeEncodeError:
        return False


# ---------------------------------------------------------------- styles
def make_styles():
    base = dict(fontName=BODY, textColor=colors.HexColor("#1a1a1a"))
    S = {}
    S["body"] = ParagraphStyle("body", fontSize=10, leading=14, spaceAfter=6, **base)
    S["H1"] = ParagraphStyle("H1", fontName=BODY + ("-Bold" if UNICODE_FONT else ""), fontSize=20, leading=24,
                             spaceBefore=0, spaceAfter=12, textColor=colors.HexColor("#14588c"), keepWithNext=1)
    S["H2"] = ParagraphStyle("H2", fontName=BODY + ("-Bold" if UNICODE_FONT else ""), fontSize=14, leading=18,
                             spaceBefore=14, spaceAfter=6, textColor=colors.HexColor("#14588c"), keepWithNext=1)
    S["H3"] = ParagraphStyle("H3", fontName=BODY + ("-Bold" if UNICODE_FONT else ""), fontSize=11.5, leading=15,
                             spaceBefore=10, spaceAfter=4, keepWithNext=1, textColor=colors.HexColor("#1a1a1a"))
    S["H4"] = ParagraphStyle("H4", fontName=BODY + ("-BoldItalic" if UNICODE_FONT else ""), fontSize=10.5, leading=14,
                             spaceBefore=8, spaceAfter=3, keepWithNext=1, textColor=colors.HexColor("#1a1a1a"))
    S["cell"] = ParagraphStyle("cell", fontSize=8, leading=10, **base)
    S["cell_r"] = ParagraphStyle("cell_r", parent=S["cell"], alignment=TA_RIGHT)
    S["cell_c"] = ParagraphStyle("cell_c", parent=S["cell"], alignment=TA_CENTER)
    S["cellh"] = ParagraphStyle("cellh", parent=S["cell"],
                                fontName=BODY + ("-Bold" if UNICODE_FONT else ""))
    S["cellh_r"] = ParagraphStyle("cellh_r", parent=S["cellh"], alignment=TA_RIGHT)
    S["cellh_c"] = ParagraphStyle("cellh_c", parent=S["cellh"], alignment=TA_CENTER)
    S["quote"] = ParagraphStyle("quote", parent=S["body"], leftIndent=6, textColor=colors.HexColor("#444444"))
    S["code"] = ParagraphStyle("code", fontName=MONO, fontSize=7.5, leading=9.5, leftIndent=6,
                               backColor=colors.HexColor("#f4f4f4"), spaceAfter=6)
    S["cover_title"] = ParagraphStyle("cover_title", fontName=BODY + ("-Bold" if UNICODE_FONT else ""),
                                      fontSize=30, leading=36, textColor=colors.HexColor("#14588c"), spaceAfter=10)
    S["cover_sub"] = ParagraphStyle("cover_sub", fontName=BODY, fontSize=14, leading=19,
                                    textColor=colors.HexColor("#1a1a1a"), spaceAfter=24)
    S["cover_line"] = ParagraphStyle("cover_line", fontName=BODY, fontSize=10.5, leading=16,
                                     textColor=colors.HexColor("#333333"), spaceAfter=4)
    S["toc_title"] = ParagraphStyle("toc_title", parent=S["H1"], spaceAfter=14)
    S["toc0"] = ParagraphStyle("toc0", fontName=BODY + ("-Bold" if UNICODE_FONT else ""), fontSize=10.5,
                               leading=15, leftIndent=0, spaceBefore=5)
    S["toc1"] = ParagraphStyle("toc1", fontName=BODY, fontSize=9, leading=12, leftIndent=16)
    return S


# ---------------------------------------------------------------- inline markup
USED_CHARS = set()


def esc(text):
    USED_CHARS.update(text)
    return text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def _node_text(node):
    return node.content if node.type == "text" else "".join(_node_text(c) for c in node.children)


def inline_markup(node):
    out = []
    kids = list(node.children)
    for i, ch in enumerate(kids):
        t = ch.type
        if t == "text":
            out.append(esc(ch.content))
        elif t == "softbreak":
            # A line that starts with a bold label ("**Evidence:** ...") is shown on its own line.
            j = i + 1
            while j < len(kids) and kids[j].type == "text" and not kids[j].content:
                j += 1  # the parser leaves empty text nodes between a line break and a bold label
            nxt = kids[j] if j < len(kids) else None
            if nxt is not None and nxt.type == "strong" and _node_text(nxt).strip().endswith(":"):
                out.append("<br/>")
            else:
                out.append(" ")
        elif t == "hardbreak":
            out.append("<br/>")
        elif t == "code_inline":
            out.append(f'<font face="{MONO}" size="8.5">{esc(ch.content)}</font>')
        elif t == "strong":
            out.append(f"<b>{inline_markup(ch)}</b>")
        elif t == "em":
            out.append(f"<i>{inline_markup(ch)}</i>")
        elif t == "s":
            out.append(f"<strike>{inline_markup(ch)}</strike>")
        elif t == "link":
            href = (ch.attrs.get("href") or "").replace("&", "&amp;")
            inner = inline_markup(ch)
            out.append(f'<a href="{href}" color="#14588c">{inner}</a>' if href else inner)
        elif t == "image":
            out.append(esc(f"[figure: {ch.content or ch.attrs.get('alt', '')}]"))
        elif t in ("html_inline", "html_block"):
            out.append(esc(ch.content))
        else:
            out.append(esc(ch.content or ""))
    return "".join(out)


def plain_text(node):
    return re.sub(r"<[^>]+>", "", inline_markup(node)).replace("&amp;", "&").replace("&lt;", "<").replace("&gt;", ">")


# ---------------------------------------------------------------- block conversion
class Converter:
    def __init__(self, styles, base_dir, frame_width):
        self.S, self.base_dir, self.W = styles, base_dir, frame_width
        self.warnings = []

    def blocks(self, nodes, level=0):
        flow = []
        for n in nodes:
            flow.extend(self.block(n, level))
        return flow

    def block(self, n, level):
        S, t = self.S, n.type
        if t == "heading":
            lvl = min(max(int(n.tag[1]), 2), 4)  # h1 inside a section is shown as h2
            return [Paragraph(inline_markup(n.children[0]), S[f"H{lvl}"])]
        if t == "paragraph":
            inl = n.children[0] if n.children else None
            if inl is not None and len(inl.children) == 1 and inl.children[0].type == "image":
                return self.image(inl.children[0])
            return [Paragraph(inline_markup(inl), S["body"])] if inl is not None else []
        if t in ("bullet_list", "ordered_list"):
            items = []
            for li in n.children:
                items.append(ListItem(self.blocks(li.children, level + 1), leftIndent=14))
            kw = dict(bulletFontName=BODY, bulletFontSize=9, leftIndent=14, spaceBefore=0, spaceAfter=4)
            if t == "ordered_list":
                start = int(n.attrs.get("start", 1)) if n.attrs else 1
                return [ListFlowable(items, bulletType="1", bulletFormat="%s.", start=start, **kw)]
            return [ListFlowable(items, bulletType="bullet", start="\u2022", **kw)]
        if t == "blockquote":
            inner = self.blocks(n.children, level)
            if not inner:
                return []
            tbl = Table([[inner]], colWidths=[self.W - 10])
            tbl.setStyle(TableStyle([("LINEBEFORE", (0, 0), (0, -1), 2, colors.HexColor("#14588c")),
                                     ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 2),
                                     ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
            return [tbl, Spacer(1, 6)]
        if t in ("fence", "code_block"):
            USED_CHARS.update(n.content)
            lines = []
            for ln in n.content.rstrip("\n").split("\n"):
                lines.extend(textwrap.wrap(ln, 100, drop_whitespace=False, replace_whitespace=False) or [""])
            return [Preformatted("\n".join(lines), S["code"]), Spacer(1, 4)]
        if t == "hr":
            return [HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#bbbbbb"),
                               spaceBefore=6, spaceAfter=6)]
        if t == "table":
            return self.table(n)
        if t in ("html_block",):
            return []
        return []

    def image(self, im):
        src = im.attrs.get("src", "")
        path = (self.base_dir / src).resolve()
        alt = im.content or im.attrs.get("alt", "")
        if path.exists():
            from reportlab.lib.utils import ImageReader
            w, h = ImageReader(str(path)).getSize()
            scale = min(1.0, self.W / w, 16 * cm / h)
            return [Image(str(path), width=w * scale, height=h * scale), Spacer(1, 6)]
        self.warnings.append(f"image not found: {src}")
        return [Paragraph(esc(f"[figure not found: {alt or src}]"), self.S["body"])]

    def cell_style(self, key, fs):
        return ParagraphStyle(f"{key}{fs}", parent=self.S[key], fontSize=fs, leading=fs + 2.5)

    def table(self, n):
        rows, header_rows = [], 0
        for part in n.children:  # thead, tbody
            for tr in part.children:
                cells = []
                for cell in tr.children:
                    style = (cell.attrs or {}).get("style", "") if cell.attrs else ""
                    al = "_r" if "right" in style else ("_c" if "center" in style else "")
                    key = ("cellh" if part.type == "thead" else "cell") + al
                    cells.append((inline_markup(cell.children[0]) if cell.children else "", key))
                rows.append(cells)
                if part.type == "thead":
                    header_rows += 1
        ncol = max(len(r) for r in rows)
        bold = BODY + ("-Bold" if UNICODE_FONT else "")
        code_rx = re.compile(r'<font face="[^"]*" size="8\.5">(.*?)</font>', re.S)

        def min_widths(fs):
            minw = [20.0] * ncol
            for ri, r in enumerate(rows):
                font = bold if ri < header_rows else BODY
                for i, (mk, _) in enumerate(r):
                    for code in code_rx.findall(mk):
                        for w in html.unescape(code).split():
                            minw[i] = max(minw[i], pdfmetrics.stringWidth(w, MONO, fs + 0.5) + 10)
                    rest = re.sub(r"<[^>]+>", "", code_rx.sub(" ", mk))
                    for w in html.unescape(rest).split():
                        minw[i] = max(minw[i], pdfmetrics.stringWidth(w, font, fs) + 10)
            return minw

        # Largest font size (8 down to 6 pt) at which no word has to be split across lines.
        fs = 8
        for fs in (8, 7.5, 7, 6.5, 6):
            minw = min_widths(fs)
            if sum(minw) <= self.W:
                break
        weights = [6] * ncol
        for r in rows:
            for i, (mk, _) in enumerate(r):
                txt = re.sub(r"<[^>]+>", "", mk)
                weights[i] = max(weights[i], min(len(txt), 48))
        if sum(minw) >= self.W:
            widths = [self.W * m / sum(minw) for m in minw]
        else:
            spare, total = self.W - sum(minw), float(sum(weights))
            widths = [m + spare * w / total for m, w in zip(minw, weights)]

        data = []
        for r in rows:
            line = [Paragraph(mk.replace('size="8.5"', f'size="{fs + 0.5}"'), self.cell_style(key, fs))
                    for (mk, key) in r]
            data.append(line + [""] * (ncol - len(r)))
        tbl = Table(data, colWidths=widths, repeatRows=header_rows or 0, splitByRow=1)
        style = [("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#bbbbbb")),
                 ("VALIGN", (0, 0), (-1, -1), "TOP"),
                 ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
                 ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]
        if header_rows:
            style.append(("BACKGROUND", (0, 0), (-1, header_rows - 1), colors.HexColor("#e8f0f7")))
        tbl.setStyle(TableStyle(style))
        return [tbl, Spacer(1, 8)]


# ---------------------------------------------------------------- document
class ReportDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name in ("H1", "H2"):
            text = flowable.getPlainText()
            key = f"h{id(flowable)}"
            level = 0 if flowable.style.name == "H1" else 1
            self.canv.bookmarkPage(key)
            self.canv.addOutlineEntry(text, key, level, closed=(level == 1))
            self.notify("TOCEntry", (level, text, self.page, key))


def page_furniture(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        w, h = A4
        canvas.setStrokeColor(colors.HexColor("#bbbbbb"))
        canvas.setLineWidth(0.4)
        canvas.line(2 * cm, 1.6 * cm, w - 2 * cm, 1.6 * cm)
        canvas.setFont(BODY, 8)
        canvas.setFillColor(colors.HexColor("#555555"))
        canvas.drawString(2 * cm, 1.1 * cm, "DF-FC-2026-001  |  The Niagara Succession Signal  |  Research report (draft)")
        canvas.drawRightString(w - 2 * cm, 1.1 * cm, f"Page {doc.page}")
    canvas.restoreState()


def load_section(path, converter, md):
    text = path.read_text(encoding="utf-8-sig").replace("\ufeff", "")  # drop a byte-order mark if present
    root = SyntaxTreeNode(md.parse(text))
    kids = list(root.children)
    if kids and kids[0].type == "heading" and kids[0].tag == "h1":
        kids = kids[1:]  # replaced by the standard title
    return converter.blocks(kids)


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--date", default=datetime.date.today().isoformat(), help="date shown on the cover (YYYY-MM-DD)")
    args = ap.parse_args()

    register_fonts()
    S = make_styles()
    frame_w = A4[0] - 4 * cm
    md = MarkdownIt("commonmark", {"html": False}).enable("table").enable("strikethrough")

    story = [Spacer(1, 5 * cm), Paragraph(esc(REPORT_TITLE), S["cover_title"]),
             Paragraph(esc(REPORT_SUBTITLE), S["cover_sub"]),
             HRFlowable(width="100%", thickness=1.2, color=colors.HexColor("#14588c"), spaceAfter=14),
             Paragraph(esc(CHALLENGE), S["cover_line"]), Paragraph(esc(TEAM_LINE), S["cover_line"]),
             Paragraph(esc(f"Draft date: {args.date}"), S["cover_line"]),
             Spacer(1, 1.2 * cm), Paragraph(f"<b>{esc(STATUS_LINE)}</b>", S["cover_line"]),
             PageBreak()]

    toc = TableOfContents()
    toc.levelStyles = [S["toc0"], S["toc1"]]
    toc.dotsMinLevel = 0
    story += [Paragraph("Contents", S["toc_title"]), toc, PageBreak()]

    included, warnings = [], []
    for fname, title, num in SECTIONS:
        path = ROOT / fname
        if not path.exists():
            print(f"  skipped (file not found): {fname}")
            continue
        conv = Converter(S, path.parent, frame_w)
        label = title if num is None else (f"{num}. {title}" if isinstance(num, int) else f"Appendix {num}. {title}")
        story.append(Paragraph(esc(label), S["H1"]))
        story += load_section(path, conv, md)
        story.append(PageBreak())
        included.append(label)
        warnings += [f"{fname}: {w}" for w in conv.warnings]
    if story and isinstance(story[-1], PageBreak):
        story.pop()

    OUT_DIR.mkdir(parents=True, exist_ok=True)
    doc = ReportDoc(str(OUT_PDF), pagesize=A4, leftMargin=2 * cm, rightMargin=2 * cm, topMargin=2 * cm,
                    bottomMargin=2.2 * cm, title=f"{REPORT_TITLE}: research report (draft)",
                    author="DataraFlow Cohort 2 team", subject="DF-FC-2026-001")
    doc.addPageTemplates([PageTemplate(id="main", frames=[Frame(doc.leftMargin, doc.bottomMargin, doc.width,
                                                              doc.height, id="f")], onPage=page_furniture)])
    doc.multiBuild(story, maxPasses=4)

    print("Sections included:")
    for s in included:
        print("  " + s)
    for w in warnings:
        print("WARNING:", w)
    missing = sorted(c for c in USED_CHARS if ord(c) > 32 and not font_can_draw(c))
    must = {"minus sign U+2212": "\u2212", "en dash U+2013": "\u2013", "hyphen in Niagara-on-the-Lake": "-"}
    print("Character check:")
    for name, ch in must.items():
        print(f"  {name}: {'OK' if font_can_draw(ch) else 'MISSING from font'}")
    if missing:
        print("  WARNING characters used in the report that the font cannot draw:",
              " ".join(f"{c} (U+{ord(c):04X})" for c in missing))
    else:
        print(f"  all {len(USED_CHARS)} distinct characters used in the report can be drawn")
    data = OUT_PDF.read_bytes()
    print(f"Built {OUT_PDF.relative_to(ROOT.parent.parent)}  ({len(data) / 1024:.0f} KB, "
          f"{data.count(b'/Type /Page' + b'') - data.count(b'/Type /Pages')} pages)")
    print("SHA-256:", hashlib.sha256(data).hexdigest())
    return 0


if __name__ == "__main__":
    sys.exit(main())
