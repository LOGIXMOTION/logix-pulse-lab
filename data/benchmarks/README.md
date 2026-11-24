# The benchmark records

`benchmark-record-2026-11-24.json` is the one benchmark run of 24 November 2026
that every validation figure of version 2 of the paper quotes (Supplementary
Methods S8): all benchmarks of the analysis code of server version 0.13.0
(commit `1d7dc97`, released as `v0.13.0` without a change to the analysis
code), run on public data resampled to 130 Hz.

`benchmark-record-2026-11-20.json` is the run of 20 November 2026 that version
1 quoted: server version 0.12.0 (commit `9a4ce60`, tag `v0.12.0`). The two
differ in the figures that depend on which QTs the server shows (Table 4 of
the paper).

Fields: `date` (of the run, UTC), `commit`, `commit_date`, `commit_subject`,
`branch`, `toolchain`, `uncommitted_paths` (empty: the run was made on a clean
tree), `sample_rate_hz`, `modules` (the version of every analysis module), and
`benchmarks`: per benchmark an `id`, a `title`, its `scope` (data and scoring),
the `modules` it exercises and its `figures` (`id`, `label`, `value`, `unit`,
and whether higher or lower is `better`).

Each record holds summary figures only (187 numbers over 11 benchmarks on
24 November, 159 on 20 November), no
record, beat or sample of any data set. They are computed from the MIT-BIH
Arrhythmia, MIT-BIH Noise Stress Test, MIT-BIH Atrial Fibrillation, QT,
LUDB, BIDMC, ACTES and Challenge 2017 databases and the two FDA ECG studies
(ODC-By 1.0), and from PTB-XL and PTB-XL+ (CC BY 4.0); see `DATA-SOURCES.md`
for their licences and the citations they require.

## Licence

CC BY 4.0 (`LICENSE-DATA`), copyright Aneesh Prasobhan and LOGIXMOTION, with
the notices of `DATA-SOURCES.md`.
