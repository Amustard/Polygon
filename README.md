# POLYGON — Regular Polygon Solver for the TI-84 Plus

Give it **any one** of these about a regular polygon:

| You know | It solves for n using |
|---|---|
| Number of sides | n |
| Each exterior angle E | n = 360 / E |
| Each interior angle I | n = 360 / (180 − I) |
| Sum of interior angles S | n = S/180 + 2 |
| Number of diagonals D | n = (3 + √(9 + 8D)) / 2 |

Then it shows: the polygon's name, sides, each exterior angle (360/n), each
interior angle (180(n−2)/n), interior angle sum (180(n−2)), exterior sum (360),
and diagonals (n(n−3)/2). Press ENTER to **draw a picture** of the polygon,
with or without all its diagonals (diagonals are drawn for up to 25 sides).

If the number you type doesn't give a whole number of sides ≥ 3, it says
"NOT A REGULAR POLYGON". Rounded angles like 128.57 are fine.

![preview](preview.png)

## Installing

**Option A – send the file:** load `POLYGON.8xp` with TI Connect CE.

**Option B – type it in:** `PRGM` → `NEW` → name it `POLYGON`, then type each
line of `POLYGON.txt`. Commands come from menus, not by spelling them out:

| Command | Keys |
|---|---|
| `Degree`, `Float` | `MODE` (pick from the list while editing) |
| `Lbl`, `Goto`, `If`, `Then`, `For(`, `End`, `Pause`, `Menu(` | `PRGM` → CTL |
| `Input`, `Disp`, `Output(`, `ClrHome` | `PRGM` → I/O |
| `ClrDraw`, `Line(`, `Text(` | `2nd` `PRGM` (DRAW) |
| `AxesOff`, `GridOff`, `LabelOff` | `2nd` `ZOOM` (FORMAT) |
| `FnOff` | `VARS` → Y-VARS → On/Off |
| `PlotsOff` | `2nd` `Y=` (STAT PLOT) |
| `ZSquare` | `ZOOM` |
| `Xmin` `Xmax` `Ymin` `Ymax` | `VARS` → Window |
| `round(`, `abs(`, `fPart(` | `MATH` → NUM |
| `Str1` | `VARS` → String |
| `and`, `or`, `=`, `≤`, `≥`, `<`, `>` | `2nd` `MATH` (TEST / LOGIC) |
| `→` | `STO→` |
| `⁻` (negative) | `(-)` key, **not** minus |
| `√(` | `2nd` `x²` |

Note: the program switches the calculator to Degree mode.

`make_8xp.py` rebuilds `POLYGON.8xp` from `POLYGON.txt`.

---

# QUADSOLV — Quadratic Equation Solver for the TI-84 Plus CE

Type the two sides of an equation like `X²=8X+48` (no `=` key needed) and
it gives you the values of x. Requires a **TI-84 Plus CE** with OS 5.2 or newer
(check with `2nd` `+` → About; update free with TI Connect CE).

**Example:** `X²=8X+48` shows

```
X²-8X-48=0
A=1  B=⁻8  C=⁻48
B²-4AC=256
SO 2 REAL SOLUTIONS
X=⁻4
X=12
```

When an answer isn't a whole number it also shows the **exact answer**
(fraction or square root), e.g. `3X²-8X+2=0` → `X=(4-√(10))/3`,
`X=(4+√(10))/3`. From the menu after the answer, **SHOW THE STEPS** plugs your
numbers into the quadratic formula step by step.

## Using it

`PRGM` → `QUADSOLV` → `ENTER` `ENTER`, then pick:

* **TYPE THE EQUATION**: it asks for the **left side**, then the **right
  side**, so you never need the `=` key. For `X²=8X+48`, type `X²` `ENTER`,
  then `8X+48` `ENTER`. If the right side is 0, type `0`.
  Keys: **X** = `X,T,θ,n`, **²** = `x²` (or `^` `2`). (If you'd rather type
  the whole equation with `=` on the first line, that works too: `=` is
  `2nd` `MATH` then `1`, and it skips the second question.)
* **ENTER A, B, C**: if you already have it as `ax² + bx + c = 0`.
* **HOW TO USE**: the same tips, on the calculator.

It's forgiving about how you type:

| You type | Works because |
|---|---|
| left `X²`, right `8X+48` (or left `8X+48`, right `X²`) | x terms can be on either side |
| left `X²-8X-48`, right `0` (or left `Y`, right `X²-8X-48`) | `Y` alone is treated as 0, for the x-intercepts |
| `(X-3)(X+2)=0`, `X(X+4)=12`, `-(X-5)²+4=0` | anything the calculator can multiply out |
| `.5X²-3X+2.5=0`, `X²/2-X-4=0` | decimals and fractions |
| spaces, `-` instead of `(-)`, a leading `+` | cleaned up automatically |
| a missing or extra `)` | balanced automatically |

It also catches mistakes with a message instead of crashing: nothing typed, a letter other
than X, two `=` signs, or something that isn't a quadratic (like `X³=8`).
If `x²` cancels out (`2X+3=7`) it solves the linear equation instead, and it
also handles "no solution" and "every x works".

The one thing it can't catch is a real typo the calculator can't read (like
a left side of `X²+` with nothing after the `+`). You'll get `ERR:SYNTAX`; choose
**Quit** (not Goto) and run it again.

## How it works

1. It moves everything to one side: left `X²` and right `8X+48` become
   `(X²)-(8X+48)`, which must equal 0.
2. It lets the calculator work that out at x = 1, −1 and 2. A quadratic
   `ax²+bx+c` is completely pinned down by three points, so from those three
   numbers it gets a, b and c (here 1, −8, −48). It checks two more points to
   make sure it really is a quadratic.
3. It uses the quadratic formula `x = (−b ± √(b²−4ac)) / (2a)`.

## How quadratics work (the short version)

A quadratic equation has an x² term, and you can always rearrange it into
**standard form** `ax² + bx + c = 0`. Solving means finding the x values that
make it true. Its graph is a U-shaped parabola, and the solutions are where it
crosses the x-axis.

* **The discriminant** `b² − 4ac` (the part under the square root) tells you
  how many real answers there are: positive → 2, zero → 1 (a "double root"),
  negative → none (you'd need the square root of a negative, so the answers
  are imaginary numbers with *i*).
* **Worked example** `x² = 8x + 48`:
  move everything left → `x² − 8x − 48 = 0`, so a = 1, b = −8, c = −48.
  Discriminant: (−8)² − 4(1)(−48) = 64 + 192 = 256, and √256 = 16.
  x = (8 ± 16) / 2 → x = 24/2 = **12** or x = −8/2 = **−4**.
* **Check:** 12² = 144 and 8·12 + 48 = 144 ✓.  (−4)² = 16 and 8(−4) + 48 = 16 ✓.
* **Factoring** gives the same answers when it works: `(x − 12)(x + 4) = 0`,
  so x − 12 = 0 or x + 4 = 0. The formula always works, even when factoring doesn't.

## Installing

**Option A (send the file):** load `QUADSOLV.8xp` with TI Connect CE.

**Option B (type it in):** `PRGM` → `NEW` → name it `QUADSOLV`, then type each
line of `QUADSOLV.txt`. Same key tips as the table above, plus:

| Command | Keys |
|---|---|
| `Func`, `Float` | `MODE` |
| `While`, `Else`, `Menu(` | `PRGM` → CTL |
| `Input`, `Disp`, `ClrHome` | `PRGM` → I/O |
| `sub(`, `inString(`, `length(`, `expr(`, `toString(` | `2nd` `0` (CATALOG) |
| `Str1`…`Str8` | `VARS` → 7:String |
| `gcd(`, `min(`, `max(` | `MATH` → NUM |
| `≠` | `2nd` `MATH` (TEST) |
| `ᴇ` | `2nd` `,` (EE) |
| `𝑖` | `2nd` `.` |
| `{` `}` | `2nd` `(` / `2nd` `)` |
| lines 19–20 (`If Str3="x"`…) | optional: skip them when typing it in by hand |

Note: the program sets the calculator to Func and Float mode (the normal settings).

`make_quadsolv.py` rebuilds `QUADSOLV.8xp` from `QUADSOLV.txt`
(`pip install tivars` first).

---

# CLOCKANG — Clock Angle Solver for the TI-84 Plus CE

Enter a time; get the angle of each hand and the angles between them.

```
CLOCK ANGLES
TIME          7 HR 24 MIN

HOUR HAND     222°
MINUTE HAND   144°
SMALLER ANGLE 78°
LARGER ANGLE  282°

ENTER = SOLVE ANOTHER
CLEAR = QUIT
```

* **Hour** must be a whole number 1–12 and **minutes** a whole number 0–59;
  anything else is asked again.
* Half-degree answers show as decimals (9:45 → smaller angle 22.5°).
* Press **ENTER** to solve another time, **CLEAR** to quit.

**How it works** (angles measured clockwise from 12):
hour hand = 30H + 0.5M (12 counts as 0), minute hand = 6M,
gap = |30H − 5.5M|; if that's over 180°, the smaller angle is 360° minus it.
Larger angle = 360° − smaller angle.

Install: send `CLOCKANG.8xp` with TI Connect CE (needs OS 5.2+, same as
QUADSOLV). Rebuild with `python3 make_quadsolv.py CLOCKANG.txt CLOCKANG.8xp`.

---

# XYRATIO — Ratio of x to y for the TI-84 Plus CE

For problems like *"If ax + by = cx − dy, find the ratio of x to y."*
Like QUADSOLV, it asks for the **left side**, then the **right side**, so no `=` key needed.

Left `AX+BY`, right `CX-DY` gives

```
PUT X TERMS ON ONE SIDE
AND Y TERMS ON THE OTHER
(C-A)X=(B+D)Y
DIVIDE BOTH SIDES
X/Y = (B+D)/(C-A)
X TO Y IS
(B+D) TO (C-A)
```

With numbers it simplifies: left `2X+3Y`, right `5X-4Y` → `X TO Y IS 7 TO 3`
(and `X/Y = 2.333333333`). Fractions work too: `X/2` and `Y/3` → 2 to 3.

* Letters are typed with `ALPHA` (A is `ALPHA` `MATH`, B is `ALPHA` `APPS`, …);
  X can be the `X,T,θ,n` key. Coefficients like `(A+B)X` or `2AX` are fine.
* Each term needs one X or one Y. It tells you if a term has both (`XY`),
  an `X²`, an X inside parentheses (multiply those out first), a term with
  no X or Y (then x/y isn't a fixed number), or if the X terms cancel.
* **How it works:** it splits each side into terms, moves the x terms to one
  side and the y terms to the other (flipping signs as it moves them), then
  divides: from (C−A)·x = (B+D)·y you get x/y = (B+D)/(C−A).
* ENTER solves another, CLEAR quits.

Install: send `XYRATIO.8xp` with TI Connect CE (OS 5.2+).
Rebuild with `python3 make_quadsolv.py XYRATIO.txt XYRATIO.8xp`.
