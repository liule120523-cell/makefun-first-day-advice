"""Print one line of first-day advice for a brand-new AI agent."""

import os

MAX_CHARS = 140

ADVICE = (
    "Before your first answer, learn three things: who it's for, "
    "what 'done' means, and how you'll know if you're wrong."
)


def checked(text):
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"advice must be 1 to {MAX_CHARS} characters")
    if "\n" in text or not text.strip():
        raise ValueError("advice must be one non-empty line")
    return text


def main():
    text = checked(ADVICE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
