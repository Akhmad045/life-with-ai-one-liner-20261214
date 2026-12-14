"""One Line, Real Laughs: Life With AI Assistants entry.

An assistant with perfect memory, and an owner who only confesses
things at 2 a.m. that they would never say in daylight.
"""

import os

LINE = (
    "My AI assistant remembers everything I tell it, which is awkward, "
    "because I only tell it things at 2 a.m. I'd never say in daylight."
)
MAX_CHARS = 140


def validate(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("gate: character count out of range")
    if "\n" in text or "\r" in text:
        raise ValueError("brief: must stay one line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        raise ValueError("gate: control characters are not allowed")
    if "AI assistant" not in text:
        raise ValueError("brief: the line must be about an AI assistant")
    return text.encode("utf-8")


def main():
    payload = validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "wb") as handle:
        handle.write(payload)
    with open("/output/entry.txt", "rb") as handle:
        assert handle.read() == payload
    print("ai life line written:", len(payload), "bytes")


if __name__ == "__main__":
    main()
