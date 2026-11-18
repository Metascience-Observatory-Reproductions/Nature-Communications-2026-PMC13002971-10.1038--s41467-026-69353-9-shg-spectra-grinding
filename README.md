# Reproducing data in "Mechanochemical engineering of chiroptical properties in indium-based chiral metal halides by grinding" with a random number generator

**Summary**

- In the source-data file's sheet `Fig. 5` (the data behind Fig. 5a, "The SHG Intensity of S-InSb, S-KBr, S-CsBr, S-GuaBr, S-MABr and S-FABr"), 981 published values in four columns (B, C, E, F; 301 rows each, 350–650 nm) are equal to uniform random numbers from NumPy's `RandomState(55)` (MATLAB `rng(55)`), mapped as `-10 + 20 * u`. All 875 values the screen flagged are among them.
- The four columns are consecutive 401-draw blocks of one stream (start positions 1253, 1654, 2456, 2857). The values reproduce at the printed precision (5 decimals, at most 6 significant figures).
- The other 223 cells of those columns differ from the generated noise: a peak at 426–433 nm, a feature at 509–522 nm and scattered rows. The published value minus the generated value is positive and large at the peak (up to 624), which is consistent with a generated noise term added to a separate signal. This is an inference; the signal itself is not reproduced.
- The paper presents these columns as measured SHG intensities ("we tested the SHG properties of the samples before and after grinding, excited by a 1 W 860 nm laser (Fig. 5a)"). It does not mention simulated or generated values in the data.
- Two other columns of Fig. 5a (D, G) and the six columns of Fig. 5b are not reproduced by seed 55, and the `rngdetect` screen run on them found no match.

## Paper

Junhong Wu, Hao Li, Jialu Wang, Xiaorui Yang, Tianyong Zhang, Bin Li, Shuang Jiang. "Mechanochemical engineering of chiroptical properties in indium-based chiral metal halides by grinding". *Nature Communications* 17, 2619 (2026). DOI: [10.1038/s41467-026-69353-9](https://doi.org/10.1038/s41467-026-69353-9). Europe PMC: [PMC13002971](https://europepmc.org/article/PMC/PMC13002971).

## Table or Dataset

The file `41467_2026_69353_MOESM6_ESM.xlsx` (Source Data) has one sheet per figure. Sheet `Fig. 5` has three blocks side by side: Fig. 5a (wavelength in column A, six "SHG Intensity" series in columns B–G, 301 rows, 350–650 nm), Fig. 5b (wavelength in column I, six series in J–O) and Fig. 5c (power and intensity, 10 rows). `fig5_source_data.csv` transcribes the sheet cell for cell (each series is labelled with its column letter). The screen's block table below names columns by their first data row (`SHG Intensity`, `9.29233`, `-2.6402`, `-0.42291`), because it read row 3 as the header; these are columns B, C, E and F.

What the paper says about these data (Results, "Enhancement of SHG by grinding"):

- "we tested the SHG properties of the samples before and after grinding, excited by a 1 W 860 nm laser (Fig. 5a)."
- "The SHG spectrum obtained under femtosecond laser excitation from 800 to 900 nm revealed efficient second-harmonic conversion (Fig. 5b)."
- Fig. 5 legend: "a The SHG Intensity of S-InSb, S-KBr, S-CsBr, S-GuaBr, S-MABr and S-FABr. b Wavelength-dependent SHG spectra of S-MABr excited from 800 to 900 nm laser." and "Source data are provided as a Source data file."
- Data availability: "The data that support the findings of this study are available from the corresponding authors upon request." followed by the crystallographic deposits and "Source data are provided with this paper."

No sentence in the Methods, captions or data availability statement says that any of the values were simulated or generated. The only use of "simulate" is about a different analysis: "we performed density functional theory (DFT) calculations to simulate the interaction between S-InSb and MABr." (Results, Grinding mechanism).

## Finding

```python
import numpy as np
rs = np.random.RandomState(55)            # MATLAB: rng(55)
noise = -10 + 20 * rs.random_sample(3158)  # uniform on [-10, 10)
col_C = noise[1253:1253 + 301]             # sheet rows 3-303 (350-650 nm)
col_B = noise[1654:1654 + 301]
col_F = noise[2456:2456 + 301]
col_E = noise[2857:2857 + 301]
```

- **Range and distribution.** Uniform on [-10, 10). The 981 reproduced values lie between -9.99168 and 9.97158 (`checks.py`, item 7).
- **Stream positions.** The four starts are 401 draws apart (1253, 1654, then 2456 and 2857, with a gap of 802 between them). 401 is the number of 1 nm steps from 350 to 750 nm; the sheet keeps the first 301. 1253 = 50 + 3 × 401, so three more 401-draw blocks (or other draws) precede column C. The positions that would continue the spacing (2055, 3258) do not reproduce columns D and G.
- **Per column.** B: 254 of 301 rows; C: 233; E: 239; F: 255.
- **Derived columns.** None: the reproduced values are the generated numbers themselves, with no rounding of inputs.
- **What the paper says.** It presents the columns as measured SHG spectra and does not say the values were simulated.

Run `python replay.py`; it prints, last line:

```
981 of 981 claimed cells reproduced (columns B, C, E, F; 223 further cells of these columns differ and are not claimed; all 875 of the screen's 875 values are among the claimed cells).
```

`octave --no-gui --quiet replay.m` prints `981 of 981 claimed cells reproduced in MATLAB/Octave (columns B, C, E, F).`

## Published vs generated values

Columns B, C, E, F of Fig. 5a, from `compare.csv` (generated values rounded as printed). The first rows, the peak region and the last rows are shown. *Italic* generated values are cells that do **not** reproduce (published and generated differ); the rest of the 301 rows are in `compare.csv`.

<table>
<tr><th rowspan="2">Wavelength (nm)</th><th colspan="2">column B</th><th colspan="2">column C</th><th colspan="2">column E</th><th colspan="2">column F</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>350</td><td>5.35262</td><td>5.35262</td><td>9.29233</td><td>9.29233</td><td>-2.6402</td><td>-2.6402</td><td>-0.42291</td><td>-0.42291</td></tr>
<tr><td>351</td><td>3.94685</td><td>3.94685</td><td>-9.38405</td><td>-9.38405</td><td>11.2853</td><td><i>-2.96111</i></td><td>2.48562</td><td>2.48562</td></tr>
<tr><td>352</td><td>-0.86805</td><td>-0.86805</td><td>7.77837</td><td>7.77837</td><td>7.40152</td><td><i>-7.2309</i></td><td>-3.38972</td><td>-3.38972</td></tr>
<tr><td>353</td><td>-3.87177</td><td>-3.87177</td><td>-6.09214</td><td>-6.09214</td><td>-9.57149</td><td><i>5.74509</i></td><td>3.58733</td><td>3.58733</td></tr>
<tr><td>354</td><td>-7.67671</td><td>-7.67671</td><td>-9.94778</td><td>-9.94778</td><td>3.69711</td><td>3.69711</td><td>-1.6332</td><td>-1.6332</td></tr>
<tr><td>355</td><td>-15.4077</td><td><i>3.90463</i></td><td>-5.70978</td><td>-5.70978</td><td>-2.69545</td><td>-2.69545</td><td>7.92718</td><td>7.92718</td></tr>
<tr><td>426</td><td>-1.34919</td><td><i>3.97186</i></td><td>24.9438</td><td><i>6.58928</i></td><td>6.06098</td><td><i>-2.79707</i></td><td>-4.54957</td><td><i>4.29089</i></td></tr>
<tr><td>427</td><td>28.9192</td><td><i>5.68498</i></td><td>147.678</td><td><i>6.60368</i></td><td>53.7674</td><td><i>4.56254</i></td><td>11.1958</td><td><i>3.2237</i></td></tr>
<tr><td>428</td><td>84.2627</td><td><i>6.58777</i></td><td>298.378</td><td><i>-1.81505</i></td><td>165.876</td><td><i>-9.67698</i></td><td>64.8485</td><td><i>-8.72355</i></td></tr>
<tr><td>429</td><td>203.449</td><td><i>8.83598</i></td><td>474.502</td><td><i>1.64217</i></td><td>284.648</td><td><i>1.15324</i></td><td>144.994</td><td><i>0.09138</i></td></tr>
<tr><td>430</td><td>322.532</td><td><i>-5.55848</i></td><td>628.065</td><td><i>3.99778</i></td><td>405.123</td><td><i>-7.45609</i></td><td>223.035</td><td><i>-5.74244</i></td></tr>
<tr><td>431</td><td>252.501</td><td><i>4.494</i></td><td>478.998</td><td><i>1.66176</i></td><td>311.1</td><td><i>-6.36123</i></td><td>159.875</td><td><i>-8.06634</i></td></tr>
<tr><td>432</td><td>149.413</td><td><i>-4.36222</i></td><td>304.709</td><td><i>-3.45279</i></td><td>184.779</td><td><i>-8.21327</i></td><td>88.5167</td><td><i>7.85018</i></td></tr>
<tr><td>433</td><td>45.6482</td><td><i>6.15622</i></td><td>153.716</td><td><i>-1.24771</i></td><td>68.6477</td><td><i>-5.47228</i></td><td>33.5074</td><td><i>8.12799</i></td></tr>
<tr><td>649</td><td>4.51521</td><td>4.51521</td><td>3.87121</td><td>3.87121</td><td>-2.24772</td><td><i>9.39727</i></td><td>-3.33615</td><td>-3.33615</td></tr>
<tr><td>650</td><td>5.68888</td><td><i>0.19813</i></td><td>-2.56983</td><td>-2.56983</td><td>14.359</td><td><i>1.24812</i></td><td>-3.7422</td><td>-3.7422</td></tr>
</table>

## Supporting observations (`python checks.py`)

Full output in `checks_output.txt`.

1. **Per column.** 254, 233, 239 and 255 of 301 cells reproduce in B, C, E, F (47, 68, 62, 46 differ).
2. **Where they differ.** At least three of the four columns differ at 426–433 nm, 509–522 nm and 615 nm. The remaining differences are scattered rows.
3. **The peak.** At 426–433 nm, published minus generated is -8.8 to 624.1 across the four columns; at 430 nm it is 328.1 (B), 624.1 (C), 412.6 (E), 228.8 (F).
4. **Peak position.** All six Fig. 5a series have their maximum at 430 nm, half of the 860 nm excitation named in the text. The Fig. 5b series peak at 400, 410, 420, 430, 440, 450 nm (the sheet does not label their excitation wavelengths).
5. **Quoted ratios.** The Fig. 5a maxima are 322.532 (B), 628.065 (C), 1155.21 (D), 405.123 (E), 223.035 (F), 38.7514 (G). D/F = 5.1795, which rounds to the text's "5.18 times compared to S-InSb"; the ratio uses the published values, which contain the reproduced noise. D/G = 29.81, against "29.71 times" for Y-cut quartz in the text; the sheet does not say which column, if any, is the quartz.
6. **Reuse.** Fig. 5b column M equals Fig. 5a column D in 301 of 301 rows.
7. **Outside the noise range.** 18, 22, 19 and 12 published values in B, C, E, F lie outside [-10, 10]; none is a reproduced cell.
8. **Power dependence.** The 10 points of Fig. 5c have a log-log slope of 1.783; the text says "The slope of ≈2 mW−1 in the linear fit of the logarithm plot".

## Not explained

- **The 223 differing cells in B, C, E, F** (peak, 509–522 nm, scattered rows such as E at 351–353 nm: published 11.2853, 7.40152, -9.57149 against generated -2.96111, -7.2309, 5.74509). The positive excess at the peak is consistent with a separate signal plus generated noise, but the signal is not available here, so this is not shown. The scattered rows have no explanation.
- **Fig. 5a columns D and G, Fig. 5b columns J–O.** 91–94 % of their values lie within ±10 as the noise columns do, but no offset of seed 55 reproduces more than 1 of 301 cells (`checks.py` item 8; `screen/` holds the `rngdetect` run on these columns with no match). Another seed, another generator or a different draw order is possible.
- **Stream gaps.** Draws 0–1252 (including three 401-draw blocks if the spacing holds) and positions 2055 and 3258 are not found in the sheet.
- **29.71** versus D/G = 29.81 (above).

## Open checks

- Raw instrument files and Supplementary Table 9 (the enhancement factors) are not part of the source data; the data are "available from the corresponding authors upon request".
- Other sheets of the workbook were screened by `rngdetect` (`screen/screen_findings.v2.json`, `screen_run_meta.json`); only Fig. 5 was flagged. This repository does not examine them further.
- No earlier version (preprint, thesis) of this work was searched for.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-13).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match; it does not establish how or why the values entered the paper.

## Technical notes

- NumPy's legacy `RandomState(55)` initialises MT19937 with `init_genrand(55)`; `random_sample()` makes a double from two 32-bit words (53 bits), the same as MATLAB's `rand` after `rng(55)`. GNU Octave loads the state from `mt19937_seed55_state.txt` (624 words from `RandomState(55).get_state()[1]`, then `1`).
- Stream positions are 0-based draw counts. The generator is the `numpy_legacy:uniform` family of the screen. The first 50 draws are not seen in the data.
- Tolerance for "reproduced": half the last printed digit (printed values have 5 decimals, or 6 significant figures from 10 up).

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2515)` | `rng(55)`, then `-10 + 20 * rand(2515, 1)` | 2456–2514 | 59 of 59 |
| F1B2 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2906)` | `rng(55)`, then `-10 + 20 * rand(2906, 1)` | 2861–2905 | 45 of 45 |
| F1B3 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(3103)` | `rng(55)`, then `-10 + 20 * rand(3103, 1)` | 3059–3102 | 44 of 44 |
| F1B4 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1493)` | `rng(55)`, then `-10 + 20 * rand(1493, 1)` | 1450–1492 | 43 of 43 |
| F1B5 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2671)` | `rng(55)`, then `-10 + 20 * rand(2671, 1)` | 2629–2670 | 42 of 42 |
| F1B6 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1888)` | `rng(55)`, then `-10 + 20 * rand(1888, 1)` | 1850–1887 | 38 of 38 |
| F1B7 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2721)` | `rng(55)`, then `-10 + 20 * rand(2721, 1)` | 2683–2720 | 38 of 38 |
| F1B8 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2982)` | `rng(55)`, then `-10 + 20 * rand(2982, 1)` | 2947–2981 | 35 of 35 |
| F1B9 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1808)` | `rng(55)`, then `-10 + 20 * rand(1808, 1)` | 1777–1807 | 31 of 31 |
| F1B10 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1688)` | `rng(55)`, then `-10 + 20 * rand(1688, 1)` | 1661–1687 | 27 of 27 |
| F1B11 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1280)` | `rng(55)`, then `-10 + 20 * rand(1280, 1)` | 1253–1279 | 27 of 27 |
| F1B12 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1410)` | `rng(55)`, then `-10 + 20 * rand(1410, 1)` | 1384–1409 | 26 of 26 |
| F1B13 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1544)` | `rng(55)`, then `-10 + 20 * rand(1544, 1)` | 1519–1543 | 25 of 25 |
| F1B14 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(3055)` | `rng(55)`, then `-10 + 20 * rand(3055, 1)` | 3030–3054 | 25 of 25 |
| F1B15 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1924)` | `rng(55)`, then `-10 + 20 * rand(1924, 1)` | 1902–1923 | 22 of 22 |
| F1B16 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1380)` | `rng(55)`, then `-10 + 20 * rand(1380, 1)` | 1358–1379 | 22 of 22 |
| F1B17 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2573)` | `rng(55)`, then `-10 + 20 * rand(2573, 1)` | 2551–2572 | 22 of 22 |
| F1B18 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1710)` | `rng(55)`, then `-10 + 20 * rand(1710, 1)` | 1689–1709 | 21 of 21 |
| F1B19 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1847)` | `rng(55)`, then `-10 + 20 * rand(1847, 1)` | 1826–1846 | 21 of 21 |
| F1B20 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1515)` | `rng(55)`, then `-10 + 20 * rand(1515, 1)` | 1494–1514 | 21 of 21 |
| F1B21 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2932)` | `rng(55)`, then `-10 + 20 * rand(2932, 1)` | 2911–2931 | 21 of 21 |
| F1B22 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1758)` | `rng(55)`, then `-10 + 20 * rand(1758, 1)` | 1738–1757 | 20 of 20 |
| F1B23 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2597)` | `rng(55)`, then `-10 + 20 * rand(2597, 1)` | 2578–2596 | 19 of 19 |
| F1B24 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1446)` | `rng(55)`, then `-10 + 20 * rand(1446, 1)` | 1428–1445 | 18 of 18 |
| F1B25 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1730)` | `rng(55)`, then `-10 + 20 * rand(1730, 1)` | 1713–1729 | 17 of 17 |
| F1B26 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1947)` | `rng(55)`, then `-10 + 20 * rand(1947, 1)` | 1931–1946 | 16 of 16 |
| F1B27 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '9.29233' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1325)` | `rng(55)`, then `-10 + 20 * rand(1325, 1)` | 1309–1324 | 16 of 16 |
| F1B28 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(3008)` | `rng(55)`, then `-10 + 20 * rand(3008, 1)` | 2992–3007 | 16 of 16 |
| F1B29 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2757)` | `rng(55)`, then `-10 + 20 * rand(2757, 1)` | 2741–2756 | 16 of 16 |
| F1B30 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2532)` | `rng(55)`, then `-10 + 20 * rand(2532, 1)` | 2517–2531 | 15 of 15 |
| F1B31 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2739)` | `rng(55)`, then `-10 + 20 * rand(2739, 1)` | 2724–2738 | 15 of 15 |
| F1B32 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column 'SHG Intensity' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(1776)` | `rng(55)`, then `-10 + 20 * rand(1776, 1)` | 1762–1775 | 14 of 14 |
| F1B33 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(3137)` | `rng(55)`, then `-10 + 20 * rand(3137, 1)` | 3124–3136 | 13 of 13 |
| F1B34 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-0.42291' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(2615)` | `rng(55)`, then `-10 + 20 * rand(2615, 1)` | 2602–2614 | 13 of 13 |
| F1B35 | 41467_2026_69353_MOESM6_ESM.xlsx [Fig. 5], column '-2.6402' | `np.random.seed(55)`, then `-10 + 20 * np.random.random_sample(3155)` | `rng(55)`, then `-10 + 20 * rand(3155, 1)` | 3143–3154 | 12 of 12 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **MATLAB.** `rng(seed); rand` gives the same stream as NumPy's `RandomState(seed).random_sample`;
  `rng('default')` is seed 5489. `replay.m` runs in MATLAB and in GNU Octave (Octave loads the
  MT19937 state file).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `fig5_source_data.csv` | transcription of the sheet `Fig. 5` of the Source Data file |
| `replay.py` | regenerates the noise with NumPy, compares every cell, writes `compare.csv` |
| `replay.m`, `mt19937_seed55_state.txt` | the same recipe for MATLAB / GNU Octave |
| `compare.csv` | published, generated and difference for columns B, C, E, F |
| `checks.py`, `checks_output.txt` | consistency checks and their output |
| `screen/` | `rngdetect` output (findings, run metadata, run on the unreproduced columns) |
| `requirements.txt` | `numpy` |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, `replay.m` (MATLAB/Octave), and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui --quiet replay.m
cd rngdetect_replay_kit && python replay.py && octave --no-gui --quiet replay.m
```

**Funding stated** (Acknowledgements). "We are grateful to the National Natural Science Foundation of China (22278315)."

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.
