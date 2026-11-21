#!/usr/bin/env python3
"""Threshold figure data from data/figures/actes-*.csv (written by
scripts/figures/actes/main.go).

Re-implements the DFA alpha1 threshold rule exactly as the paper states it
(Methods M9, Eq. hrvt) on the alpha1 windows of every subject and checks that
it reproduces the server's own estimate; then writes the drop windows of one
example subject and the per-subject agreement table the figure plots, and
prints the summary statistics quoted in the paper. Standard library only.
"""
import csv
import math
import pathlib
import statistics
import sys

DATA = pathlib.Path(__file__).resolve().parent.parent.parent / "data" / "figures"
WINDOW_S = 120.0
EXAMPLE_SUBJECT = "13"


def drop_windows(windows):
    """Methods M9: crossing held three windows, drop from the last window at
    alpha1 >= 1.0 before it to the first window <= 0.5 (or the lowest)."""
    crossing = None
    for i in range(1, len(windows) - 2):
        if windows[i - 1]["alpha1"] >= 0.75 and all(w["alpha1"] < 0.75 for w in windows[i:i + 3]):
            crossing = i
            break
    if crossing is None:
        return None
    starts = [i for i in range(crossing) if windows[i]["alpha1"] >= 1.0]
    if not starts:
        return None
    end = crossing
    for i in range(crossing, len(windows)):
        if windows[i]["alpha1"] <= 0.5:
            end = i
            break
        if windows[i]["alpha1"] < windows[end]["alpha1"]:
            end = i
    drop = windows[starts[-1]:end + 1]
    return drop if len(drop) >= 3 else None


def regression(drop):
    hr = [w["hr"] for w in drop]
    a1 = [w["alpha1"] for w in drop]
    mh, ma = statistics.fmean(hr), statistics.fmean(a1)
    slope = sum((h - mh) * (a - ma) for h, a in zip(hr, a1)) / sum((h - mh) ** 2 for h in hr)
    if not slope < 0:
        return None
    return mh + (0.75 - ma) / slope, slope, ma - slope * mh


def main() -> int:
    subjects = list(csv.DictReader(open(DATA / "actes-subjects.csv")))
    windows = {}
    for row in csv.DictReader(open(DATA / "actes-alpha1-windows.csv")):
        windows.setdefault(row["subject"], []).append(
            {"start": float(row["window_start_s"]), "alpha1": float(row["alpha1"]), "hr": float(row["heart_rate_bpm"])})
    rows, errors = [], []
    for s in subjects:
        effort = [w for w in windows.get(s["subject"], []) if w["start"] + WINDOW_S <= float(s["effort_end_s"]) + 1e-9]
        drop = drop_windows(effort)
        ours_paper = regression(drop)[0] if drop and regression(drop) else None
        ours_server = float(s["ours_hr_bpm"]) if s["ours_hr_bpm"] else None
        if (ours_paper is None) != (ours_server is None) or (
                ours_paper is not None and abs(ours_paper - ours_server) > 1e-6):
            print(f"MISMATCH subject {s['subject']}: paper rule {ours_paper}, server {ours_server}", file=sys.stderr)
            return 1
        if s["scored"] == "true" and ours_server is not None:
            lab = float(s["lab_hr_bpm"])
            rows.append((s["subject"], lab, ours_server))
            errors.append(ours_server - lab)
    with open(DATA / "actes-agreement.csv", "w") as out:
        out.write("subject,lab_hr_bpm,ours_hr_bpm,mean_bpm,difference_bpm\n")
        for subject, lab, ours in rows:
            out.write(f"{subject},{lab:.2f},{ours:.2f},{(lab + ours) / 2:.2f},{ours - lab:.2f}\n")
    example = [w for w in windows[EXAMPLE_SUBJECT]
               if w["start"] + WINDOW_S <= float(next(s for s in subjects if s["subject"] == EXAMPLE_SUBJECT)["effort_end_s"]) + 1e-9]
    drop = drop_windows(example)
    estimate, slope, intercept = regression(drop)
    drop_starts = {w["start"] for w in drop}
    with open(DATA / "actes-example.csv", "w") as out:
        out.write("window_start_s,heart_rate_bpm,alpha1,in_drop\n")
        for w in example:
            out.write(f"{w['start']:.1f},{w['hr']:.2f},{w['alpha1']:.4f},{int(w['start'] in drop_starts)}\n")
    with open(DATA / "actes-example-fit.csv", "w") as out:
        out.write("quantity,value\n")
        out.write(f"slope,{slope:.6f}\nintercept,{intercept:.6f}\nestimate_bpm,{estimate:.3f}\n")
        out.write(f"lab_bpm,{float(next(s for s in subjects if s['subject'] == EXAMPLE_SUBJECT)['lab_hr_bpm']):.3f}\n")
        out.write(f"hr_from,{min(w['hr'] for w in drop):.3f}\nhr_to,{max(w['hr'] for w in drop):.3f}\n")
    mean, sd = statistics.fmean(errors), statistics.stdev(errors)
    labs, ours = [r[1] for r in rows], [r[2] for r in rows]
    ml, mo = statistics.fmean(labs), statistics.fmean(ours)
    r = sum((a - ml) * (b - mo) for a, b in zip(labs, ours)) / math.sqrt(
        sum((a - ml) ** 2 for a in labs) * sum((b - mo) ** 2 for b in ours))
    print(f"scored {sum(s['scored'] == 'true' for s in subjects)}, estimates {len(errors)}")
    print(f"error {mean:+.1f} +/- {sd:.1f} bpm, limits {mean - 1.96 * sd:+.1f} to {mean + 1.96 * sd:+.1f}")
    print(f"MAE {statistics.fmean(abs(e) for e in errors):.4f}, within 10 bpm {100 * sum(abs(e) <= 10 for e in errors) / len(errors):.0f} %, r = {r:.2f}")
    print(f"all above lab: {all(e > 0 for e in errors)}; example subject {EXAMPLE_SUBJECT}: estimate {estimate:.1f}, drop {len(drop)} windows")
    return 0


if __name__ == "__main__":
    sys.exit(main())
