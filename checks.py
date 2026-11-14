"""Consistency checks on the 'Fig. 5' sheet of the source data (fig5_source_data.csv).
Needs NumPy only.  Run: python checks.py"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "fig5_source_data.csv", newline="")))
H = {k: k for k in rows[0]}


def col(name):
    return np.array([float(r[name]) if r[name] != "" else np.nan for r in rows])


wl = col("Fig. 5a Wavelength [A]")
A = {c: col(f"Fig. 5a SHG Intensity [{c}]") for c in "BCDEFG"}
B5 = {c: col(f"Fig. 5b SHG Intensity [{c}]") for c in "JKLMNO"}
START = {"C": 1253, "B": 1654, "F": 2456, "E": 2857}
noise = -10 + 20 * np.random.RandomState(55).random_sample(20000)


def tol(p):
    mag = np.floor(np.log10(np.abs(p)))
    return 0.5 * 10.0 ** (-np.minimum(5, 5 - mag)) * (1 + 1e-9)


gen = {c: noise[s:s + 301] for c, s in START.items()}
same = {c: np.abs(A[c] - gen[c]) <= tol(A[c]) for c in START}
diff = {c: A[c] - gen[c] for c in START}

print("1. Reproduced cells per column, and the differing rows")
for c in "BCEF":
    bad = np.where(~same[c])[0]
    print(f"   column {c}: {same[c].sum()} of 301 reproduced; {len(bad)} differ, "
          f"{int((np.abs(diff[c][bad]) > 1).sum())} of them by more than 1 intensity unit")

print("2. Wavelengths (nm) at which at least 3 of the 4 columns differ from the generated noise")
nd = sum((~same[c]).astype(int) for c in "BCEF")
w = [int(x) for x in wl[nd >= 3]]
print("  ", w)

print("3. Published minus generated at 426-433 nm (the peak region)")
for c in "BCEF":
    m = (wl >= 426) & (wl <= 433)
    print(f"   column {c}: published - generated at 426..433 nm = "
          + ", ".join(f"{d:.1f}" for d in diff[c][m]))

print("4. Wavelength of the maximum of each series (Fig. 5a columns B-G), and of Fig. 5b columns J-O")
print("   5a:", {c: int(wl[np.nanargmax(A[c])]) for c in A})
print("   5b:", {c: int(col('Fig. 5b Wavelength [I]')[np.nanargmax(B5[c])]) for c in B5})
print("   (the text: 'excited by a 1 W 860 nm laser'; 430 nm is half of 860 nm)")

print("5. Peak heights and the ratios the text quotes")
mx = {c: np.nanmax(A[c]) for c in A}
print("   maxima:", {c: float(v) for c, v in mx.items()})
print(f"   D / F = {mx['D'] / mx['F']:.4f}   (text: 'an enhancement of 5.18 times compared to S-InSb')")
print(f"   D / G = {mx['D'] / mx['G']:.4f}   (text: '29.71 times compared to the standard sample Y-cut quartz';"
      " which column is the quartz is not stated)")

print("6. Fig. 5b column M against Fig. 5a column D")
print(f"   identical in {int((B5['M'] == A['D']).sum())} of 301 rows")

print("7. Values outside [-10, 10]")
for c in "BCEF":
    out = np.abs(A[c]) > 10
    print(f"   column {c}: {int(out.sum())} published values outside [-10, 10]; "
          f"{int((out & same[c]).sum())} of them are reproduced cells (the generated noise cannot leave the range)")
allv = np.concatenate([A[c][same[c]] for c in "BCEF"])
print(f"   range of the {len(allv)} reproduced values: {allv.min():.5f} .. {allv.max():.5f}")

print("8. The columns not reproduced (D, G in Fig. 5a; J-O in Fig. 5b): best consistent stream offset")
srt = np.argsort(noise)
gs = noise[srt]


def best_offset(v):
    hits = {}
    for i, x in enumerate(v):
        if x == 0 or np.isnan(x):
            continue
        t = float(tol(np.array([x]))[0])
        for p in srt[np.searchsorted(gs, x - t):np.searchsorted(gs, x + t)]:
            hits[p - i] = hits.get(p - i, 0) + 1
    o, k = max(hits.items(), key=lambda t: t[1])
    return int(o), k


for label, v in [("5a B", A["B"]), ("5a C", A["C"]), ("5a E", A["E"]), ("5a F", A["F"]),
                 ("5a D", A["D"]), ("5a G", A["G"])] + [(f"5b {c}", B5[c]) for c in "JKLMNO"]:
    o, k = best_offset(v)
    print(f"   {label}: {100 * np.nanmean(np.abs(v) <= 10):.0f} % of values within +-10;", end="")
    print(f" best offset {o:5d} matches {k:3d} of 301 cells"
          + ("" if k >= 20 else "   (chance level: no offset reproduces it)"))
print("   offsets that continue the 401-draw spacing: 2055 (column D) and 3258 (column G):")
for c, s in [("D", 2055), ("G", 3258)]:
    n = int((np.abs(A[c] - noise[s:s + 301]) <= tol(A[c])).sum())
    print(f"   column {c}: {n} of 301 cells equal noise[{s}:{s + 301}]")

print("9. Fig. 5c: log-log slope of SHG intensity against power (text: 'The slope of ≈2 mW−1 in the linear fit of the logarithm plot')")
p = col("Fig. 5c Power [Q]")
y = col("Fig. 5c SHG Intensity [R]")
m = ~np.isnan(p)
sl = np.polyfit(np.log10(p[m]), np.log10(y[m]), 1)[0]
print(f"   {int(m.sum())} points, slope = {sl:.3f}")
