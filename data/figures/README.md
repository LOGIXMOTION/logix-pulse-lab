# The tables behind the paper's figures

The paper's figures are drawn from these tables. `scripts/figures/` holds the
scripts that write them (see its `README.md` for the commands).

| File | Figure or table | Written by | Source |
|---|---|---|---|
| `actes-subjects.csv` | threshold figure (per subject: reference heart rate at VT1, the estimate, the effort's end) | `scripts/figures/actes/main.go` | ACTES (public, PhysioNet) and the analysis code (not public) |
| `actes-alpha1-windows.csv` | threshold figure (α1 windows of every subject) | `scripts/figures/actes/main.go` | as above |
| `actes-agreement.csv` | threshold figure, panel b | `scripts/figures/threshold.py` | the two tables above |
| `actes-example.csv`, `actes-example-fit.csv` | threshold figure, panel a (subject 13) | `scripts/figures/threshold.py` | the two tables above |
| `strap-response.csv` | strap-filter figure, panel a | `scripts/figures/strap.py` | the paper's equations (pole, restore) |
| `strap-beat.csv` | strap-filter figure, panel b | `scripts/figures/strap.py` | `data/bench/h10_bench_ludb5_ii` |
| `strap-timing.csv` | Table 1, strap timing row | `scripts/figures/timing/main.go` | the author's recordings in `data/recordings/` and the analysis code (not public) |
| `paced-breathing.csv` | Supplementary Fig. S1 | transcribed by hand from the development study's table (its header says so) | the author's two paced recordings |
| `paced-phone.csv`, `paced-acc.csv`, `paced-ecg.csv` | Supplementary Fig. S1 | `scripts/figures/breathing.py` | `paced-breathing.csv` |

## Third-party content

The `actes-*.csv` tables contain information from the ACTES data set
(Chabert et al., PhysioNet, version 1.0.0), made available under the ODC
Attribution License 1.0; the columns `age` and `vt1_watts` of
`actes-subjects.csv` are copied from its `subject-info.csv`. `strap-beat.csv`
contains, in `played_uv`, the median beat of a loop of LUDB record 5, lead II
(ODC-By 1.0). See `DATA-SOURCES.md`.

## Licence

CC BY 4.0 (`LICENSE-DATA`), copyright Aneesh Prasobhan and LOGIXMOTION,
except the third-party content above, which stays under its own licence.
