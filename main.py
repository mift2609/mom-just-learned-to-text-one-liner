"""Mom Just Learned to Text: The One-Liner (make.fun).

The joke: Mom treats her first text like a town-hall announcement —
all caps, a public Tupperware accusation, a summons for Mark, proof
she can see the read receipts, then a formal letter-style sign-off.
Writes the single line to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output), chmod 0644. Stdlib only, deterministic.
"""

import os
import stat

LINE = (
    "HELLO FAMILY ITS MOM, I LEARNED TO TEXT. WHO HAS MY GOOD "
    "TUPPERWARE? MARK CALL ME, I SEE YOU READING THIS. LOVE MOM"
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
