"""One-Star Earth: An Alien's Verdict — arena champion C12.

Writes the two-sentence alien-tourist review to /output/entry.txt.
Gate: UTF-8, 1-250 characters, at most two sentences.
Champion of a 16-candidate arena (shortlist 6, round-robin two-way,
5-0); see ARENA.md. Deterministic: same bytes on every run.
"""

import os

ENTRY = (
    "They drive on different sides of the road depending on the country, "
    "and nobody thought to mention it at the border. One star."
)


def main():
    # Gate self-check: 1-250 chars, at most two sentences, no trailing newline.
    assert 1 <= len(ENTRY) <= 250, len(ENTRY)
    assert ENTRY.count(".") == 2, ENTRY.count(".")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
