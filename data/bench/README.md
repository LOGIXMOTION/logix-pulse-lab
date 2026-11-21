# The bench recordings behind the strap-filter measurement (Methods M12, Supplementary Methods S5)

One Polar H10 pod (firmware 5.0.0), without skin or electrode gel, was driven
by the arbitrary waveform generator of a PicoScope 2205A oscilloscope
(8-bit buffer of 4096 samples, zero-order hold, calibrated in April 2021)
through a divider of 100 kΩ and 100 Ω (2 V at the generator = 2 mV at the pod).
The app recorded the pod; the oscilloscope recorded the generator's output
(channel A) and the voltage at the pod's input (channel B). Two series were
recorded on 18 November 2026: a hand-held one (wires held at the pod's snaps,
06:08 to 06:17 local time) and a repeat with the wires pinched under the snaps
(13:05 to 13:34). No person is recorded here.

## Files

| Path | What it is |
|---|---|
| `app/logix-pulse-2026-11-18-0607-{ecg,acc,rr}.csv` | the pod's recording of the hand-held series, as the app exported it (80,154 ECG samples) |
| `app/logix-pulse-2026-11-18-1302-{ecg,acc,rr}.csv` | the pod's recording of the repeat (251,777 ECG samples) |
| `runs/<start, UTC>-<signal>/meta.json` | one run of the generator: signal, role (`fit`, `validation`, `check`), period, buffer length, divider, the channel-B ratio of the safety check, the oscilloscope's identity and calibration date, the stages with their PC times, a note |
| `runs/…/codes.npy` | the generator's 8-bit buffer that was played (repeated for the whole run) |
| `runs/…/scope.npz` | per stage (`stage0`, `stage1`, … in the order of `stages` in `meta.json`: quiet, safety guard, a 10 Hz safety check, the signal (in a `check` run two 10 Hz sines), quiet): channel A and channel B in volts at 1 kHz, overflow flags, and the PC's times of sample blocks |
| `runs/…/strap_samples.npz` | the pod's samples of that run, cut from the app's recording (`microvolts`, the strap clock `device_ns`, the PC clock `wall_s` after aligning the safety check, and `recording`, the name of the app file they come from) |
| `h10_bench_ludb4_ii/`, `h10_bench_ludb5_ii/` | the LUDB loops of the repeat: `original.csv` the played signal on the pod's sample times, `pod.csv` the pod's samples of that run (the same values as in `app/logix-pulse-2026-11-18-1302-ecg.csv`) (`timestamp_ns,microvolts`); `scripts/figures/strap.py` reads `h10_bench_ludb5_ii` |

Signals (Supplementary Methods S5): `multisine-slow` (25 lines, 0.045 to 8 Hz,
2 mV peak to peak; also at 0.2 and 0.5 mV in the repeat), `multisine-fast`
(43 lines, 0.72 to 59.4 Hz), `square` (a 2 mV step every 22.4 s), and loops of
two LUDB lead-II recordings (`ecg-ludb5-ii`, `ecg-ludb4-ii`, 1 mV). Each
run's role (`fit`, `validation`, `check`) is in its `meta.json`; the paper
(M12, S5) says which runs entered which fit; the square wave and the LUDB
loops were held out. The `check` runs are set-up checks made before each
series; the app's two recordings started after them, so they have no
`strap_samples.npz`.

The strap's clock in `timestamp_ns` and `device_ns` was not set: it counts
from 1 January 2019 00:00, the H10's default, and carries no calendar date.
`wall_s` and the PC times in `meta.json` and `scope.npz` are the PC's clock
(Unix seconds, and seconds since the PC started).

## Third-party content

The LUDB loops are excerpts of the Lobachevsky University Electrocardiography
Database (LUDB, version 1.0.1, records 4 and 5, lead II), made available under
the ODC Attribution License 1.0: `h10_bench_ludb*/original.csv`, the
`codes.npy` of the `ecg-ludb*` runs and the wave positions in their
`meta.json` come from it, and the recordings of those runs record it. See
`DATA-SOURCES.md` for the licence and the citation it requires.

## Licence

CC BY 4.0 (`LICENSE-DATA`), copyright Aneesh Prasobhan and LOGIXMOTION,
except the LUDB content above, which stays under ODC-By 1.0.
