"""Controls and counts for the threshold result (Table 5, Discussion, Table 7).

Uses the reader's independent re-implementation of M3 to M9
(dfa_threshold.py beside this script, see README.md), which reproduces every published
ACTES window and estimate of the server to 1e-10, on the public ACTES data
(PhysioNet actes-cycloergometer-exercise 1.0.0) with the benchmark's input
rules (rows without an RR value dropped, beat times from the time column, no
settling). Prints:

  1. the agreement statistics with confidence intervals (from
     data/figures/actes-agreement.csv);
  2. the effort windows left out of the alpha1 sequence, per scored subject,
     and why (irregular, fewer than 100 intervals, more than 5 % non-normal);
  3. the detrending control: smoothness priors (lambda = 500) applied to the
     beat-indexed corrected series (the pipeline), to the corrected series
     resampled at 4 Hz with the trend read back at the beat times, or not at all.

    python3 scripts/figures/threshold_controls.py [actes directory]
"""
import collections
import csv
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import dfa_threshold as D  # noqa: E402

DATA = os.path.join(HERE, "..", "..", "data", "figures")
ACTES = os.path.expanduser(sys.argv[1] if len(sys.argv) > 1 else "~/.cache/physionet/actes-cycloergometer-exercise")

subjects = {int(r["subject"]): r for r in csv.DictReader(open(os.path.join(DATA, "actes-subjects.csv")))}
rows = collections.defaultdict(list)
for r in csv.DictReader(open(os.path.join(ACTES, "test_measure.csv"))):
    rr = float(r["RR"]) if r["RR"] not in ("", "NA") else math.nan
    rows[int(r["ID"])].append((float(r["time"]), rr))


def beat_times_ms(s):
    a = np.array(rows[s])
    keep = ~np.isnan(a[:, 1])
    return (a[keep, 0] - a[0, 0]) * 1000.0


def t_quantile_975(df):
    # two-sided 95 % Student t quantile; table for the small df used here
    table = {13: 2.160, 14: 2.145}
    return table[df]


# ---------------------------------------------------------------- 1. agreement
agree = list(csv.DictReader(open(os.path.join(DATA, "actes-agreement.csv"))))
lab = np.array([float(r["lab_hr_bpm"]) for r in agree])
ours = np.array([float(r["ours_hr_bpm"]) for r in agree])
d = ours - lab
n = len(d)
t = t_quantile_975(n - 1)
r = np.corrcoef(ours, lab)[0, 1]
z = math.atanh(r)
se = 1 / math.sqrt(n - 3)
print("1. ACTES agreement, %d ramps with an estimate" % n)
print("   laboratory HR at VT1: mean %.1f SD %.1f range %.1f to %.1f" % (lab.mean(), lab.std(ddof=1), lab.min(), lab.max()))
print("   estimate:             mean %.1f SD %.1f range %.1f to %.1f" % (ours.mean(), ours.std(ddof=1), ours.min(), ours.max()))
print("   difference:           mean %+.1f SD %.1f, 95%% CI of the mean %+.1f to %+.1f, range %+.1f to %+.1f" % (
    d.mean(), d.std(ddof=1), d.mean() - t * d.std(ddof=1) / math.sqrt(n), d.mean() + t * d.std(ddof=1) / math.sqrt(n),
    d.min(), d.max()))
print("   r = %.2f (95%% CI %.2f to %.2f, Fisher z)" % (r, math.tanh(z - 1.96 * se), math.tanh(z + 1.96 * se)))
bias_removed = ours - d.mean()
print("   RMS error after removing the mean bias %.1f bpm; RMS error of the group mean (lab SD, n denominator) %.1f bpm" % (
    math.sqrt(np.mean((bias_removed - lab) ** 2)), math.sqrt(np.mean((lab - lab.mean()) ** 2))))
print("   within 10 bpm: %d of %d" % (int(np.sum(np.abs(d) <= 10)), n))

# ---------------------------------------------------------------- 2. windows left out
print("\n2. Effort windows (120 s every 30 s, ending by the effort end) left out of the alpha1 sequence")
total = left = 0
reasons_all = collections.Counter()
for s in sorted(subjects):
    if subjects[s]["scored"] != "true":
        continue
    eff = float(subjects[s]["effort_end_s"]) * 1000.0
    res = D.analyse_ramp(beat_times_ms(s), effort_end_ms=eff, settling_ms=0.0, t0_ms=0.0)
    eff_w = [w for w in res["windows"] if w["end_ms"] <= eff]
    out = [w for w in eff_w if not w["valid"]]
    reasons = collections.Counter()
    for w in out:
        if w["irregular"]:
            reasons["irregular"] += 1
        elif w["n"] < 100:
            reasons["<100 intervals"] += 1
        else:
            reasons[">5 % non-normal"] += 1
    reasons_all.update(reasons)
    total += len(eff_w)
    left += len(out)
    est = res["estimate"]
    print("   subject %2d: %2d of %2d left out %s; estimate %s" % (
        s, len(out), len(eff_w), dict(reasons), "%.1f" % est["hr_alpha"] if est else "none (%s)" % res["reason"]))
print("   all scored subjects: %d of %d effort windows left out (%.1f %%): %s" % (left, total, 100.0 * left / total, dict(reasons_all)))


# ---------------------------------------------------------------- 3. detrending control
def analyse(beats, eff, mode):
    """dfa_threshold.analyse_ramp with the detrending exchanged (settling 0, as the benchmark)."""
    cor = D.correct(beats)
    z = cor["iv_val"]
    if mode == "beat":
        zd = D.smoothness_priors(z)
    elif mode == "4hz":
        ends = cor["iv_end"]
        grid = np.arange(ends[0], ends[-1] + 1e-9, 250.0)
        resampled = np.interp(grid, ends, z)
        trend = resampled - D.smoothness_priors(resampled)
        zd = z - np.interp(ends, grid, trend)
    else:
        zd = z
    out = []
    for s0 in D.analysis_windows(beats[0], beats[-1]):
        e = s0 + D.WIN_MS
        inw = (cor["iv_end"] >= s0) & (cor["iv_end"] < e)
        acc = inw & cor["iv_accepted"]
        bt = (cor["beats_t"] >= s0) & (cor["beats_t"] < e)
        nonnormal = np.mean(cor["beats_label"][bt] != "N") if bt.any() else 1.0
        c = D.cosen(z[acc] / 1000.0) if z[acc].sum() >= 60_000 else None
        irregular = c is not None and c > D.COSEN_LIMIT
        N = int(inw.sum())
        out.append(dict(start_ms=s0, end_ms=e, n=N, hr=60_000.0 * N / z[inw].sum() if N else np.nan,
                        alpha1=D.dfa_alpha1(zd[inw]) if N >= 16 else np.nan,
                        valid=(not irregular) and N >= 100 and nonnormal <= 0.05))
    est, _ = D.threshold_from_windows(out, eff)
    return est


print("\n3. Detrending control (smoothness priors, lambda = 500), 30-s grid, scored subjects")
for mode, label in (("beat", "beat-indexed series (the pipeline)"), ("4hz", "4 Hz resampled series, trend read at the beats"),
                    ("none", "no detrending")):
    pairs = []
    for s in sorted(subjects):
        if subjects[s]["scored"] != "true":
            continue
        eff = float(subjects[s]["effort_end_s"]) * 1000.0
        est = analyse(beat_times_ms(s), eff, mode)
        if est is not None:
            pairs.append((est["hr_alpha"], float(subjects[s]["lab_hr_bpm"])))
    p = np.array(pairs)
    dd = p[:, 0] - p[:, 1]
    print("   %-48s estimates %2d, error %+.1f SD %.1f, within 10 bpm %d, r %.2f" % (
        label, len(dd), dd.mean(), dd.std(ddof=1), int(np.sum(np.abs(dd) <= 10)), np.corrcoef(p[:, 0], p[:, 1])[0, 1]))
