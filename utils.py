import io
from pathlib import Path
from typing import Any

import docx
import pdfplumber


def extract_text_from_pdf(file: Any) -> str:
    file.seek(0)
    text_parts: list[str] = []

    with pdfplumber.open(io.BytesIO(file.read())) as pdf:
        for page in pdf.pages:
            page_text = page.extract_text() or ""
            text_parts.append(page_text)

    return "\n".join(text_parts).strip()


def extract_text_from_docx(file: Any) -> str:
    file.seek(0)
    document = docx.Document(io.BytesIO(file.read()))
    return "\n".join(paragraph.text for paragraph in document.paragraphs).strip()


def extract_text_from_txt(file: Any) -> str:
    file.seek(0)
    raw_bytes = file.read()

    for encoding in ("utf-8", "latin-1"):
        try:
            return raw_bytes.decode(encoding).strip()
        except UnicodeDecodeError:
            continue

    return ""


def extract_text_from_uploaded_file(file: Any) -> str:
    if file is None:
        return ""

    file_name = file.name.lower()

    if file_name.endswith(".pdf"):
        return extract_text_from_pdf(file)
    if file_name.endswith(".docx"):
        return extract_text_from_docx(file)
    if file_name.endswith(".txt"):
        return extract_text_from_txt(file)

    return ""


def extract_text_from_file_path(file_path: str) -> str:
    path = Path(file_path)
    if not path.exists() or not path.is_file():
        return ""

    extension = path.suffix.lower()

    if extension == ".txt":
        return path.read_text(encoding="utf-8", errors="ignore").strip()

    with path.open("rb") as f:
        if extension == ".pdf":
            return extract_text_from_pdf(f)
        if extension == ".docx":
            return extract_text_from_docx(f)

    return ""
