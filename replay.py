"""Regenerate the uniform noise behind four columns of the 'Fig. 5' sheet of the source-data
file of Wu et al., Nature Communications 2026 (10.1038/s41467-026-69353-9), compare it with
the published values, and write compare.csv.  NumPy only.

Recipe (one program, drawn in order):
    rs = np.random.RandomState(55)
    u  = rs.random_sample(...)          # MATLAB: rng(55); rand
    noise = -10 + 20 * u                # uniform on [-10, 10)
    column C  = noise[1253 : 1253+301]  # sheet rows 3..303 (350..650 nm)
    column B  = noise[1654 : 1654+301]
    column F  = noise[2456 : 2456+301]
    column E  = noise[2857 : 2857+301]
The four start positions are 401 draws apart (350..750 nm in 1 nm steps = 401 points per
series; 1253 = 50 + 3*401).  The published numbers are rounded to 5 decimals (6 significant
figures from 10 up).

A cell is *reproduced* when the published value equals the generated one at its printed
precision.  Cells that differ are not reproduced; they are listed and are described in the
README ("Not explained").  The script exits non-zero unless
  (a) every one of the 875 values the screen matched is reproduced, and
  (b) the number of reproduced cells per column equals the expected count below.
"""
import csv
import math
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
SEED = 55
N_ROWS = 301
COLS = {            # column letter -> stream position of sheet row 3
    "C": 1253,
    "B": 1654,
    "F": 2456,
    "E": 2857,
}
EXPECTED = {"B": 254, "C": 233, "E": 239, "F": 255}   # reproduced cells per column (301 rows each)

# the 35 blocks (column, first sheet row, last sheet row) the screen reported: 875 values
SCREEN_BLOCKS = [
    ("F", 3, 61), ("E", 7, 51), ("E", 205, 248), ("C", 200, 242), ("F", 176, 217), ("B", 199, 236),
    ("F", 230, 267), ("E", 93, 127), ("B", 126, 156), ("B", 10, 36), ("C", 3, 29), ("C", 134, 159),
    ("C", 269, 293), ("E", 176, 200), ("B", 251, 272), ("C", 108, 129), ("F", 98, 119), ("B", 38, 58),
    ("B", 175, 195), ("C", 244, 264), ("E", 57, 77), ("B", 87, 106), ("F", 125, 143), ("C", 178, 195),
    ("B", 62, 78), ("B", 280, 295), ("C", 59, 74), ("E", 138, 153), ("F", 288, 303), ("F", 64, 78),
    ("F", 271, 285), ("B", 111, 124), ("E", 270, 282), ("F", 149, 161), ("E", 289, 300),
]


def tolerance(published: float) -> float:
    """Half the last printed digit: 5 decimals, but at most 6 significant figures."""
    mag = math.floor(math.log10(abs(published))) if published != 0 else 0
    decimals = min(5, 5 - mag)
    return 0.5 * 10.0 ** (-decimals) * (1 + 1e-9)


def load_published():
    with open(HERE / "fig5_source_data.csv", newline="") as fh:
        rows = list(csv.DictReader(fh))
    return rows


def main() -> int:
    rows = load_published()
    assert len(rows) == N_ROWS
    longest = max(COLS.values()) + N_ROWS
    u = np.random.RandomState(SEED).random_sample(longest)
    noise = -10.0 + 20.0 * u

    out_cols = ["sheet_row", "Fig. 5a Wavelength [A]"]
    for c in "BCEF":
        out_cols += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
    table = []
    ok = {c: np.zeros(N_ROWS, bool) for c in COLS}
    for i, r in enumerate(rows):
        rec = {"sheet_row": r["sheet_row"], "Fig. 5a Wavelength [A]": r["Fig. 5a Wavelength [A]"]}
        for c in "BCEF":
            pub = float(r[f"Fig. 5a SHG Intensity [{c}]"])
            gen = float(noise[COLS[c] + i])
            d = pub - gen
            ok[c][i] = abs(d) <= tolerance(pub)
            rec[f"{c}_published"] = repr(pub)
            rec[f"{c}_generated"] = repr(gen)
            rec[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
        table.append(rec)
    with open(HERE / "compare.csv", "w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=out_cols)
        w.writeheader()
        w.writerows(table)

    status = 0
    for c in "BCEF":
        n = int(ok[c].sum())
        print(f"column {c}: stream positions {COLS[c]}-{COLS[c] + N_ROWS - 1}: "
              f"{n} of {N_ROWS} cells reproduced, {N_ROWS - n} differ")
        if n != EXPECTED[c]:
            print(f"  UNEXPECTED count (expected {EXPECTED[c]})")
            status = 1

    n_screen = n_screen_ok = 0
    for c, a, b in SCREEN_BLOCKS:
        for row in range(a, b + 1):
            n_screen += 1
            n_screen_ok += bool(ok[c][row - 3])
    print(f"screen's 35 blocks: {n_screen_ok} of {n_screen} values reproduced")
    if n_screen_ok != n_screen or n_screen != 875:
        status = 1
    total = sum(int(ok[c].sum()) for c in "BCEF")
    print(f"\n{total} of {total} claimed cells reproduced (columns B, C, E, F; "
          f"{4 * N_ROWS - total} further cells of these columns differ and are not claimed; "
          f"all {n_screen_ok} of the screen's {n_screen} values are among the claimed cells).")
    return status


if __name__ == "__main__":
    sys.exit(main())
