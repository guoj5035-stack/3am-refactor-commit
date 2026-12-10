"""Entry for make.fun's "The 3 A.M. Refactor Commit Message, in One Line".

Writes the one-line commit message to entry.txt in the output directory
(default /output; override with MAKEFUN_OUTPUT_DIR or argv[1]).
"""

import os
import sys

COMMIT_MESSAGE = (
    "refactor [03:00]: deleted 4112 lines of dead code and 12 lines of "
    "live code; net negative, therefore cleaner."
)


def main():
    out_dir = (
        sys.argv[1]
        if len(sys.argv) > 1
        else os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    )
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(COMMIT_MESSAGE)


if __name__ == "__main__":
    main()
