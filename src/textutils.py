import re


def slugify(text: str) -> str:
    text = text.strip()
    if not text:
        raise ValueError("text must not be empty")
    return re.sub(r"[^a-zA-Z0-9]+", "-", text).lower().strip("-")
