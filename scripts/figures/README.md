# Figure scripts

The scripts that write the tables in `data/figures/`. Run them from the
repository's root with Python 3 (`strap.py` and `threshold_controls.py` need
numpy); each overwrites its tables in `data/figures/`, and on this
repository's data they write them byte for byte as they are committed
(checked with Python 3.15 and numpy 2.5.4).

| Script | Writes | Reads | Runs on this repository alone? |
|---|---|---|---|
| `breathing.py` | `paced-phone.csv`, `paced-acc.csv`, `paced-ecg.csv` | `data/figures/paced-breathing.csv` | yes (standard library) |
| `threshold.py` | `actes-agreement.csv`, `actes-example.csv`, `actes-example-fit.csv`; prints the agreement statistics | `data/figures/actes-subjects.csv`, `actes-alpha1-windows.csv` | yes (standard library); it also checks that the paper's threshold rule (Methods M9), re-implemented from the paper's equations, reproduces the server's estimate for every subject |
| `strap.py` | `strap-response.csv`, `strap-beat.csv`; prints the beat count, lag and gain | the paper's equations; `data/bench/h10_bench_ludb5_ii/` | yes (numpy) |
| `threshold_controls.py` | prints only: the ACTES agreement with confidence intervals, the windows left out per subject, the detrending control | `data/figures/actes-*.csv`, the ACTES data set, and `dfa_threshold.py` beside it | yes, once the public ACTES data set is downloaded (below; numpy) |
| `dfa_threshold.py` | nothing (a module `threshold_controls.py` imports) | — | — |
| `actes/main.go` | `actes-subjects.csv`, `actes-alpha1-windows.csv` | the ACTES data set | **no**: needs the analysis code, which is not public (see `actes/README.md`) |
| `timing/main.go` | `strap-timing.csv`; prints the per-recording table | the author's recordings with the strap's RR file | **no**: needs the analysis code (see `timing/README.md`) |

```sh
python3 scripts/figures/breathing.py
python3 scripts/figures/threshold.py
python3 scripts/figures/strap.py
```

The two Go programs are included so that a reader can see exactly how
`actes-*.csv` and `strap-timing.csv` were computed; their outputs are
committed in `data/figures/`.

## `threshold_controls.py`, `dfa_threshold.py` and the ACTES data

`dfa_threshold.py` computes DFA α1 and the α1 half of the threshold estimate
(Methods M1, M3, M5, M6, M7, M9). It was written during the paper's review by
an independent reader, from the paper's text alone, without the analysis code,
and it reproduces every published ACTES window and estimate of the analysis to
1e-10. It is published unchanged. Its comments tag every choice the paper left
open as `G-xx`; the list it mentions (`GUESSES.txt`) is not included.

`threshold_controls.py` also needs the public ACTES data set (Chabert et al.,
PhysioNet, "Cardiorespiratory measurement from graded cycloergometer exercise
testing", version 1.0.0, https://doi.org/10.13026/2qs3-kh43, ODC-By 1.0; open
access, no account needed). Download it, check it and run the script:

```sh
wget -r -N -c -np https://physionet.org/files/actes-cycloergometer-exercise/1.0.0/
(cd physionet.org/files/actes-cycloergometer-exercise/1.0.0 && sha256sum -c SHA256SUMS.txt)
python3 scripts/figures/threshold_controls.py physionet.org/files/actes-cycloergometer-exercise/1.0.0
```

(or download the zip from
https://physionet.org/content/actes-cycloergometer-exercise/get-zip/1.0.0/ and
give the unpacked folder). Without an argument the script looks in
`~/.cache/physionet/actes-cycloergometer-exercise`. It reads `test_measure.csv`
and prints the numbers the paper quotes for the agreement, the windows left
out and the detrending control.

## Changes against the paper's working copies

Only paths were changed, for this repository's layout:

- `breathing.py`, `threshold.py`: the data folder is `data/figures/` (was
  `data/` beside the script); the docstrings name the new paths.
- `strap.py`: the bench loop is read from `data/bench/h10_bench_ludb5_ii/`
  (was the analysis code's test data folder) and the tables are written to
  `data/figures/`; the docstring names the new paths.
- `threshold_controls.py`: the data folder is `data/figures/`; the reader's
  re-implementation `dfa_threshold.py` is imported from beside the script (was
  a review folder of the working repository); the docstring names the new
  paths.
- `dfa_threshold.py`: unchanged.
- `actes/main.go`, `timing/main.go`: unchanged (they keep the working
  repository's paths; see their `README.md`).

## Licence

MIT (`LICENSE-SCRIPTS`), copyright Aneesh Prasobhan and LOGIXMOTION.
