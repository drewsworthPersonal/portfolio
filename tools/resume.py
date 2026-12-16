"""Build public/Andrew Velazquez resume.pdf on US Letter, one page, 0.75 inch margins.

Run: python tools/resume.py
"""
from pathlib import Path

from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_RIGHT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import inch
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Flowable, Frame, KeepTogether, ListFlowable, ListItem,
                                PageTemplate, Paragraph, Spacer, Table, TableStyle)

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "public" / "Andrew Velazquez resume.pdf"
NAME = "Andrew Velazquez"

FONTS = Path("C:/Windows/Fonts")
pdfmetrics.registerFont(TTFont("Cal", str(FONTS / "calibri.ttf")))
pdfmetrics.registerFont(TTFont("Cal-B", str(FONTS / "calibrib.ttf")))
pdfmetrics.registerFont(TTFont("Cal-I", str(FONTS / "calibrii.ttf")))
pdfmetrics.registerFont(TTFont("Cal-BI", str(FONTS / "calibriz.ttf")))
pdfmetrics.registerFontFamily("Cal", normal="Cal", bold="Cal-B", italic="Cal-I", boldItalic="Cal-BI")

NAVY = HexColor("#1F3864")
GREY = HexColor("#404040")
MARGIN = 0.75 * inch
PAGE_W, PAGE_H = LETTER
FRAME_W = PAGE_W - 2 * MARGIN

body = ParagraphStyle("body", fontName="Cal", fontSize=10, leading=11.9)
right = ParagraphStyle("right", parent=body, alignment=TA_RIGHT)
note = ParagraphStyle("note", parent=body, textColor=GREY)
title = ParagraphStyle("title", fontName="Cal-B", fontSize=18, leading=22, alignment=TA_CENTER, textColor=NAVY)
centre = ParagraphStyle("centre", parent=body, alignment=TA_CENTER)
head = ParagraphStyle("head", fontName="Cal-B", fontSize=11, leading=13, textColor=NAVY)


class Rule(Flowable):
    def __init__(self, width):
        super().__init__()
        self.width, self.height = width, 1

    def draw(self):
        self.canv.setStrokeColor(NAVY)
        self.canv.setLineWidth(0.6)
        self.canv.line(0, 0, self.width, 0)


def section(text):
    return [Spacer(1, 5), Paragraph(text.upper(), head), Spacer(1, 1), Rule(FRAME_W), Spacer(1, 3)]


def row(left, right_text, style=body, right_share=0.24):
    """Left text with a right-aligned date, widths computed from the frame."""
    right_w = FRAME_W * right_share
    t = Table([[Paragraph(left, style), Paragraph(right_text, right)]], colWidths=[FRAME_W - right_w, right_w])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("VALIGN", (0, 0), (-1, -1), "TOP")]))
    return t


def bullets(items):
    return ListFlowable([ListItem(Paragraph(i, body), leftIndent=14, value="•") for i in items],
                        bulletType="bullet", start="•", leftIndent=14, bulletFontName="Cal", bulletFontSize=10,
                        spaceBefore=1)


SKILLS = [
    ("Languages", "Python, TypeScript, JavaScript, SQL (PostgreSQL, BigQuery), PHP, Java, HTML, CSS"),
    ("AI and agents", "Claude API, Claude Code (plugins, hooks, skills), MCP servers, LLM evals, local LLMs (llama.cpp, "
                      "Ollama), LoRA fine-tuning, LiteLLM, Langfuse, pgvector, RAG, n8n"),
    ("Cloud and data", "GCP (Cloud Run, Cloud SQL, BigQuery, Cloud KMS, Secret Manager), Terraform, Firebase, Docker, "
                       "PostgreSQL row-level security, Workload Identity Federation"),
    ("Frameworks and tools", "React, Node.js, FastAPI, Next.js, Laravel, Vite, GitHub Actions CI/CD, EDI X12, Twilio, "
                             "OpenTelemetry, Vitest, pytest"),
]

GH_POINTS = [
    "Built Bravo Accounting, the company's in-house payables and receivables system, live in one day with 1,047 tests; "
    "it took over carrier pay from an outside service, with sealed bank details, an audit log and three-person release.",
    "Run Data Dump, an LLM pipeline that reads ops chat, email and documents into verified TMS records (about 89,700 "
    "documents); moved it to local models with eval-gated LoRA fine-tunes: F1 up from 0.90 to 0.952, model spend to zero.",
    "Built BRAIN, an hourly unattended Claude routine that merges pull requests across five production apps only when "
    "every check passes; merged more than 1,600 pull requests since June.",
    "Top committer on the company TMS (480+ merged PRs): payables QC gate, claims and fees, a role-scoped Claude "
    "connector for every user, and first-load code cut from 782 KB to 341 KB.",
    "Built Bastion, an on-site AI stack (model relay, LiteLLM, Langfuse, pgvector, MCP knowledge server), and Watchtower, "
    "monitoring with SLOs and feature-use tracking for 9 services.",
    "Co-teach Bravo Builders, a Claude Code plugin and five-week course where operations staff ship changes through "
    "draft PRs; the first class shipped four tools to production.",
    "Built Supplier Bridge, sealed-bid freight procurement live with 6 external companies; cut server latency over 88%.",
]


def story():
    s = [
        Paragraph("ANDREW VELAZQUEZ", title),
        Spacer(1, 2),
        Paragraph("San Antonio, TX&nbsp;&nbsp;|&nbsp;&nbsp;(210) 589-9862&nbsp;&nbsp;|&nbsp;&nbsp;"
                  "velazquezandrew27@gmail.com", centre),
        Paragraph("linkedin.com/in/drewsworth&nbsp;&nbsp;|&nbsp;&nbsp;github.com/drewsworthh&nbsp;&nbsp;|"
                  "&nbsp;&nbsp;drewsworth.dev", centre),
    ]
    s += section("Summary")
    s.append(Paragraph("Lead engineer for a 24/7 freight brokerage, building production AI and the apps it runs on: document AI "
                       "on local models, in-house accounting, MCP servers, and agent workflows with evals and guardrails.", body))
    s += section("Technical skills")
    s += [Paragraph(f"<b>{k}:</b> {v}", body) for k, v in SKILLS]
    s += section("Professional experience")
    s += [row("<b>GH Logistics LLC</b>", "San Antonio, TX"),
          row("<i>Logistics Software and AI Engineer</i>", "Jun 2026 to Present"),
          Paragraph("Own the company's apps end to end; lead two developers and three IT staff; weekly reports to the president", note),
          bullets(GH_POINTS),
          Spacer(1, 4),
          row("<b>Ventura Telephone</b>", "San Antonio, TX"),
          row("<i>Software Developer I</i>", "Sep 2024 to Feb 2025"),
          row("<i>Software Development Assistant</i>", "Feb 2024 to Sep 2024"),
          bullets(["Built job navigation and payroll web apps and REST APIs for an AT&amp;T contractor (Laravel, PHP, "
                   "JavaScript, MySQL); optimized databases and modernized legacy code."])]
    s += section("Projects")
    s.append(KeepTogether([
        row("<b>AQUA, natural-language-to-SQL assistant</b>&nbsp;&nbsp;|&nbsp;&nbsp;Rowdy Hacks 2026 (24 hours, team of "
            "3)&nbsp;&nbsp;|&nbsp;&nbsp;aqua-ai.us", "Oct 2026", right_share=0.12),
        bullets(["Main backend developer: built a Python NL2SQL engine on Gemini 3.5 Flash-Lite with a self-hosted "
                 "qwen3:8b (Ollama) fallback, returning SQL, live results, and charts from TigerData PostgreSQL.",
                 "Grounded queries with gemini-embedding-2 retrieval, reaching about 80% accuracy at about 5 seconds "
                 "per answer; set up the Ubuntu server for the self-hosted model."]),
    ]))
    s.append(Spacer(1, 3))
    s.append(KeepTogether([
        row("<b>Open demos for clients</b>&nbsp;&nbsp;|&nbsp;&nbsp;github.com/drewsworthPersonal", "Dec 2026",
            right_share=0.12),
        bullets(["Four runnable builds on sample data, each with tests: an MCP server for order data with confirmed "
                 "writes and an audit log, an n8n lead qualifier, a freight document chaser, and a backhaul matcher."]),
    ]))
    s += section("Education and certifications")
    s += [row("<b>University of Texas at San Antonio, B.S., Software Engineering</b>", "Expected May 2027"),
          row("<b>Northwest Vista College, A.S., Computer Science</b>", "Dec 2024"),
          Paragraph("Certifications: Google IT Automation with Python Professional Certificate&nbsp;&nbsp;·&nbsp;&nbsp;"
                    "C++ Programming Occupational Skills Certificate", body)]
    return s


def main():
    doc = BaseDocTemplate(str(OUT), pagesize=LETTER, leftMargin=MARGIN, rightMargin=MARGIN, topMargin=MARGIN,
                          bottomMargin=MARGIN, title=f"{NAME} resume", author=NAME, creator=NAME, producer=NAME,
                          subject="Resume")
    frame = Frame(MARGIN, MARGIN, FRAME_W, PAGE_H - 2 * MARGIN, leftPadding=0, rightPadding=0, topPadding=0,
                  bottomPadding=0)
    pages = []
    doc.addPageTemplates([PageTemplate(frames=[frame], onPage=lambda c, d: pages.append(d.page))])
    doc.build(story())
    if len(pages) != 1:
        raise SystemExit(f"Resume runs to {len(pages)} pages; trim a bullet.")
    print(f"Wrote {OUT}")


if __name__ == "__main__":
    main()
