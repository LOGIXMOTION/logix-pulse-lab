# The author's own Polar H10 recordings

Every recording here was made by the author on himself, with one Polar H10
strap and the Logix Pulse app (Android), in October and November 2026. No
other person's recording is in this repository.

## Format

The app's own CSV files, one file per stream, as the app stores them:

| File | Columns | Content |
|---|---|---|
| ECG (`ecg.csv`, or the single file of a strip) | `timestamp_ns,microvolts` | the strap's ECG, nominally 130 Hz, in whole microvolts as the strap sends them |
| `rr.csv` | `timestamp_ns,rr_ms,heart_rate_bpm,sensor_contact` | the strap's own beat intervals (Bluetooth heart-rate service, 1/1024 s, rounded by the app to whole ms), its heart rate and its contact flag |
| `acc.csv` | `timestamp_ns,x_mg,y_mg,z_mg` | the strap's accelerometer, 25 Hz, in mg |

`timestamp_ns` is the strap's own clock in nanoseconds. The strap's clock was
never set, so it counts from 1 January 2019 00:00 (the H10's default) from the
moment the strap woke up: the values carry no calendar date or time of day.
The digits in the file names are the local time of day at which the recording
started (for example `h10_2142` = 21:42).

## Recordings

| Path | Kind | Streams | Length | Used for |
|---|---|---|---|---|
| `h10_0027_88s.csv`, `h10_0034_20s.csv`, `h10_0035_1s.csv`, `h10_0039_53s.csv`, `h10_0044_28s.csv`, `h10_rest_20s_a.csv`, `h10_rest_20s_b.csv`, `h10_rest_7s.csv` | rest strips (October 2026) | ECG | 88, 20, 0.6, 53, 28, 21, 20 and 7 s | test recordings of the analysis code |
| `h10_1812_rowing_20s.csv` | 20 s of a rowing session | ECG | 20 s | test recording of the analysis code (exercise) |
| `h10_0031_morning_check_185s/` | morning check | ECG, RR | 183 s | strap timing check (Table 1, `data/figures/strap-timing.csv`), contact flag (M5), test recording |
| `h10_0128_rest_156s/`, `h10_1134_rest_167s/`, `h10_2142_rest_138s/`, `h10_2201_rest_163s/` | rest | ECG, RR | 155, 167, 138, 163 s | strap timing check, contact flag, test recordings |
| `h10_1752_cycling_303s/`, `h10_1758_cycling_301s/` | free recording while cycling (about 130 bpm) | ECG, RR | 303, 296 s | strap timing check, contact flag, test recordings |
| `paced_breathing_r1/` | paced breathing, 26 October 2026 (see its `README.md`) | ECG, RR, accelerometer | 720 s | paced-breathing figure (Supplementary Fig. S1), strap timing check, breathing limits (M8) |
| `paced_shallow_2026-11-20/` | slow and shallow paced breathing, 20 November 2026 (below) | ECG, RR, accelerometer | 970 s | paced-breathing figure (Supplementary Fig. S1) |
| `h10_1952_threshold_test_1057s/` | threshold test (exercise ramp), 28 October 2026, 19:52 (below) | ECG, RR, accelerometer | 17 min 37 s (ECG 1,053 s) | the one exercise ramp on which the breathing half of the threshold was tried (M9) |

`paced_shallow_2026-11-20/`: 120-s stages from the recording's start
(±1 s): free breathing; seated, shallow breathing at 6, 8, 10 and 12 breaths
per minute; seated, normal depth at 5; lying, shallow at 6, then shallow at
10, each paced by a metronome. Windows that lie fully inside a stage take the
metronome rate as the true rate.

`h10_1952_threshold_test_1057s/`: an exercise ramp recorded as the app's
threshold test. The strap's heart rate stays near 110 to 125 bpm for the first
five minutes, rises to about 185 bpm (peak 191) by the fifteenth minute and
falls again in the last three. The app's stage marks (the moments the test's
stages began and the test was stopped) are not part of these files.

## Licence

CC BY 4.0 (`LICENSE-DATA` at the repository's root), copyright Aneesh
Prasobhan and LOGIXMOTION. Research use; nothing here is a medical
measurement of anyone's health.
