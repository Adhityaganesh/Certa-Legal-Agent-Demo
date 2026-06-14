import re
import os
from pathlib import Path

# Ensure Homebrew binaries (poppler) are on PATH for pdf2image
for _brew_bin in ["/opt/homebrew/bin", "/usr/local/bin"]:
    if _brew_bin not in os.environ.get("PATH", ""):
        os.environ["PATH"] = _brew_bin + ":" + os.environ.get("PATH", "")

# OCR support — optional
try:
    import pytesseract
    from pdf2image import convert_from_path
    OCR_AVAILABLE = True
except ImportError:
    OCR_AVAILABLE = False

import pdfplumber
import docx
import pptx
import openpyxl


def load_document(file_path: str) -> str:
    """
    Universal document loader.
    Accepts: PDF, DOCX, TXT, PPTX, XLSX
    Returns: Plain text string for the LLM to reason about.

    For scanned PDFs with no text layer — falls back to Tesseract OCR.
    """
    path = Path(file_path)
    ext = path.suffix.lower()

    if not path.exists():
        return f"ERROR: File not found at {file_path}"

    # ── TXT ──────────────────────────────────────────────────
    if ext == ".txt":
        with open(file_path, "r", encoding="utf-8", errors="ignore") as f:
            return _clean_text(f.read())

    # ── DOCX ─────────────────────────────────────────────────
    elif ext == ".docx":
        document = docx.Document(file_path)
        paragraphs = [p.text for p in document.paragraphs if p.text.strip()]
        # Also extract tables
        for table in document.tables:
            for row in table.rows:
                row_text = " | ".join([cell.text.strip() for cell in row.cells if cell.text.strip()])
                if row_text:
                    paragraphs.append(row_text)
        return _clean_text("\n".join(paragraphs))

    # ── PPTX ─────────────────────────────────────────────────
    elif ext == ".pptx":
        presentation = pptx.Presentation(file_path)
        text_parts = []
        for slide_num, slide in enumerate(presentation.slides, 1):
            text_parts.append(f"--- Slide {slide_num} ---")
            for shape in slide.shapes:
                if hasattr(shape, "text") and shape.text.strip():
                    text_parts.append(shape.text)
        return _clean_text("\n".join(text_parts))

    # ── XLSX ─────────────────────────────────────────────────
    elif ext == ".xlsx":
        wb = openpyxl.load_workbook(file_path, data_only=True)
        text_parts = []
        for sheet in wb.worksheets:
            text_parts.append(f"--- Sheet: {sheet.title} ---")
            for row in sheet.iter_rows(values_only=True):
                row_text = " | ".join([str(cell) for cell in row if cell is not None])
                if row_text.strip():
                    text_parts.append(row_text)
        return _clean_text("\n".join(text_parts))

    # ── PDF ──────────────────────────────────────────────────
    elif ext == ".pdf":
        text = ""
        with pdfplumber.open(file_path) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"

        # No text found — likely a scanned PDF
        if not text.strip():
            if OCR_AVAILABLE:
                print(f"  [OCR] Scanned PDF detected: {path.name}. Running Tesseract...")
                images = convert_from_path(file_path)
                for img in images:
                    text += pytesseract.image_to_string(img) + "\n"
            else:
                return (
                    "ERROR: Scanned PDF detected but Tesseract OCR is not installed. "
                    "Install with: pip install pytesseract pdf2image "
                    "and install Tesseract binary from https://github.com/tesseract-ocr/tesseract"
                )

        return _clean_text(text)

    else:
        return (
            f"ERROR: Unsupported file format '{ext}'. "
            "Supported formats: .pdf, .docx, .txt, .pptx, .xlsx"
        )


def _clean_text(text: str) -> str:
    """Remove lines that are purely decorative repeated characters (e.g. ─────)."""
    lines = text.splitlines()
    cleaned = []
    for line in lines:
        stripped = line.strip()
        # Drop lines that consist of a single repeated non-alphanumeric char (decorative dividers)
        if stripped and len(set(stripped)) == 1 and not stripped[0].isalnum():
            continue
        cleaned.append(line)
    return "\n".join(cleaned)