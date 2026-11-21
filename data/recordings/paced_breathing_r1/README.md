# Paced breathing R1 (ground truth for breathing rate)

One subject (the author), Polar H10 (dry electrodes on purpose), 2026-10-26 01:34:25 local,
719 s. Recorded with the app's free recording while
a paced-breathing guide program (the author's own; not public) paced the breathing with beeps and
a growing/shrinking circle. Files are the app's CSVs (`ecg.csv` 130 Hz µV,
`rr.csv` strap RR, `acc.csv` 25 Hz mg) with device-clock timestamps; stage
offsets are seconds from the first ECG sample (the guide started ≤ 1 s after
the recording).

| From (s) | To (s) | Stage | True rate (br/min) |
|---|---|---|---|
| 0 | 120 | seated, spontaneous | unknown (slow, irregular) |
| 120 | 240 | seated, paced | 6 |
| 240 | 360 | seated, paced | 10 |
| 360 | 480 | seated, paced | 15 |
| 480 | 600 | seated, paced | 20 |
| 600 | 720 | lying, paced; posture change in the first ~10 s; light breathing after ~40 s | 12 |

Use windows that lie fully inside a paced stage (skip the first 15 s of the
lying stage) as reference; windows straddling two stages have no single truth.

Offline check on this file: ECG-derived (R-amplitude + RR modulation, 2-min
windows) read 6.0 / 9.9–10.2 / 15.0–15.3 / 20.1 / 12.0 with peak quality
0.3–0.8; accelerometer tilt-PCA (gravity low-pass 0.04 Hz, 60-s windows) read
6.0 / 10.0 / 15.0 / 20.0 / 12.0 with quality 0.87–0.98 (0.70 in the window
holding the posture change).
