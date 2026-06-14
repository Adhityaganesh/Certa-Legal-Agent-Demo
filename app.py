"""
Legal Document Analysis Agent — Streamlit UI
Run with: streamlit run app.py
"""

import os
import json
import tempfile
import time
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv

load_dotenv()

# ─────────────────────────────────────────────────────────────────────────────
# Page config
# ─────────────────────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Legal Agent",
    page_icon="⚖️",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ─────────────────────────────────────────────────────────────────────────────
# CSS
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<style>
/* ════════════════ SIDEBAR (dark navy) ════════════════ */
[data-testid="stSidebar"] { background: #0f1b2d !important; }
[data-testid="stSidebar"] * { color: #e8edf5 !important; }
[data-testid="stSidebar"] .stAlert { background: #1a3a5c !important; border-color: #2d5a8e !important; }
[data-testid="stSidebar"] .stAlert * { color: #b6f0c8 !important; }
[data-testid="stSidebar"] .stButton > button {
    background: #1a3a5c !important; color: #e8edf5 !important;
    border: 1px solid #2d5a8e !important; border-radius: 8px; width: 100%; margin-top: 4px;
}
[data-testid="stSidebar"] .stButton > button:hover { background: #2d5a8e !important; }

/* ════════════════ HEADER BAR ════════════════ */
.header-bar {
    background: linear-gradient(90deg, #0f1b2d 0%, #1a3a5c 100%);
    padding: 22px 28px; border-radius: 12px; margin-bottom: 20px;
}
.header-bar h1 { color: #ffffff !important; font-size: 1.6rem; margin: 0 0 4px 0; font-weight: 700; }
.header-bar p  { color: #a0b4cc !important; font-size: 0.88rem; margin: 0; }

/* ════════════════ DOC PREVIEW CARDS ════════════════ */
.doc-card {
    background: #ffffff; border: 1px solid #e0e7ef;
    border-radius: 12px; padding: 18px 20px; margin-bottom: 14px;
    box-shadow: 0 2px 8px rgba(0,0,0,.06);
}
.doc-card:hover { box-shadow: 0 4px 16px rgba(0,0,0,.10); }

/* ════════════════ SEVERITY BADGES ════════════════ */
.badge {
    display: inline-block; padding: 2px 10px; border-radius: 20px;
    font-size: 0.75rem; font-weight: 700; letter-spacing: .4px;
}
.badge-CRITICAL { background: #fde8e8; color: #c0392b !important; }
.badge-HIGH     { background: #fef0e6; color: #d35400 !important; }
.badge-MEDIUM   { background: #fef9e7; color: #b7950b !important; }
.badge-LOW      { background: #e9f7ef; color: #1e8449 !important; }

/* ════════════════ ROUTING PILLS ════════════════ */
.route-pill { display: inline-block; padding: 4px 14px; border-radius: 20px; font-weight: 700; font-size: 0.8rem; }
.route-Partner            { background: #fde8e8; color: #922b21 !important; }
.route-Senior\\ Associate { background: #fef0e6; color: #9c640c !important; }
.route-Junior\\ Associate { background: #fef9e7; color: #7d6608 !important; }
.route-Law\\ Intern        { background: #e9f7ef; color: #145a32 !important; }

/* ════════════════ SECTION TITLES ════════════════ */
.section-title {
    font-size: 0.75rem; font-weight: 700; letter-spacing: 1.2px;
    text-transform: uppercase; color: #6b7c93;
    margin: 18px 0 8px; border-bottom: 1px solid #e8edf5; padding-bottom: 4px;
}

/* ════════════════ PROGRESS STEPS ════════════════ */
.step-row {
    display: flex; align-items: center; gap: 10px;
    padding: 8px 14px; border-radius: 8px; margin-bottom: 6px;
    font-size: 0.88rem; border: 1px solid #e0e7ef; background: #ffffff;
}
.step-done { color: #27ae60 !important; background: #f0faf4; border-color: #a8e6c0; }
.step-run  { color: #2980b9 !important; background: #f0f7ff; border-color: #a8d0f0; }
.step-wait { color: #8395a7 !important; }

/* ════════════════ SUMMARY BANNER ════════════════ */
.summary-banner {
    background: #f0f4ff; border-left: 4px solid #3b5bdb;
    border-radius: 8px; padding: 14px 18px; margin-bottom: 16px;
}
.summary-headline { font-size: 1rem; font-weight: 700; color: #1a2332; margin-bottom: 6px; }
.summary-body     { font-size: 0.9rem; color: #2d3748; line-height: 1.6; }
.summary-concern  {
    margin-top: 10px; padding: 8px 12px; border-radius: 6px;
    background: #fff3cd; font-size: 0.85rem; color: #7d4e00; font-weight: 600;
}

/* ════════════════ CLAUSE QUOTE & FIX ════════════════ */
.clause-quote {
    background: #f8f9fa; border-left: 3px solid #adb5bd;
    border-radius: 4px; padding: 8px 12px; margin: 6px 0;
    font-size: 0.82rem; font-style: italic; color: #495057;
    white-space: pre-wrap; word-break: break-word;
}
.suggested-fix {
    background: #e8f5e9; border-left: 3px solid #2e7d32;
    border-radius: 4px; padding: 10px 14px; margin-top: 8px;
    font-size: 0.83rem; color: #1a2332;
    white-space: pre-wrap; word-break: break-word; font-family: monospace;
}
.fix-label {
    font-size: 0.72rem; font-weight: 700; color: #2e7d32;
    text-transform: uppercase; letter-spacing: 0.5px; margin-bottom: 4px;
}

/* ════════════════ CONFLICT CARD ════════════════ */
.conflict-card {
    background: #fff8f8; border-left: 4px solid #e74c3c;
    border-radius: 8px; padding: 12px 16px; margin-bottom: 10px;
}

/* ════════════════ FIELD TABLE ════════════════ */
.field-row { display: flex; padding: 6px 0; border-bottom: 1px solid #f0f4f8; font-size: 0.88rem; }
.field-key { width: 220px; color: #6b7c93; font-weight: 600; flex-shrink: 0; }
.field-val { color: #1a2332; }
</style>
""", unsafe_allow_html=True)


# ─────────────────────────────────────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────────────────────────────────────
SEVERITY_ORDER = {"CRITICAL": 0, "HIGH": 1, "MEDIUM": 2, "LOW": 3}

def parse_json_block(text: str) -> dict | list | None:
    """Extract the first valid JSON object/array from a string."""
    if not text:
        return None
    text = text.strip()

    # Strip markdown code fences (```json ... ``` or ``` ... ```)
    import re
    fence_match = re.search(r'```(?:json)?\s*(\{[\s\S]*?\}|\[[\s\S]*?\])\s*```', text)
    if fence_match:
        try:
            return json.loads(fence_match.group(1))
        except json.JSONDecodeError:
            pass

    # Try raw parse first
    try:
        return json.loads(text)
    except Exception:
        pass

    # Walk the string to find the outermost JSON object/array
    for start_char, end_char in [('{', '}'), ('[', ']')]:
        start = text.find(start_char)
        if start == -1:
            continue
        depth = 0
        for i, ch in enumerate(text[start:], start):
            if ch == start_char:
                depth += 1
            elif ch == end_char:
                depth -= 1
                if depth == 0:
                    try:
                        return json.loads(text[start:i+1])
                    except json.JSONDecodeError:
                        break
    return None


def badge(severity: str) -> str:
    sev = severity.upper() if severity else "LOW"
    return f'<span class="badge badge-{sev}">{sev}</span>'


def file_icon(ext: str) -> str:
    return {"pdf": "📄", "docx": "📝", "txt": "📃", "pptx": "📊", "xlsx": "📋"}.get(
        ext.lower().lstrip("."), "📎"
    )


# ─────────────────────────────────────────────────────────────────────────────
# Client memo PDF generator
# ─────────────────────────────────────────────────────────────────────────────
def build_memo_pdf(fname: str, data: dict) -> bytes:
    """Renders the client_memo + analysis data into a professional PDF memo."""
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import cm
    from reportlab.lib import colors
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY, TA_LEFT
    from reportlab.platypus import (SimpleDocTemplate, Paragraph, Spacer,
                                    HRFlowable, Table, TableStyle, KeepTogether)
    import io
    from datetime import date

    buf = io.BytesIO()
    doc = SimpleDocTemplate(buf, pagesize=A4,
                            leftMargin=2.5*cm, rightMargin=2.5*cm,
                            topMargin=2.5*cm, bottomMargin=2.5*cm)

    NAV  = colors.HexColor("#0f1b2d")
    BLUE = colors.HexColor("#1a3a5c")
    RED  = colors.HexColor("#c0392b")
    ORG  = colors.HexColor("#d35400")
    YEL  = colors.HexColor("#b7950b")
    GRN  = colors.HexColor("#1e8449")
    GRY  = colors.HexColor("#6b7c93")
    LBL  = colors.HexColor("#2e7d32")

    sev_colors = {"CRITICAL": RED, "HIGH": ORG, "MEDIUM": YEL, "LOW": GRN}

    styles = getSampleStyleSheet()
    def S(name, **kw):
        return ParagraphStyle(name, parent=styles["Normal"], **kw)

    firm_style    = S("firm",    fontSize=18, fontName="Helvetica-Bold",
                      textColor=colors.white, alignment=TA_CENTER)
    sub_style     = S("sub",     fontSize=9,  textColor=colors.HexColor("#a0b4cc"),
                      alignment=TA_CENTER, spaceAfter=4)
    title_style   = S("title",   fontSize=14, fontName="Helvetica-Bold",
                      textColor=colors.white, alignment=TA_CENTER, spaceAfter=0)
    meta_style    = S("meta",    fontSize=9,  textColor=GRY, spaceAfter=3)
    body_style    = S("body",    fontSize=10, leading=16, spaceAfter=10,
                      alignment=TA_JUSTIFY)
    section_style = S("sec",     fontSize=9,  fontName="Helvetica-Bold",
                      textColor=GRY, spaceBefore=14, spaceAfter=4)
    field_k_style = S("fk",      fontSize=9,  fontName="Helvetica-Bold", textColor=GRY)
    field_v_style = S("fv",      fontSize=9,  textColor=colors.HexColor("#1a2332"))
    flag_d_style  = S("flagd",   fontSize=9,  fontName="Helvetica-Bold",
                      textColor=colors.HexColor("#1a2332"), spaceAfter=2)
    flag_s_style  = S("flags",   fontSize=8,  textColor=GRY, spaceAfter=2)
    fix_style     = S("fix",     fontSize=8,  fontName="Courier",
                      textColor=colors.HexColor("#1a2332"),
                      backColor=colors.HexColor("#e8f5e9"),
                      leftIndent=8, rightIndent=8, spaceBefore=4, spaceAfter=6,
                      leading=12)
    disc_style    = S("disc",    fontSize=7.5, textColor=GRY, leading=11,
                      alignment=TA_JUSTIFY)

    story = []

    # ── Letterhead ────────────────────────────────────────────
    header_data = [[Paragraph("LEGAL REVIEW MEMORANDUM", title_style)]]
    header_table = Table(header_data, colWidths=[16*cm])
    header_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), NAV),
        ("TOPPADDING",    (0,0), (-1,-1), 14),
        ("BOTTOMPADDING", (0,0), (-1,-1), 6),
    ]))
    story.append(header_table)

    sub_data = [[Paragraph("PRIVILEGED &amp; CONFIDENTIAL  ·  NOT FOR CIRCULATION", sub_style)]]
    sub_table = Table(sub_data, colWidths=[16*cm])
    sub_table.setStyle(TableStyle([
        ("BACKGROUND", (0,0), (-1,-1), BLUE),
        ("TOPPADDING",    (0,0), (-1,-1), 6),
        ("BOTTOMPADDING", (0,0), (-1,-1), 8),
    ]))
    story.append(sub_table)
    story.append(Spacer(1, 0.5*cm))

    # ── Memo header block ─────────────────────────────────────
    doc_type  = data.get("document_type") or "Legal Document"
    parties   = data.get("parties") or {}
    routing   = data.get("routing") or {}
    memo      = data.get("client_memo") or {}

    meta_rows = [
        ("TO",      "Client / Addressee"),
        ("FROM",    "Legal Document Analysis Team"),
        ("DATE",    date.today().strftime("%d %B %Y")),
        ("RE",      f"Review of {doc_type} — {fname}"),
        ("ROUTED",  f"{routing.get('route_to','—')}  |  Urgency: {routing.get('urgency','—')}"),
    ]
    meta_table_data = [
        [Paragraph(k, field_k_style), Paragraph(v, field_v_style)]
        for k, v in meta_rows
    ]
    meta_table = Table(meta_table_data, colWidths=[2.5*cm, 13.5*cm])
    meta_table.setStyle(TableStyle([
        ("VALIGN",        (0,0), (-1,-1), "TOP"),
        ("LINEBELOW",     (0,-1), (-1,-1), 0.5, colors.HexColor("#e0e7ef")),
        ("BOTTOMPADDING", (0,0), (-1,-1), 4),
        ("TOPPADDING",    (0,0), (-1,-1), 4),
    ]))
    story.append(meta_table)
    story.append(Spacer(1, 0.4*cm))
    story.append(HRFlowable(width="100%", thickness=1.5, color=NAV))
    story.append(Spacer(1, 0.4*cm))

    # ── Introduction ──────────────────────────────────────────
    if memo.get("introduction"):
        story.append(Paragraph("INTRODUCTION", section_style))
        story.append(Paragraph(memo["introduction"], body_style))

    # ── Parties ───────────────────────────────────────────────
    if parties:
        story.append(Paragraph("PARTIES", section_style))
        p_rows = [[Paragraph(k.replace("_"," ").title(), field_k_style),
                   Paragraph(str(v), field_v_style)]
                  for k, v in parties.items() if v]
        pt = Table(p_rows, colWidths=[3.5*cm, 12.5*cm])
        pt.setStyle(TableStyle([
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("BOTTOMPADDING", (0,0), (-1,-1), 3),
        ]))
        story.append(pt)
        story.append(Spacer(1, 0.2*cm))

    # ── Key fields ────────────────────────────────────────────
    kf = data.get("key_fields") or {}
    if isinstance(kf, str):
        kf = parse_json_block(kf) or {}
    present = {k: v for k, v in kf.items()
               if v and str(v).lower() not in ("null", "none", "")}
    if present:
        story.append(Paragraph("KEY TERMS", section_style))
        kf_rows = [[Paragraph(k.replace("_"," ").title(), field_k_style),
                    Paragraph(str(v), field_v_style)]
                   for k, v in present.items()]
        kft = Table(kf_rows, colWidths=[4.5*cm, 11.5*cm])
        kft.setStyle(TableStyle([
            ("VALIGN", (0,0), (-1,-1), "TOP"),
            ("BOTTOMPADDING", (0,0), (-1,-1), 3),
            ("ROWBACKGROUNDS", (0,0), (-1,-1),
             [colors.white, colors.HexColor("#f7f9fc")]),
        ]))
        story.append(kft)
        story.append(Spacer(1, 0.2*cm))

    # ── Issues narrative ──────────────────────────────────────
    if memo.get("issues_narrative"):
        story.append(Paragraph("ISSUES IDENTIFIED", section_style))
        story.append(Paragraph(memo["issues_narrative"], body_style))

    # ── Flags detail ──────────────────────────────────────────
    flags_raw = data.get("flags") or []
    if isinstance(flags_raw, dict):
        flags_raw = flags_raw.get("flags") or []
    sorted_flags = sorted(
        [f for f in flags_raw if isinstance(f, dict)],
        key=lambda f: {"CRITICAL":0,"HIGH":1,"MEDIUM":2,"LOW":3}.get(
            f.get("severity","LOW").upper(), 99)
    )
    if sorted_flags:
        story.append(Paragraph("FLAGS &amp; SUGGESTED FIXES", section_style))
        for i, fl in enumerate(sorted_flags, 1):
            sev   = fl.get("severity","LOW").upper()
            col   = sev_colors.get(sev, GRY)
            desc  = fl.get("description","")
            ref   = fl.get("law_reference") or fl.get("indian_law_reference") or ""
            loc   = fl.get("clause_location") or ""
            fix   = fl.get("suggested_fix") or ""

            sev_para = Paragraph(
                f'<font color="#{col.hexval()[2:]}"><b>[{sev}]</b></font>  {desc}',
                flag_d_style)
            block = [sev_para]
            if ref:
                block.append(Paragraph(f"Ref: {ref}", flag_s_style))
            if loc:
                block.append(Paragraph(f'In document: "<i>{loc}</i>"', flag_s_style))
            if fix:
                block.append(Paragraph("Suggested Fix:", flag_s_style))
                block.append(Paragraph(fix.replace("\n", "<br/>"), fix_style))

            story.append(KeepTogether(block))
            if i < len(sorted_flags):
                story.append(HRFlowable(width="100%", thickness=0.5,
                                        color=colors.HexColor("#e0e7ef")))

    story.append(Spacer(1, 0.4*cm))

    # ── Recommendations ───────────────────────────────────────
    if memo.get("recommendations"):
        story.append(HRFlowable(width="100%", thickness=1.5, color=NAV))
        story.append(Spacer(1, 0.3*cm))
        story.append(Paragraph("RECOMMENDATIONS", section_style))
        story.append(Paragraph(memo["recommendations"], body_style))

    # ── Disclaimer ────────────────────────────────────────────
    story.append(Spacer(1, 0.5*cm))
    story.append(HRFlowable(width="100%", thickness=0.5,
                             color=colors.HexColor("#e0e7ef")))
    story.append(Spacer(1, 0.2*cm))
    disc = memo.get("disclaimer") or (
        "This memorandum has been prepared solely for the purposes of internal "
        "legal review and client advisory. It does not constitute legal advice "
        "and should not be relied upon as such without independent verification "
        "by qualified legal counsel. All information is privileged and confidential."
    )
    story.append(Paragraph(disc, disc_style))

    doc.build(story)
    return buf.getvalue()


# ─────────────────────────────────────────────────────────────────────────────
# Agent initialisation (cached per session so we don't re-create on every run)
# ─────────────────────────────────────────────────────────────────────────────
@st.cache_resource(show_spinner=False)
def init_agent():
    from langchain_groq import ChatGroq
    import tools as tools_module

    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        return None, None, None

    llm = ChatGroq(
        model="llama-3.3-70b-versatile",
        temperature=0,
        max_tokens=4096,
        api_key=api_key,
    )
    tools_module.set_llm(llm)
    return None, tools_module, llm


# ─────────────────────────────────────────────────────────────────────────────
# Live-logging callback
# ─────────────────────────────────────────────────────────────────────────────
class StreamlitLogHandler:
    """
    LangChain callback handler that renders a live, detailed agent trace
    inside a Streamlit placeholder.
    """

    TOOL_LABELS = {
        "web_search":                      "🌐 Web search",
        "classify_document":               "🔍 Classify document type",
        "summarise_document":              "📝 Write plain-English summary",
        "extract_fields":                  "🗂  Extract key fields & clauses",
        "flag_issues":                     "🚩 Flag risks & draft fixes",
        "detect_cross_document_conflicts": "⚡ Cross-document conflict check",
        "route_document":                  "📬 Route to reviewer",
        "draft_client_memo":               "📄 Draft client memo",
    }

    def __init__(self, log_placeholder):
        self._placeholder  = log_placeholder
        self._entries: list[dict] = []
        self._llm_calls    = 0
        self._tool_calls   = 0

    # ── helpers ──────────────────────────────────────────────────────────────

    def _truncate(self, text: str, n: int = 120) -> str:
        s = str(text).replace("\n", " ").strip()
        return s[:n] + "…" if len(s) > n else s

    def _render(self):
        header = (
            f'<div style="font-size:.75rem;color:#6b7c93;margin-bottom:8px">'
            f'🤖 <b>Agent trace</b> &nbsp;·&nbsp; '
            f'{self._llm_calls} LLM call{"s" if self._llm_calls != 1 else ""} &nbsp;·&nbsp; '
            f'{self._tool_calls} tool call{"s" if self._tool_calls != 1 else ""}'
            f'</div>'
        )
        lines = [header]
        for e in self._entries:
            kind = e["kind"]
            if kind == "tool_start":
                lines.append(
                    f'<div class="step-row step-run">'
                    f'⏳ &nbsp;<b>{e["label"]}</b>'
                    f'<span style="color:#8395a7;font-size:.8rem"> &nbsp;→ input: {e["input_preview"]}</span>'
                    f'</div>'
                )
            elif kind == "tool_done":
                lines.append(
                    f'<div class="step-row step-done">'
                    f'✅ &nbsp;<b>{e["label"]}</b>'
                    f'<span style="color:#8395a7;font-size:.8rem"> &nbsp;({e["elapsed"]}) &nbsp;← {e["output_preview"]}</span>'
                    f'</div>'
                )
            elif kind == "tool_error":
                lines.append(
                    f'<div class="step-row" style="background:#fff5f5;border-color:#fca5a5">'
                    f'❌ &nbsp;<b>{e["label"]}</b>'
                    f'<span style="color:#c0392b;font-size:.8rem"> &nbsp;{e["error"]}</span>'
                    f'</div>'
                )
            elif kind == "llm_thinking":
                lines.append(
                    f'<div class="step-row step-wait" style="font-style:italic">'
                    f'🤔 &nbsp;LLM reasoning &nbsp;<span style="color:#aaa;font-size:.78rem">(call #{self._llm_calls})</span>'
                    f'</div>'
                )
            elif kind == "llm_decision":
                lines.append(
                    f'<div class="step-row" style="background:#f8f9ff;border-color:#c7d2fe;font-size:.83rem">'
                    f'💬 &nbsp;{e["text"]}'
                    f'</div>'
                )
            elif kind == "error":
                lines.append(
                    f'<div class="step-row" style="color:#c0392b">'
                    f'❌ &nbsp;{e["text"]}'
                    f'</div>'
                )
        self._placeholder.markdown(
            '<div style="margin:8px 0">' + "\n".join(lines) + "</div>",
            unsafe_allow_html=True,
        )

    # ── LangChain callbacks ───────────────────────────────────────────────────

    def on_tool_start(self, serialized, input_str, **kwargs):
        name  = (serialized or {}).get("name", "unknown_tool")
        label = self.TOOL_LABELS.get(name, f"🔧 {name}")
        inp   = self._truncate(input_str, 100)
        self._tool_calls += 1
        print(f"  ⏳ [{self._tool_calls}] TOOL → {name}  |  input: {inp}", flush=True)
        # Replace any existing pending entry for same tool (avoid duplicates)
        self._entries = [e for e in self._entries if not (e["kind"] == "tool_start" and e["_name"] == name)]
        self._entries.append({
            "kind": "tool_start", "label": label,
            "input_preview": inp, "_name": name, "_start": time.time()
        })
        self._render()

    def on_tool_end(self, output, **kwargs):
        for i in range(len(self._entries) - 1, -1, -1):
            e = self._entries[i]
            if e["kind"] == "tool_start":
                elapsed = time.time() - e.get("_start", time.time())
                out_preview = self._truncate(str(output), 120)
                print(f"  ✅ TOOL ← {e['_name']}  ({elapsed:.1f}s)  output: {out_preview}", flush=True)
                self._entries[i] = {
                    "kind": "tool_done", "label": e["label"],
                    "elapsed": f"{elapsed:.1f}s", "output_preview": out_preview,
                    "_name": e["_name"]
                }
                break
        self._render()

    def on_tool_error(self, error, **kwargs):
        for i in range(len(self._entries) - 1, -1, -1):
            e = self._entries[i]
            if e["kind"] == "tool_start":
                print(f"  ❌ TOOL ERROR ← {e['_name']}: {error}", flush=True)
                self._entries[i] = {
                    "kind": "tool_error", "label": e["label"],
                    "error": self._truncate(str(error), 140), "_name": e["_name"]
                }
                break
        self._render()

    def on_llm_start(self, serialized, prompts, **kwargs):
        self._llm_calls += 1
        model = (serialized or {}).get("name", "llm")
        print(f"  🤔 LLM #{self._llm_calls} → {model}", flush=True)
        # Remove stale thinking entry; add fresh one
        self._entries = [e for e in self._entries if e["kind"] != "llm_thinking"]
        self._entries.append({"kind": "llm_thinking"})
        self._render()

    def on_llm_end(self, response, **kwargs):
        # Remove the "thinking" spinner; show the decision text if available
        self._entries = [e for e in self._entries if e["kind"] != "llm_thinking"]
        try:
            text = response.generations[0][0].text.strip()
            # Show only the first non-empty line (usually the tool-call decision)
            first_line = next((l.strip() for l in text.splitlines() if l.strip()), "")
            if first_line:
                decision = self._truncate(first_line, 160)
                print(f"  💬 LLM decided: {decision}", flush=True)
                self._entries.append({"kind": "llm_decision", "text": decision})
        except Exception:
            pass
        self._render()

    def on_llm_error(self, error, **kwargs):
        self._entries = [e for e in self._entries if e["kind"] != "llm_thinking"]
        print(f"  ❌ LLM ERROR: {error}", flush=True)
        self._entries.append({"kind": "error", "text": f"LLM error: {error}"})
        self._render()

    def __getattr__(self, name):
        return lambda *a, **kw: None


# ─────────────────────────────────────────────────────────────────────────────
# Run analysis for one file
# ─────────────────────────────────────────────────────────────────────────────
def run_analysis(file_path: str, agent, tools_module, log_placeholder=None) -> dict:
    from loader import load_document

    file_name = Path(file_path).name
    doc_text  = load_document(file_path)

    if doc_text.startswith("ERROR"):
        print(f"\n[ERROR] Could not load {file_name}: {doc_text}", flush=True)
        return {"file": file_name, "status": "ERROR", "error": doc_text}

    print(f"\n{'='*60}", flush=True)
    print(f"  ANALYSING: {file_name}  ({len(doc_text)} chars)", flush=True)
    print(f"{'='*60}", flush=True)

    if log_placeholder:
        log_placeholder.markdown(
            '<div class="step-row step-run">⏳ &nbsp;<b>Analysing document…</b></div>',
            unsafe_allow_html=True,
        )

    data = tools_module.analyse_document(doc_text, file_name)

    if "error" in data:
        print(f"  ❌ Parse error: {data.get('error')}", flush=True)
        print(f"  RAW: {data.get('raw', '')}", flush=True)
        return {"file": file_name, "status": "ERROR", "error": data["error"]}

    print(f"  ✅ DONE: {file_name} — {data.get('document_type','?')}", flush=True)
    print(f"  Flags: {len(data.get('flags', []))}  Route: {data.get('routing',{}).get('route_to','?')}", flush=True)

    if log_placeholder:
        log_placeholder.markdown(
            '<div class="step-row step-done">✅ &nbsp;<b>Analysis complete</b></div>',
            unsafe_allow_html=True,
        )

    tools_module.DOCUMENT_STORE.append({
        "file_name": file_name,
        "document_type": data.get("document_type"),
        "parties": data.get("parties"),
    })

    return {"file": file_name, "status": "SUCCESS", "agent_output": json.dumps(data),
            "char_count": len(doc_text)}


# ─────────────────────────────────────────────────────────────────────────────
# Render one result card
# ─────────────────────────────────────────────────────────────────────────────
def render_result(result: dict, idx: int):
    fname = result["file"]
    ext   = Path(fname).suffix.lstrip(".")
    icon  = file_icon(ext)

    if result["status"] == "ERROR":
        with st.expander(f"{icon} {fname}  —  ❌ Error", expanded=True):
            st.error(result.get("error", "Unknown error"))
        return

    raw  = result.get("agent_output", "")
    data = parse_json_block(raw)

    # ── header ──────────────────────────────────────────────
    doc_type = "Unknown"
    parties  = {}
    if isinstance(data, dict):
        doc_type = data.get("document_type") or data.get("doc_type") or "Unknown"
        parties  = data.get("parties") or {}

    # Routing colour
    routing_raw  = (data or {}).get("routing") or {}
    if isinstance(routing_raw, str):
        routing_raw = parse_json_block(routing_raw) or {}
    route_to     = routing_raw.get("route_to", "—")
    urgency      = routing_raw.get("urgency", "")
    route_class  = route_to.replace(" ", "\\ ")

    flags_raw = (data or {}).get("flags") or []
    if isinstance(flags_raw, dict):
        flags_raw = flags_raw.get("flags") or []
    n_critical = sum(1 for f in flags_raw if isinstance(f, dict)
                     and f.get("severity", "").upper() == "CRITICAL")
    n_high     = sum(1 for f in flags_raw if isinstance(f, dict)
                     and f.get("severity", "").upper() == "HIGH")

    header_label = f"{icon}  **{fname}**  —  {doc_type}"
    if n_critical:
        header_label += f"  🔴 {n_critical} Critical"
    elif n_high:
        header_label += f"  🟠 {n_high} High"

    with st.expander(header_label, expanded=(idx == 0)):

        # ── Summary banner ────────────────────────────────────
        summary_text = (data or {}).get("summary") or ""
        if isinstance(summary_text, dict):
            summary_text = summary_text.get("summary") or summary_text.get("headline") or ""
        if summary_text:
            st.markdown(
                f'<div class="summary-banner">'
                f'<div class="summary-body">{summary_text}</div>'
                f'</div>',
                unsafe_allow_html=True,
            )

        col_left, col_right = st.columns([3, 1])

        with col_right:
            st.markdown("##### Routing")
            st.markdown(
                f'<span class="route-pill route-{route_class}">{route_to}</span>',
                unsafe_allow_html=True,
            )
            if urgency:
                st.caption(f"Urgency: **{urgency}**")
            if routing_raw.get("action_required"):
                st.caption(routing_raw["action_required"])

        with col_left:
            # ── Parties ───────────────────────────────────────
            if parties:
                st.markdown('<div class="section-title">Parties</div>', unsafe_allow_html=True)
                for k, v in parties.items():
                    if v:
                        st.markdown(
                            f'<div class="field-row"><div class="field-key">{k.replace("_"," ").title()}</div>'
                            f'<div class="field-val">{v}</div></div>',
                            unsafe_allow_html=True,
                        )

            # ── Key fields ────────────────────────────────────
            key_fields_raw = (data or {}).get("key_fields") or {}
            if isinstance(key_fields_raw, str):
                key_fields_raw = parse_json_block(key_fields_raw) or {}

            if key_fields_raw:
                st.markdown('<div class="section-title">Key Fields</div>', unsafe_allow_html=True)
                for k, v in key_fields_raw.items():
                    if v and v != "null":
                        label = k.replace("_", " ").title()
                        st.markdown(
                            f'<div class="field-row"><div class="field-key">{label}</div>'
                            f'<div class="field-val">{v}</div></div>',
                            unsafe_allow_html=True,
                        )

        # ── Indian acts ───────────────────────────────────────
        indian = {}
        kf = (data or {}).get("key_fields") or {}
        if isinstance(kf, str):
            kf = parse_json_block(kf) or {}
        if isinstance(kf, dict):
            indian = kf.get("indian_specific") or {}
        if isinstance(indian, str):
            indian = parse_json_block(indian) or {}

        acts = indian.get("references_indian_acts") or []
        if acts:
            st.markdown('<div class="section-title">Indian Acts Referenced</div>',
                        unsafe_allow_html=True)
            st.markdown("  •  ".join(acts))

        # ── Flags ─────────────────────────────────────────────
        if flags_raw:
            st.markdown('<div class="section-title">Flags, Risks & Suggested Fixes</div>',
                        unsafe_allow_html=True)
            sorted_flags = sorted(
                [f for f in flags_raw if isinstance(f, dict)],
                key=lambda f: SEVERITY_ORDER.get(f.get("severity", "LOW").upper(), 99),
            )
            for fl in sorted_flags:
                sev      = fl.get("severity", "LOW").upper()
                desc     = fl.get("description", "")
                ref      = fl.get("law_reference") or fl.get("indian_law_reference") or ""
                action   = fl.get("recommended_action") or ""
                cat      = fl.get("category", "")
                location = fl.get("clause_location") or ""
                fix      = fl.get("suggested_fix") or ""

                with st.container():
                    cols = st.columns([1, 6])
                    with cols[0]:
                        st.markdown(badge(sev), unsafe_allow_html=True)
                        if cat:
                            st.caption(cat)
                    with cols[1]:
                        st.markdown(f"**{desc}**")
                        if ref:
                            st.caption(f"📖 {ref}")
                        if action:
                            st.caption(f"→ {action}")
                        if location:
                            st.markdown(
                                f'<div class="clause-quote">📍 In document: "{location}"</div>',
                                unsafe_allow_html=True,
                            )
                        if fix:
                            st.markdown(
                                f'<div class="suggested-fix">'
                                f'<div class="fix-label">✏️ Suggested Fix</div>'
                                f'{fix}'
                                f'</div>',
                                unsafe_allow_html=True,
                            )
                    st.markdown("<hr style='margin:4px 0; border-color:#f0f4f8'>",
                                unsafe_allow_html=True)

        # ── Deadlines ─────────────────────────────────────────
        deadlines_raw = (data or {}).get("upcoming_deadlines") or []
        if isinstance(deadlines_raw, str):
            deadlines_raw = parse_json_block(deadlines_raw) or []
        if deadlines_raw:
            st.markdown('<div class="section-title">Upcoming Deadlines</div>',
                        unsafe_allow_html=True)
            for dl in deadlines_raw:
                if not isinstance(dl, dict):
                    continue
                urg = "🚨" if dl.get("urgency") == "URGENT" else "📅"
                days = dl.get("days_remaining")
                days_str = f"  ({days} days)" if days else ""
                st.markdown(
                    f"{urg} **{dl.get('deadline_description','')}** "
                    f"— {dl.get('deadline_date','TBD')}{days_str}"
                )

        # ── Cross-doc conflicts ───────────────────────────────
        conflicts_raw = (data or {}).get("conflicts") or {}
        if isinstance(conflicts_raw, str):
            conflicts_raw = parse_json_block(conflicts_raw) or {}
        if isinstance(conflicts_raw, dict):
            conflict_list = conflicts_raw.get("conflicts") or []
        else:
            conflict_list = conflicts_raw if isinstance(conflicts_raw, list) else []

        if conflict_list:
            st.markdown('<div class="section-title">Cross-Document Conflicts</div>',
                        unsafe_allow_html=True)
            for c in conflict_list:
                if not isinstance(c, dict):
                    continue
                docs_str = " ↔ ".join(c.get("between_documents") or [])
                st.markdown(
                    f'<div class="conflict-card">'
                    f'{badge(c.get("severity","HIGH"))} &nbsp; <b>{docs_str}</b><br/>'
                    f'{c.get("conflict_description","")}<br/>'
                    f'<span style="color:#7f8c8d;font-size:.82rem">'
                    f'⚖️ {c.get("indian_law_implication","")}</span></div>',
                    unsafe_allow_html=True,
                )

        # ── Client memo download ──────────────────────────────
        memo_data = (data or {}).get("client_memo") or {}
        if isinstance(memo_data, str):
            memo_data = parse_json_block(memo_data) or {}
        if memo_data and memo_data.get("introduction"):
            st.markdown('<div class="section-title">Client Memo</div>',
                        unsafe_allow_html=True)
            try:
                pdf_bytes = build_memo_pdf(fname, data or {})
                memo_fname = Path(fname).stem + "_memo.pdf"
                st.download_button(
                    label="📄 Download Client Memo (PDF)",
                    data=pdf_bytes,
                    file_name=memo_fname,
                    mime="application/pdf",
                    use_container_width=True,
                    key=f"memo_{idx}",
                )
            except Exception as e:
                st.warning(f"Could not render memo PDF: {e}")

        # ── Key Clauses ───────────────────────────────────────
        clauses_raw = (data or {}).get("key_clauses") or {}
        if isinstance(clauses_raw, str):
            clauses_raw = parse_json_block(clauses_raw) or {}
        if isinstance(clauses_raw, dict):
            present = {k: v for k, v in clauses_raw.items() if v and v != "null"}
            if present:
                st.markdown('<div class="section-title">Key Clauses Extracted</div>',
                            unsafe_allow_html=True)
                for clause_key, clause_val in present.items():
                    label = clause_key.replace("_", " ").title()
                    present_icon = "✅" if "present" in str(clause_val).lower() or str(clause_val) not in ("absent", "null", "NOT MENTIONED") else "❌"
                    st.markdown(
                        f'<div class="field-row"><div class="field-key">{present_icon} {label}</div>'
                        f'<div class="field-val">{clause_val}</div></div>',
                        unsafe_allow_html=True,
                    )

        # ── Download structured JSON ──────────────────────────
        st.markdown('<div class="section-title">Structured Output</div>',
                    unsafe_allow_html=True)
        import json as _json
        json_bytes = _json.dumps(data or {}, indent=2, ensure_ascii=False).encode("utf-8")
        st.download_button(
            label="⬇️ Download JSON",
            data=json_bytes,
            file_name=f"{Path(fname).stem}_analysis.json",
            mime="application/json",
            use_container_width=True,
            key=f"json_{idx}",
        )

        # ── Raw output toggle ─────────────────────────────────
        with st.expander("🔍 Raw agent output", expanded=False):
            st.text(raw)


# ─────────────────────────────────────────────────────────────────────────────
# Sidebar
# ─────────────────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## ⚖️ Legal Agent")
    st.markdown("---")

    api_key = os.getenv("GROQ_API_KEY", "")
    if not api_key:
        entered_key = st.text_input("Groq API Key", type="password",
                                    placeholder="gsk_...")
        if entered_key:
            os.environ["GROQ_API_KEY"] = entered_key
            st.success("Key set for this session")
    else:
        st.success("✓ API key loaded from .env")

    st.markdown("---")
    st.markdown("**Supported formats**")
    st.markdown("📄 PDF &nbsp; 📝 DOCX &nbsp; 📃 TXT\n📊 PPTX &nbsp; 📋 XLSX")

    st.markdown("---")
    if st.button("🗑 Clear all results"):
        st.session_state.pop("results", None)
        st.session_state.pop("batch_done", None)
        st.rerun()

    st.markdown("---")
    st.markdown("**How it works**")
    st.caption(
        "1. Upload one or more documents\n"
        "2. Click **Analyse**\n"
        "3. The agent decides which tools to use:\n"
        "   • Web search (unfamiliar doc types)\n"
        "   • Classify · Extract · Flag\n"
        "   • Cross-doc conflicts · Route\n"
        "4. Results appear in structured cards"
    )


# ─────────────────────────────────────────────────────────────────────────────
# Main content
# ─────────────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="header-bar">
  <div>
    <h1>⚖️ Legal Document Analysis Agent</h1>
    <p>Indian Law Context &nbsp;·&nbsp; Groq + LangGraph &nbsp;·&nbsp;
       Classify · Extract · Flag · Conflict-detect · Route</p>
  </div>
</div>
""", unsafe_allow_html=True)

# ── Upload area ──────────────────────────────────────────────────────────────
uploaded_files = st.file_uploader(
    "Upload legal documents",
    type=["pdf", "docx", "txt", "pptx", "xlsx"],
    accept_multiple_files=True,
    label_visibility="collapsed",
    help="PDF, DOCX, TXT, PPTX, XLSX supported",
)

if uploaded_files:
    st.markdown(f"**{len(uploaded_files)} file(s) selected:**")
    cols = st.columns(min(len(uploaded_files), 4))
    for i, f in enumerate(uploaded_files):
        ext = Path(f.name).suffix.lstrip(".")
        with cols[i % 4]:
            st.markdown(
                f'<div class="doc-card" style="text-align:center">'
                f'{file_icon(ext)}<br/><b style="font-size:.85rem">{f.name}</b><br/>'
                f'<span style="color:#6b7c93;font-size:.78rem">'
                f'{f.size/1024:.1f} KB</span></div>',
                unsafe_allow_html=True,
            )

    analyse_btn = st.button("🔍 Analyse Documents", type="primary",
                             use_container_width=True)

    if analyse_btn:
        if not os.getenv("GROQ_API_KEY"):
            st.error("Please set your GROQ_API_KEY in the sidebar or .env file.")
            st.stop()

        _, tools_module, llm = init_agent()
        if tools_module is None:
            st.error("Failed to initialise. Check your GROQ_API_KEY.")
            st.stop()
        agent = None

        tools_module.DOCUMENT_STORE.clear()

        results = []

        overall_bar     = st.progress(0, text="Starting…")
        doc_label       = st.empty()
        log_placeholder = st.empty()

        for doc_idx, uploaded_file in enumerate(uploaded_files):
            fname = uploaded_file.name
            overall_bar.progress(
                doc_idx / len(uploaded_files),
                text=f"Document {doc_idx+1} of {len(uploaded_files)}",
            )
            doc_label.markdown(f"**Analysing: {file_icon(Path(fname).suffix.lstrip('.'))} {fname}**")
            log_placeholder.empty()

            suffix = Path(fname).suffix
            with tempfile.NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
                tmp.write(uploaded_file.getbuffer())
                tmp_path = tmp.name

            try:
                result = run_analysis(tmp_path, agent, tools_module,
                                      log_placeholder=log_placeholder)
                result["file"] = fname
            except Exception as e:
                result = {"file": fname, "status": "ERROR", "error": str(e)}
            finally:
                os.unlink(tmp_path)

            results.append(result)

        overall_bar.progress(1.0, text="✅ All documents analysed")
        time.sleep(0.6)
        overall_bar.empty()
        doc_label.empty()
        log_placeholder.empty()

        st.session_state["results"] = results
        st.session_state["batch_done"] = True
        st.rerun()

# ── Results ──────────────────────────────────────────────────────────────────
if st.session_state.get("batch_done") and st.session_state.get("results"):
    results = st.session_state["results"]

    # Summary strip
    n_success  = sum(1 for r in results if r["status"] == "SUCCESS")
    n_error    = len(results) - n_success
    all_flags  = []
    for r in results:
        if r["status"] != "SUCCESS":
            continue
        d = parse_json_block(r.get("agent_output", "")) or {}
        fl = d.get("flags") or []
        if isinstance(fl, dict):
            fl = fl.get("flags") or []
        all_flags.extend([f for f in fl if isinstance(f, dict)])

    n_crit = sum(1 for f in all_flags if f.get("severity","").upper() == "CRITICAL")
    n_high = sum(1 for f in all_flags if f.get("severity","").upper() == "HIGH")

    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Documents",      len(results))
    m2.metric("Analysed",       n_success)
    m3.metric("Critical flags", n_crit, delta=None)
    m4.metric("High flags",     n_high, delta=None)

    st.markdown("---")

    # Filter / sort controls
    c1, c2 = st.columns([3, 1])
    with c2:
        sort_by = st.selectbox("Sort by", ["File order", "Most flags", "Highest severity"],
                               label_visibility="collapsed")

    display_results = list(results)
    if sort_by == "Most flags":
        def flag_count(r):
            d  = parse_json_block(r.get("agent_output","")) or {}
            fl = d.get("flags") or []
            return -len(fl if isinstance(fl, list) else fl.get("flags",[]))
        display_results.sort(key=flag_count)
    elif sort_by == "Highest severity":
        def min_sev(r):
            d  = parse_json_block(r.get("agent_output","")) or {}
            fl = d.get("flags") or []
            if isinstance(fl, dict):
                fl = fl.get("flags") or []
            sevs = [SEVERITY_ORDER.get(f.get("severity","LOW").upper(), 99)
                    for f in fl if isinstance(f, dict)]
            return min(sevs) if sevs else 99
        display_results.sort(key=min_sev)

    for i, result in enumerate(display_results):
        render_result(result, i)

    # Download JSON
    st.markdown("---")
    st.download_button(
        "⬇️ Download full results (JSON)",
        data=json.dumps(results, indent=2, ensure_ascii=False),
        file_name="legal_analysis_results.json",
        mime="application/json",
        use_container_width=True,
    )

elif not uploaded_files:
    st.info("Upload one or more legal documents above to get started.")
