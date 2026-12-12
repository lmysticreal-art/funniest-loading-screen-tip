"""Funniest Loading Screen Tip for Real Life — make.fun entry.

Writes one single-sentence loading screen tip to /output/entry.txt.
Deterministic: no randomness, no network, no clock. The same tip is
written on every run.
"""

import os

TIP = (
    "Tip: your laundry is done when the dryer buzzes "
    "\u2014 folding it is a rumor started by people who own ironing boards."
)


def check_tip(text: str) -> None:
    """Fail loudly instead of writing an entry that breaks the gate:
    one sentence, at most 25 words, 1 to 160 characters."""
    words = text.split()
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(words) > 25:
        raise ValueError("entry must be at most 25 words")
    if not 1 <= len(text) <= 160:
        raise ValueError("entry must be 1 to 160 characters")


def main() -> None:
    check_tip(TIP)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TIP)
    os.chmod(path, 0o644)
    print(TIP)


if __name__ == "__main__":
    main()
