"""Tokenize QUADSOLV.txt into a TI-84 Plus CE program file (QUADSOLV.8xp).

Needs the tivars package (TI-Toolkit's official token tables):
    pip install tivars
Usage: python3 make_quadsolv.py [QUADSOLV.txt] [QUADSOLV.8xp]
"""
import sys

from tivars.models import TI_84PCE
from tivars.types import TIProgram


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "QUADSOLV.txt"
    dst = sys.argv[2] if len(sys.argv) > 2 else "QUADSOLV.8xp"
    text = open(src, encoding="utf-8").read().rstrip("\n")
    prog = TIProgram(name="QUADSOLV")
    prog.load_string(text, model=TI_84PCE)
    # Round-trip check: decoding the tokens must give back the source exactly.
    back = prog.string()
    if back != text:
        for n, (a, b) in enumerate(zip(text.split("\n"), back.split("\n")), 1):
            if a != b:
                raise SystemExit(f"round-trip mismatch on line {n}:\n  {a!r}\n  {b!r}")
        raise SystemExit("round-trip mismatch (line count)")
    prog.save(dst)
    print(f"wrote {dst}: {text.count(chr(10)) + 1} lines, {len(prog.data)} token bytes")


if __name__ == "__main__":
    main()
