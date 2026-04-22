import re
from typing import Any

SKILL_DATABASE = [
    "Python",
    "Java",
    "SQL",
    "Django",
    "Flask",
    "Machine Learning",
    "Deep Learning",
    "TensorFlow",
    "PyTorch",
    "AWS",
    "Azure",
    "Power BI",
    "Tableau",
    "Excel",
    "React",
    "Node.js",
    "HTML",
    "CSS",
    "JavaScript",
]

NOT_AVAILABLE = "not_available"


def _clean_text(text: str) -> str:
    if not text:
        return ""
    return text.replace("\r", "\n")


def extract_email(text: str) -> str:
    text = _clean_text(text)
    pattern = r"[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-z]{2,}"
    match = re.search(pattern, text, flags=re.IGNORECASE)
    return match.group(0) if match else NOT_AVAILABLE


def extract_phone(text: str) -> str:
    text = _clean_text(text)
    phone_patterns = [
        r"(?:\+91[\-\s]?)?[6-9]\d{9}\b",
        r"\b(?:0)?[6-9]\d{9}\b",
    ]

    for pattern in phone_patterns:
        match = re.search(pattern, text)
        if match:
            digits = re.sub(r"\D", "", match.group(0))
            if len(digits) > 10 and digits.endswith(tuple("0123456789")):
                digits = digits[-10:]
            return digits if len(digits) == 10 else match.group(0).strip()
    return NOT_AVAILABLE


def extract_name(text: str) -> str:
    text = _clean_text(text)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if not lines:
        return NOT_AVAILABLE

    labeled_name = re.search(r"\bname\s*[:\-]\s*([A-Za-z][A-Za-z\s.]{1,60})", text, flags=re.IGNORECASE)
    if labeled_name:
        candidate = labeled_name.group(1).strip()
        candidate = re.sub(r"\s+", " ", candidate)
        if _looks_like_name(candidate):
            return candidate

    for line in lines[:5]:
        if "@" in line:
            continue
        if re.search(r"\d", line):
            continue
        possible = re.sub(r"[^A-Za-z\s.]", "", line).strip()
        possible = re.sub(r"\s+", " ", possible)
        if _looks_like_name(possible):
            return possible

    return NOT_AVAILABLE


def _looks_like_name(value: str) -> bool:
    tokens = [token for token in value.replace(".", "").split() if token]
    if len(tokens) < 2 or len(tokens) > 4:
        return False
    if any(len(token) < 2 for token in tokens):
        return False

    disallowed = {
        "resume",
        "curriculum",
        "vitae",
        "email",
        "phone",
        "mobile",
        "address",
        "experience",
        "skills",
        "profile",
        "objective",
    }
    lowered_tokens = {token.lower() for token in tokens}
    return not lowered_tokens.intersection(disallowed)


def extract_skills(text: str) -> list[str]:
    text = _clean_text(text)
    found: list[str] = []

    for skill in SKILL_DATABASE:
        pattern = r"\b" + re.escape(skill) + r"\b"
        if re.search(pattern, text, flags=re.IGNORECASE):
            found.append(skill)

    return sorted(set(found), key=found.index)


def extract_experience(text: str) -> float | str:
    text = _clean_text(text)

    patterns = [
        r"(\d+(?:\.\d+)?)\s*\+?\s*years?",
        r"(\d+(?:\.\d+)?)\s*\+?\s*yrs?",
        r"experience\s*[:\-]?\s*(\d+(?:\.\d+)?)",
    ]

    values: list[float] = []
    for pattern in patterns:
        matches = re.findall(pattern, text, flags=re.IGNORECASE)
        for match in matches:
            try:
                values.append(float(match))
            except ValueError:
                continue

    if not values:
        return NOT_AVAILABLE

    years = max(values)
    return int(years) if years.is_integer() else round(years, 1)


def extract_resume_data(text: str) -> dict[str, Any]:
    if not text or not text.strip():
        return {
            "name": NOT_AVAILABLE,
            "email": NOT_AVAILABLE,
            "phone": NOT_AVAILABLE,
            "skills": [],
            "total_experience_years": NOT_AVAILABLE,
        }

    return {
        "name": extract_name(text),
        "email": extract_email(text),
        "phone": extract_phone(text),
        "skills": extract_skills(text),
        "total_experience_years": extract_experience(text),
    }
