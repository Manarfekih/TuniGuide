
import re

MIN_CHARS = 40


def clean_text(text: str) -> str:
    text = text.replace("\u00ad", "")
    text = re.sub(r"-\n(?=\w)", "", text)
    text = re.sub(r"\[\d+\]", "", text)
    text = re.sub(r"(?m)^\s*\d{1,3}\s*$", "", text)
    text = re.sub(r"(?<!\n)\n(?!\n)", " ", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)

    return text.strip()


def preprocess_pages(pages: list[dict]) -> list[dict]:
    cleaned = []

    for page in pages:
        text = clean_text(page["text"])

        if len(text) >= MIN_CHARS:
            cleaned.append({**page, "text": text})

    return cleaned
