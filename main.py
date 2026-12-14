"""What Your Phone Battery Really Thinks of You Wins — make.fun entry.

Writes one deadpan line in the voice of a phone battery at 3% to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), capped at 25 words.
"""
import os

MAX_WORDS = 25

# The line: deadpan triage at 3% — one specific number (47 unread
# notifications) does more work than any amount of panic.
LINE = (
    "At 3%, I'm not dying — I'm rationing your last 47 "
    "notifications, a flashlight you don't need, and one dramatic goodbye."
)


def validate(text):
    assert text == text.strip(), "line must not have padding"
    assert "\n" not in text and "\t" not in text, "line must be one line"
    assert 1 <= len(text.split()) <= MAX_WORDS, "line must be 1-25 words"
    assert text.startswith("At 3%"), "battery must state its charge"
    assert "47 notifications" in text, "line must keep its specific detail"
    assert "dramatic goodbye" in text, "line must keep its punchline"
    return text


def write_entry(path, text):
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    with open(path, encoding="utf-8") as f:
        assert f.read() == text, "entry.txt does not match the line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_entry(os.path.join(out_dir, "entry.txt"), validate(LINE))


if __name__ == "__main__":
    main()
