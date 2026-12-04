"""Funniest late excuse: one sentence, written to /output/entry.txt."""

import os

LINE = (
    "Sorry I'm late \u2014 I left on time, then spent ten minutes in the "
    "driveway trying to remember whether I'd locked the door I was still "
    "holding the key to."
)


def check_gate(text: str) -> None:
    """Mirror the sealed gate locally so a bad edit fails here, not on site."""
    assert 1 <= len(text) <= 199, f"line must be 1-199 chars, got {len(text)}"
    assert text.strip(), "line must not be only white space"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text.endswith("."), "line must be one complete sentence"


def main() -> None:
    check_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
