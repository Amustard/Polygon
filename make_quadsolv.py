"""Tokenize a TI-BASIC text file into a TI-84 Plus CE program file (.8xp).

Needs the tivars package (TI-Toolkit's official token tables):
    pip install tivars
Usage: python3 make_quadsolv.py [QUADSOLV.txt] [QUADSOLV.8xp]
       python3 make_quadsolv.py CLOCKANG.txt CLOCKANG.8xp
The program name on the calculator is the output file's name.
"""
import os
import sys

from tivars.models import TI_84PCE
from tivars.types import TIProgram


TWO_BYTE = {0x5C, 0x5D, 0x5E, 0x60, 0x61, 0x62, 0x63, 0x7E, 0xAA, 0xBB, 0xEF}


def check_no_spelled_words(prog, lines):
    """Fail if any line has a lowercase-letter token outside a string.

    The program never uses lowercase letters as code, so one appearing means
    a command name was spelled out letter by letter instead of becoming its
    token.
    """
    for n, line in enumerate(lines, 1):
        one = TIProgram(name="T")
        one.load_string(line, model=TI_84PCE)
        b, i, in_str = one.data, 0, False
        while i < len(b):
            w = 2 if b[i] in TWO_BYTE else 1
            tok = b[i:i + w]
            i += w
            if tok == b"\x2a":  # quote mark
                in_str = not in_str
                continue
            name = one.decode(tok)
            if not in_str and len(name) == 1 and name.isascii() and name.isalpha() and name.islower():
                raise SystemExit(f"line {n}: {line!r} has a spelled-out word "
                                 f"(token {name!r}); check the command's spelling/spacing")


def main():
    src = sys.argv[1] if len(sys.argv) > 1 else "QUADSOLV.txt"
    dst = sys.argv[2] if len(sys.argv) > 2 else "QUADSOLV.8xp"
    text = open(src, encoding="utf-8").read().rstrip("\n")
    # Some commands' tokens include a trailing space ("Pause ", "Disp ", ...).
    # A bare "Pause" line would otherwise be spelled out as the letters
    # P, a, u, s, e, which the calculator can't run.
    lines = [l + " " if l in ("Pause", "Disp", "Input") else l
             for l in text.split("\n")]
    prog = TIProgram(name=os.path.splitext(os.path.basename(dst))[0].upper()[:8])
    prog.load_string("\n".join(lines), model=TI_84PCE)
    check_no_spelled_words(prog, lines)
    # Round-trip check: decoding the tokens must give back the source exactly.
    back = prog.string()
    text = "\n".join(lines)
    if back != text:
        for n, (a, b) in enumerate(zip(text.split("\n"), back.split("\n")), 1):
            if a != b:
                raise SystemExit(f"round-trip mismatch on line {n}:\n  {a!r}\n  {b!r}")
        raise SystemExit("round-trip mismatch (line count)")
    prog.save(dst)
    print(f"wrote {dst}: {text.count(chr(10)) + 1} lines, {len(prog.data)} token bytes")


if __name__ == "__main__":
    main()
