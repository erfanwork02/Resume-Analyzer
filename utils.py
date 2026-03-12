import re


def normalize_whitespace(text: str) -> str:
    text = text.replace("\x00", " ")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def clean_text(text: str) -> str:
    text = text.lower()
    text = normalize_whitespace(text)
    return text


def skill_in_text(skill: str, text: str) -> bool:
    """
    Safer matching than plain 'in' for short skills.
    Uses word-boundary style regex when possible.
    """
    escaped_skill = re.escape(skill.lower())
    pattern = rf"(?<!\w){escaped_skill}(?!\w)"
    return re.search(pattern, text.lower()) is not None