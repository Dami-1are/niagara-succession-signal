#!/usr/bin/env python3
"""Build the Niagara Succession Signal policy brief as a compact PDF."""

import hashlib
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt
from markdown_it.tree import SyntaxTreeNode
from reportlab import rl_config
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer
)

rl_config.invariant = 1

ROOT = Path(__file__).resolve().parent
REPO_ROOT = ROOT.parent.parent
sys.path.insert(0, str(REPO_ROOT))

from reports.research_report import build_report as rb

SOURCE = ROOT / "POLICY_BRIEF.md"
OUT_PDF = ROOT / "Policy_Brief.pdf"

TITLE = "Niagara Succession Signal | Policy Brief"
CHALLENGE = "DataraFlow Founder Challenge 2026 | DF-FC-2026-001"


def make_brief_styles():
    shared = rb.make_styles()
    bold = rb.BODY + ("-Bold" if rb.UNICODE_FONT else "")
    italic = rb.BODY + ("-Italic" if rb.UNICODE_FONT else "")

    shared["body"] = ParagraphStyle(
        "brief_body", parent=shared["body"],
        fontSize=8.2, leading=10.1, spaceAfter=3.2
    )
    shared["H1"] = ParagraphStyle(
        "brief_H1", parent=shared["H1"],
        fontName=bold, fontSize=15, leading=17,
        spaceBefore=0, spaceAfter=5,
        textColor=colors.HexColor("#14588c")
    )
    shared["H2"] = ParagraphStyle(
        "brief_H2", parent=shared["H2"],
        fontName=bold, fontSize=10.2, leading=12,
        spaceBefore=6, spaceAfter=2.5,
        textColor=colors.HexColor("#14588c")
    )
    shared["H3"] = ParagraphStyle(
        "brief_H3", parent=shared["H3"],
        fontName=bold, fontSize=8.7, leading=10.2,
        spaceBefore=3.5, spaceAfter=1.5
    )
    shared["H4"] = ParagraphStyle(
        "brief_H4", parent=shared["H4"],
        fontName=italic, fontSize=8.3, leading=9.8,
        spaceBefore=3, spaceAfter=1.5
    )
    shared["brief_meta"] = ParagraphStyle(
        "brief_meta", parent=shared["body"],
        fontSize=7.4, leading=8.8, spaceAfter=1.5,
        textColor=colors.HexColor("#444444")
    )
    return shared


def page_furniture(canvas, doc):
    canvas.saveState()
    width, height = A4
    canvas.setStrokeColor(colors.HexColor("#bbbbbb"))
    canvas.setLineWidth(0.35)
    canvas.line(1.45 * cm, 1.05 * cm, width - 1.45 * cm, 1.05 * cm)
    canvas.setFont(rb.BODY, 7)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawString(
        1.45 * cm, 0.72 * cm,
        "DF-FC-2026-001 | Niagara Succession Signal | Draft for review"
    )
    canvas.drawRightString(width - 1.45 * cm, 0.72 * cm, f"Page {doc.page}")
    canvas.restoreState()


def main():
    if not SOURCE.exists():
        raise FileNotFoundError(f"Policy brief not found: {SOURCE}")

    rb.register_fonts()
    styles = make_brief_styles()
    text = SOURCE.read_text(encoding="utf-8-sig").replace("\ufeff", "")

    md = MarkdownIt("commonmark", {"html": False}).enable("strikethrough")
    tree = SyntaxTreeNode(md.parse(text))
    nodes = list(tree.children)

    story = []
    for index, node in enumerate(nodes):
        if node.type == "heading" and node.tag == "h1":
            story.append(Paragraph(
                rb.inline_markup(node.children[0]), styles["H1"]
            ))
        elif node.type == "paragraph" and index < 8:
            story.append(Paragraph(
                rb.inline_markup(node.children[0]), styles["brief_meta"]
            ))
        else:
            converter = rb.Converter(
                styles, ROOT, A4[0] - 2.9 * cm
            )
            story.extend(converter.block(node, 0))

    doc = BaseDocTemplate(
        str(OUT_PDF),
        pagesize=A4,
        leftMargin=1.45 * cm,
        rightMargin=1.45 * cm,
        topMargin=1.15 * cm,
        bottomMargin=1.35 * cm,
        title=TITLE,
        author="DataraFlow Founder Challenge 2026",
        subject=CHALLENGE
    )

    doc.addPageTemplates([
        PageTemplate(
            id="brief",
            frames=[
                Frame(
                    doc.leftMargin, doc.bottomMargin,
                    doc.width, doc.height,
                    id="brief-frame"
                )
            ],
            onPage=page_furniture
        )
    ])

    doc.build(story)

    try:
        from pypdf import PdfReader
        page_count = len(PdfReader(str(OUT_PDF)).pages)
    except ImportError:
        data_check = OUT_PDF.read_bytes()
        page_count = len(re.findall(rb"/Type\s*/Page\b", data_check))

    data = OUT_PDF.read_bytes()
    print("\nPolicy brief PDF build successful.")
    print("Source:", SOURCE)
    print("Output:", OUT_PDF)
    print(f"Size: {len(data) / 1024:.1f} KB")
    print("Pages:", page_count)
    print("SHA-256:", hashlib.sha256(data).hexdigest())

    if page_count > 2:
        print("WARNING: PDF exceeds the two-page target.")
    else:
        print("Two-page target: achieved.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
