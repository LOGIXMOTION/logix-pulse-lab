# Logix Pulse: data and figure scripts of the methods paper

This repository holds the data and scripts behind the paper

> Aneesh Prasobhan. *How Logix Pulse analyses a Polar H10 recording: every
> step, the strap's built-in filter, and what the results can support.*
> LOGIXMOTION. Version 2, 24 November 2026. (`paper/logix-pulse-methods.pdf`)

The paper specifies, with every equation and parameter, the analysis that the
Logix Pulse app (free, Android) applies to the ECG and acceleration of the
Polar H10 chest strap, measures the strap's built-in high-pass filter on the
bench, and reports benchmarks on public data. As the paper promised, this
repository publishes the author's own H10 recordings, the bench recordings,
the benchmark record behind every validation figure, the data behind each
figure and the scripts that produce them.

Version 2 of the paper (24 November 2026) describes server version 0.13.0,
which shows no QT and no QTc for a recording whose single beats disagree; its
second page lists what changed. Version 1 (21 November 2026) stays in this
repository's history:
https://github.com/LOGIXMOTION/logix-pulse-lab/blob/fbceb404b891d5b275516a56ce5740e694811690/paper/logix-pulse-methods.pdf

## Contents

| Folder or file | What it holds |
|---|---|
| `paper/` | the paper (PDF, version 2, 46 pages) |
| `data/recordings/` | the author's own Polar H10 recordings (ECG, the strap's beat intervals, accelerometer): short rest and exercise test recordings, two paced-breathing recordings and one exercise ramp; see its `README.md` |
| `data/bench/` | the bench recordings of the strap-filter measurement (18 November 2026): the strap's recordings of a signal generator and the generator's and oscilloscope's records; see its `README.md` |
| `data/benchmarks/` | `benchmark-record-2026-11-24.json`, the benchmark run every validation figure of version 2 quotes, and `benchmark-record-2026-11-20.json`, the run version 1 quoted |
| `data/figures/` | the tables the paper's figures are drawn from |
| `scripts/figures/` | the scripts that write those tables or print the paper's controls; the four Python scripts run on this repository (one also needs the public ACTES data set), see its `README.md` |
| `program/` | about Logix Pulse Lab, the program that runs the analysis on your own recordings (downloads on the Releases page) |
| `DATA-SOURCES.md` | the public data sets behind the benchmark and figure numbers, their licences and the credit they require |
| `LICENSE-DATA`, `LICENSE-SCRIPTS` | the licences (see below) |
| `CITATION.cff` | how to cite this repository |

To regenerate the figure tables from the data here (Python 3; `strap.py`
needs numpy):

```sh
python3 scripts/figures/breathing.py
python3 scripts/figures/threshold.py
python3 scripts/figures/strap.py
```

Each writes its tables in `data/figures/` byte for byte as committed.
`scripts/figures/threshold_controls.py` prints the paper's controls of the
threshold result once the public ACTES data set is downloaded (see
`scripts/figures/README.md`).

## What is not here, and why

- **The analysis code** is not public at present. Two figure scripts
  (`scripts/figures/actes/main.go`, `scripts/figures/timing/main.go`) call it;
  they are included so that their computation can be read, and their outputs
  are in `data/figures/`. Research groups can run the analysis on their own
  recordings with the program (`program/`).
- **App users' recordings**: none. Every recording here is the author's own,
  of himself or of a signal generator; the generator played, among other
  signals, two ECGs of a public data set (LUDB, see `DATA-SOURCES.md`).
- **The public data sets** are not copied here, apart from the short excerpts
  listed in `DATA-SOURCES.md`; download them from PhysioNet.
- **The paper's LaTeX sources**, its development notes, test reports and
  reviews are not part of this repository.

## How to cite

Cite the paper, and this repository with the details in `CITATION.cff`. When
you use the numbers derived from public data sets, cite those data sets too
(`DATA-SOURCES.md`).

## Licences

Copyright 2026 Aneesh Prasobhan and LOGIXMOTION.

- The author's data (recordings, bench recordings, benchmark record, figure
  tables): Creative Commons Attribution 4.0 International (`LICENSE-DATA`).
- The scripts: MIT (`LICENSE-SCRIPTS`).
- Numbers and excerpts that come from public data sets keep their own
  licences (ODC-By 1.0 or CC BY 4.0), as `DATA-SOURCES.md` states.
- The program: its own terms (`program/PROGRAM-LICENSE.txt`).

## Research use only

The recordings, numbers and the program are for research. Nothing here is a
medical device or a medical measurement; do not use any of it to diagnose,
treat or monitor anyone, or to make decisions about anyone's health.

## Contact

Aneesh Prasobhan, LOGIXMOTION: aneesh@logixmotion.com, or open an issue in
this repository (https://github.com/LOGIXMOTION/logix-pulse-lab/issues).
