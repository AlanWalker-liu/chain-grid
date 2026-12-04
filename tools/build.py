#!/usr/bin/env python3
"""Build step for Chain Grid: inject the word list into game/index.html.

Reads words.json (validated, sorted, unique) and replaces the
__WORDS_JSON__ placeholder in game/index.html with the JSON array,
so the shipped page is a single self-contained file with no network use.
Idempotent: if the placeholder is already gone, it does nothing.
"""
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WORDS_JSON = ROOT / "words.json"
INDEX_HTML = ROOT / "game" / "index.html"
PLACEHOLDER = "__WORDS_JSON__"


def main() -> int:
    words = json.loads(WORDS_JSON.read_text(encoding="utf-8"))
    assert isinstance(words, list) and words, "words.json is empty"
    assert all(isinstance(w, str) and 3 <= len(w) <= 8 and w.isalpha() and w.islower() for w in words), \
        "word list has an invalid entry"
    assert len(words) == len(set(words)), "word list has duplicates"

    html = INDEX_HTML.read_text(encoding="utf-8")
    if PLACEHOLDER not in html:
        print("game/index.html already built (no placeholder found).")
        return 0
    html = html.replace(PLACEHOLDER, json.dumps(words), 1)
    assert PLACEHOLDER not in html, "placeholder still present after replace"
    INDEX_HTML.write_text(html, encoding="utf-8")
    print(f"Injected {len(words)} words into game/index.html ({INDEX_HTML.stat().st_size} bytes).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
