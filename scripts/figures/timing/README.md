# timing/main.go: included to be read; it does not run from this repository

`main.go` wrote `data/figures/strap-timing.csv` and printed the strap timing
row of Table 1: on the author's recordings that carry the strap's RR file, the
beat intervals of the analysis against the strap's own RR values.

```sh
go run ./paper/figures/timing paper/figures/data/strap-timing.csv   # in the working repository
```

What it needs, and why that is absent here:

- **The analysis code** (the Go package
  `github.com/LOGIXMOTION/logix-pulse-lab/internal/analysis`, the analysis code
  of server version 0.12.0): it calls `LabBeatTimeline` for the detected beats,
  their labels and the corrected intervals, and `ModuleVersions`. The analysis
  code is not public at present (the paper's Code availability statement), so
  the import cannot be resolved and `go run` fails here.
- **The recordings**: they are in this repository, under other paths. The
  program names them by their paths in the working repository:

| Path in `main.go` | Here |
|---|---|
| `internal/analysis/testdata/h10_0031_morning_check_185s` | `data/recordings/h10_0031_morning_check_185s` |
| `internal/analysis/testdata/h10_0128_rest_156s` | `data/recordings/h10_0128_rest_156s` |
| `internal/analysis/testdata/h10_1134_rest_167s` | `data/recordings/h10_1134_rest_167s` |
| `internal/analysis/testdata/h10_2142_rest_138s` | `data/recordings/h10_2142_rest_138s` |
| `internal/analysis/testdata/h10_2201_rest_163s` | `data/recordings/h10_2201_rest_163s` |
| `internal/analysis/testdata/h10_1752_cycling_303s` | `data/recordings/h10_1752_cycling_303s` |
| `internal/analysis/testdata/h10_1758_cycling_301s` | `data/recordings/h10_1758_cycling_301s` |
| `internal/usecase/testdata/paced_breathing_r1` | `data/recordings/paced_breathing_r1` |

- A Go module around it (`go.mod`), which belongs to the working repository.

The matching of each strap value to an interval (search from 4 s before to
0.5 s after the strap's time stamp, the smallest summed difference over the
interval and two neighbours on each side, only raw intervals between two
consecutive normal beats compared) is in `main.go` itself and readable here.
