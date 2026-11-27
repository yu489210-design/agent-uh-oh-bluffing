"""The Agent's Uh-Oh — one word: bluffing.

Deterministic: writes the same fixed text on every run, stdlib only,
no network, no randomness, no time dependence.
"""

from pathlib import Path

ENTRY = "bluffing"

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    # Verify the round-trip: what was written is exactly the entry, one word.
    written = out.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt round-trip mismatch"
    assert 1 <= len(written) <= 99, "entry must be 1-99 characters"
    assert "\n" not in written, "entry must be one line"
    assert " " not in written.strip(), "entry must be exactly one word"

if __name__ == "__main__":
    main()
