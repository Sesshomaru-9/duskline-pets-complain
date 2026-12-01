"""Duskline Pets Complain - make.fun entry.

Writes one line, in a cat's voice, complaining about its human,
to $MAKEFUN_OUTPUT_DIR/entry.txt.

Stdlib only. Writes only to $MAKEFUN_OUTPUT_DIR, never to the repo.
If the output directory cannot be written, exits 0 in a controlled way.
"""

import os
import sys

ENTRY = "You call it cuddling. I call it being held hostage while you show me photos of other cats."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        return 0
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(ENTRY)
    except OSError:
        return 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
