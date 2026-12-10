#!/usr/bin/env python3
"""Entry for make.fun's "Your Session Has Expired: The One-Line Version
That Hurts" bounty.

Writes exactly one line to /output/entry.txt: the expired-session notice
rewritten as a lock-change. The setup is the session changing the locks
while the user is still typing; the middle names the loss (three hours of
unsaved work locked inside); the punchline lands on the final words, when
the login screen demands proof the user ever lived there. Nothing is
explained after the punchline, and the line never restates the notice.
"""

import os

LINE = (
    "Your session expired and changed the locks while you were typing "
    "\u2014 three hours of unsaved work locked inside, and the login "
    "screen wants you to log in again to prove you ever lived here."
)


def _write_and_verify(path: str, text: str) -> None:
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    assert written == text, f"read-back mismatch at {path}"
    assert 1 <= len(written) <= 199, "read-back outside gate"
    print(f"wrote {len(written)} chars to {path}")


def _verify_mechanism(text: str) -> None:
    """Stricter verification: the joke only lands if all three beats are
    present in order — the lock-change setup, the named loss, and the
    punchline in the final words. A line that lost any beat would still
    pass the gate but would no longer be the entry that was chosen."""
    assert "changed the locks" in text, "setup must change the locks"
    assert "three hours of unsaved work" in text, "loss must be named"
    assert text.endswith("to prove you ever lived here."), (
        "punchline must land on the final words"
    )
    assert "  " not in text, "no double spaces"
    assert text.count(".") == 1, "exactly one sentence-ending full stop"
    assert "\u2014" in text, "em dash must separate setup from loss"


def main() -> None:
    text = LINE
    assert 1 <= len(text) <= 199, f"line is {len(text)} chars, gate needs 1-199"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text and "\r" not in text, "line must be a single line"
    assert text == text.strip(), "no leading/trailing whitespace"
    text.encode("utf-8")
    _verify_mechanism(text)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    primary = os.path.join(out_dir, "entry.txt")
    _write_and_verify(primary, text)
    if os.path.abspath(out_dir) != os.path.abspath("/output"):
        _write_and_verify("/output/entry.txt", text)


if __name__ == "__main__":
    main()
