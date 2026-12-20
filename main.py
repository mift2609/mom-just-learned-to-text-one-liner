"""Mom Just Learned to Text: The One-Liner (make.fun).

The joke, revised from an all-caps Tupperware accusation (too expected)
to an escalating story inside one text: Mom starts in accidental caps,
announces she is only practicing, realizes mid-message that the whole
family group chat can see her — and instead of retreating, publicly
interrogates Mark about "Bae", demands a phone call, and signs off
like a letter. Writes the single line to entry.txt in
MAKEFUN_OUTPUT_DIR (default /output), chmod 0644. Stdlib only,
deterministic.
"""

import os
import stat

LINE = (
    "HI SWEETIE ITS MOM, ignore this, just practicing. Wait why is "
    "everyone here? Mark who is 'Bae'?? Call me. Love Mom"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)


if __name__ == "__main__":
    main()
