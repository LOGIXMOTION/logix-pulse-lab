#!/usr/bin/env python3
"""Data of the strap-filter figure (needs numpy).

1. Frequency responses at 130 Hz: the first-order high-pass at the corner the
   manufacturer states (0.7 Hz) and at the measured 0.98 Hz (bilinear,
   prewarped, Methods Eq. pole), and the cascade of the 0.98 Hz high-pass with
   the restoration filter (Eq. restore), which must equal a first-order
   high-pass at 0.05 Hz.
2. The bench loop of LUDB record 5, lead II, played into one H10 pod
   (data/bench/h10_bench_ludb5_ii: original.csv is
   the played signal, pod.csv the pod's recording): median beats of the
   played signal, the pod's recording and the pod's recording restored by
   Eq. restore, written as a table.

    python3 scripts/figures/strap.py
"""
import math
import pathlib

import numpy as np

HERE = pathlib.Path(__file__).resolve().parent
REPO = HERE.parent.parent
FIXTURE = REPO / "data" / "bench" / "h10_bench_ludb5_ii"
DATA = REPO / "data" / "figures"
FS = 130.0
RECORDER_HZ = 0.98
RESTORED_HZ = 0.05
START_SECONDS = 5


def pole(corner_hz: float) -> float:
    prewarped = math.tan(math.pi * corner_hz / FS)
    return (1 - prewarped) / (1 + prewarped)


def high_pass_response(corner_hz: float, z: np.ndarray) -> np.ndarray:
    p = pole(corner_hz)
    return (1 + p) / 2 * (1 - 1 / z) / (1 - p / z)


def restoration_response(z: np.ndarray) -> np.ndarray:
    beta, c = pole(RECORDER_HZ), pole(RESTORED_HZ)
    return (1 + c) / (1 + beta) * (1 - beta / z) / (1 - c / z)


def restore(x: np.ndarray) -> np.ndarray:
    beta, c = pole(RECORDER_HZ), pole(RESTORED_HZ)
    gain = (1 + c) / (1 + beta)
    previous_input = x[: int(START_SECONDS * FS)].mean()
    previous_output = gain * (1 - beta) / (1 - c) * previous_input
    y = np.empty_like(x)
    for n, value in enumerate(x):
        y[n] = c * previous_output + gain * (value - beta * previous_input)
        previous_input, previous_output = value, y[n]
    return y


def responses() -> None:
    frequencies = np.logspace(math.log10(0.01), math.log10(20), 160)
    z = np.exp(2j * np.pi * frequencies / FS)
    h070 = high_pass_response(0.70, z)
    h098 = high_pass_response(RECORDER_HZ, z)
    cascade = h098 * restoration_response(z)
    target = high_pass_response(RESTORED_HZ, z)
    assert np.max(np.abs(cascade - target)) < 1e-9, "restoration does not yield the 0.05 Hz high-pass"
    with open(DATA / "strap-response.csv", "w") as out:
        out.write("f_hz,gain070_db,phase070_deg,gain098_db,phase098_deg,gain_restored_db,phase_restored_deg\n")
        for f, a, b, c in zip(frequencies, h070, h098, cascade):
            out.write(f"{f:.5f},{20 * math.log10(abs(a)):.4f},{math.degrees(np.angle(a)):.3f},"
                      f"{20 * math.log10(abs(b)):.4f},{math.degrees(np.angle(b)):.3f},"
                      f"{20 * math.log10(abs(c)):.4f},{math.degrees(np.angle(c)):.3f}\n")


def local_maxima(x: np.ndarray, floor: float) -> np.ndarray:
    inner = (x[1:-1] > x[:-2]) & (x[1:-1] >= x[2:]) & (x[1:-1] > floor)
    return np.where(inner)[0] + 1


def beats() -> None:
    played = np.loadtxt(FIXTURE / "original.csv", delimiter=",", skiprows=1)[:, 1]
    pod = np.loadtxt(FIXTURE / "pod.csv", delimiter=",", skiprows=1)[:, 1]
    restored = restore(pod)
    # The pod recorded the loop inverted and earlier than the played file's
    # stamps; find the sign and lag of the largest correlation.
    def correlation(lag: int) -> float:
        a = played[max(0, -lag):len(played) - max(0, lag)]
        b = pod[max(0, lag):len(pod) - max(0, -lag)]
        return float(np.corrcoef(a, b)[0, 1])
    lag = max(range(-40, 41), key=lambda candidate: abs(correlation(candidate)))
    sign = -1.0 if correlation(lag) < 0 else 1.0
    before, after = int(0.35 * FS), int(0.75 * FS)
    peaks = [p for p in local_maxima(played, 0.6 * played.max())
             if p - before >= 0 and p + after + abs(lag) < len(played) and p + lag - before >= 0]
    def median_beat(signal: np.ndarray, shift: int, factor: float) -> np.ndarray:
        stack = np.array([factor * signal[p + shift - before:p + shift + after + 1] for p in peaks])
        beat = np.median(stack, axis=0)
        iso = slice(before - int(0.10 * FS), before - int(0.06 * FS))
        return beat - beat[iso].mean()
    played_beat = median_beat(played, 0, 1.0)
    pod_beat = median_beat(pod, lag, sign)
    restored_beat = median_beat(restored, lag, sign)
    # Shown as recorded (no gain applied): the analysis never undoes the
    # strap's gain either. The ratios are printed for the caption.
    qrs = slice(before - int(0.06 * FS), before + int(0.06 * FS) + 1)
    ratio = float(np.dot(pod_beat[qrs], played_beat[qrs]) / np.dot(played_beat[qrs], played_beat[qrs]))
    with open(DATA / "strap-beat.csv", "w") as out:
        out.write("t_ms,played_uv,pod_uv,restored_uv\n")
        for i in range(len(played_beat)):
            t_ms = 1000 * (i - before) / FS
            out.write(f"{t_ms:.2f},{played_beat[i]:.2f},{pod_beat[i]:.2f},{restored_beat[i]:.2f}\n")
    print(f"beats {len(peaks)}, lag {lag} samples ({1000 * lag / FS:.0f} ms), sign {sign:+.0f}, "
          f"pod/played over the QRS (least squares, +-60 ms) {ratio:.3f}, R peak {pod_beat.max():.0f} of {played_beat.max():.0f} uV")


if __name__ == "__main__":
    DATA.mkdir(exist_ok=True)
    responses()
    beats()
