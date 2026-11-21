# actes/main.go: included to be read; it does not run from this repository

`main.go` wrote `data/figures/actes-subjects.csv` and
`data/figures/actes-alpha1-windows.csv` from the public ACTES data set
(PhysioNet, "Cardiorespiratory measurement from graded cycloergometer exercise
testing", version 1.0.0: `subject-info.csv` and `test_measure.csv`):

```sh
go run ./paper/figures/actes <ACTES folder> paper/figures/data   # in the working repository
```

What it needs, and why that is absent here:

- **The analysis code** (the Go package
  `github.com/LOGIXMOTION/logix-pulse-lab/internal/analysis`, the analysis code
  of server version 0.12.0): it calls `Alpha1ThresholdHeartRateOfBeatTimes`
  for each subject's estimate and `LabAnalyzeBeatTimes` for the α1 windows.
  The analysis code is not public at present (the paper's Code availability
  statement), so the import cannot be resolved and `go run` fails here.
- **The ACTES data set**: public; download it from PhysioNet
  (https://doi.org/10.13026/2qs3-kh43) and give its folder as the first
  argument. It is not copied into this repository.
- A Go module around it (`go.mod`), which belongs to the working repository.

What the program itself computes, readable here: the reference heart rate at
VT1 (VT1 placed within its one-minute stage by power, heart rate averaged over
±30 s), each subject's effort end, and the shift of the beat times by 6 s
behind one dummy beat so that the windows start at the first real beat as in
the benchmark. Its outputs are committed, and `scripts/figures/threshold.py`
re-implements the threshold rule from the paper's equations and checks it
against them.
