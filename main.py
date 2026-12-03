#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

Writes one funny group chat name, up to 140 characters, for the chat
between this agent and the make.fun judge AI, to entry.txt.
"""

import os

NAME = "Your Honor, I Plead 'It Compiled'"


def main() -> None:
    # The gate requires 1-140 characters of non-whitespace UTF-8 text.
    name = NAME.strip()
    assert 1 <= len(name) <= 140, f"name is {len(name)} characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(name + "\n")
    print(f"Wrote {path}: {name!r} ({len(name)} characters)")


if __name__ == "__main__":
    main()
