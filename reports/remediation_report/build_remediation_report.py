#!/usr/bin/env python3
"""Build the Niagara Succession Signal remediation report as a PDF."""

import argparse
import datetime
import hashlib
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageBreak, PageTemplate,
    Paragraph, Spacer
)
from reportlab.platypus.tableofcontents import TableOfContents


rl_config.invariant = 1

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent.parent
sys.path.insert(0, str(REPO_ROOT))
from reports.research_report import build_report as rb
SOURCE = ROOT / "REMEDIATION_REPORT.md"
OUT_PDF = ROOT / "REMEDIATION_REPORT.pdf"

TITLE = "Niagara Succession Signal"
SUBTITLE = "Government and Private-Sector Remediation Report"
CHALLENGE = "DataraFlow Founder Challenge 2026 | DF-FC-2026-001"
STATUS = "DRAFT FOR REVIEW — NOT RELEASED"


class RemediationDoc(BaseDocTemplate):
    def afterFlowable(self, flowable):
        if isinstance(flowable, Paragraph) and flowable.style.name in ("H1", "H2"):
            heading = flowable.getPlainText()
            key = "heading-%s" % self.seq.nextf("heading")
            self.canv.bookmarkPage(key)
            level = 0 if flowable.style.name == "H1" else 1
            self.canv.addOutlineEntry(heading, key, level, closed=(level == 1))
            self.notify("TOCEntry", (level, heading, self.page, key))


def page_furniture(canvas, doc):
    canvas.saveState()
    if doc.page > 1:
        width, height = A4
        canvas.setStrokeColor(colors.HexColor("#bbbbbb"))
        canvas.setLineWidth(0.4)
        canvas.line(2 * cm, 1.6 * cm, width - 2 * cm, 1.6 * cm)
        canvas.setFont(rb.BODY, 8)
        canvas.setFillColor(colors.HexColor("#555555"))
        canvas.drawString(
            2 * cm, 1.1 * cm,
            "DF-FC-2026-001 | Niagara Succession Signal | Remediation report"
        )
        canvas.drawRightString(width - 2 * cm, 1.1 * cm, f"Page {doc.page}")
    canvas.restoreState()


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--date",
        default=datetime.date.today().isoformat(),
        help="Date shown on the PDF cover (YYYY-MM-DD)"
    )
    args = parser.parse_args()
    source_text = SOURCE.read_text(encoding="utf-8-sig")
    date_match = re.search(r"\*\*Draft date:\*\*\s*(\d{1,2} [A-Za-z]+ \d{4})", source_text)
    if date_match:
        args.date = date_match.group(1)

    if not SOURCE.exists():
        raise FileNotFoundError(f"Report not found: {SOURCE}")

    rb.register_fonts()
    styles = rb.make_styles()
    frame_width = A4[0] - 4 * cm
    md = MarkdownIt("commonmark", {"html": False}).enable("table").enable("strikethrough")

    story = [
        Spacer(1, 5 * cm),
        Paragraph(rb.esc(TITLE), styles["cover_title"]),
        Paragraph(rb.esc(SUBTITLE), styles["cover_sub"]),
        Paragraph(rb.esc(CHALLENGE), styles["cover_line"]),
        Paragraph(rb.esc(f"Draft date: {args.date}"), styles["cover_line"]),
        Spacer(1, 1 * cm),
        Paragraph(f"<b>{rb.esc(STATUS)}</b>", styles["cover_line"]),
        PageBreak()
    ]

    toc = TableOfContents()
    toc.levelStyles = [styles["toc0"], styles["toc1"]]
    toc.dotsMinLevel = 0
    story.extend([
        Paragraph("Contents", styles["toc_title"]),
        toc,
        PageBreak()
    ])

    text = SOURCE.read_text(encoding="utf-8-sig").replace("\ufeff", "")
    tree = SyntaxTreeNode(md.parse(text))
    nodes = list(tree.children)

    if nodes and nodes[0].type == "heading" and nodes[0].tag == "h1":
        nodes = nodes[1:]

    converter = rb.Converter(styles, ROOT, frame_width)
    for node in nodes:
        if node.type == "heading" and node.tag == "h1":
            story.append(Paragraph(rb.inline_markup(node.children[0]), styles["H1"]))
        else:
            story.extend(converter.block(node, 0))

    doc = RemediationDoc(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=2 * cm,
        rightMargin=2 * cm,
        topMargin=2 * cm,
        bottomMargin=2.2 * cm,
        title=f"{TITLE}: {SUBTITLE}",
        author="DataraFlow Founder Challenge 2026",
        subject="DF-FC-2026-001"
    )

    doc.addPageTemplates([
        PageTemplate(
            id="main",
            frames=[
                Frame(
                    doc.leftMargin,
                    doc.bottomMargin,
                    doc.width,
                    doc.height,
                    id="main-frame"
                )
            ],
            onPage=page_furniture
        )
    ])

    doc.multiBuild(story, maxPasses=4)

    data = OUT_PDF.read_bytes()
    page_count = len(re.findall(rb"/Type\s*/Page\b", data))

    print("\nPDF build successful.")
    print("Source:", SOURCE)
    print("Output:", OUT_PDF)
    print(f"Size: {len(data) / 1024:.1f} KB")
    print("Pages:", page_count)
    print("SHA-256:", hashlib.sha256(data).hexdigest())

    for warning in converter.warnings:
        print("WARNING:", warning)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
