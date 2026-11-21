"""DFA alpha1 and the DFA-alpha1 half of the threshold estimate, from the paper alone.

Sections followed: M1 (settling), M3 (beat labels and correction), M5 (analysis windows,
COSEn irregularity), M6 (smoothness priors), M7 (DFA alpha1 and window validity),
M9 (crossing, drop, regression, Eq. 16). Every choice the paper left open is tagged G-xx
and listed in GUESSES.txt.

Times are in milliseconds, intervals in milliseconds.
"""
import numpy as np

SETTLING_MS = 6000.0          # M1, threshold test (G-T1: same as rest)
RUN_SPLIT_MS = 2500.0         # M3
ALPHA, C1, C2 = 5.2, 0.13, 0.17
WIN_MS, STEP_MS = 120_000.0, 30_000.0
COSEN_R, COSEN_LIMIT = 0.030, -1.03
LAMBDA = 500.0


# ======================================================================= M7: DFA alpha1
def dfa_alpha1(x, scales=range(4, 17)):
    """Eq. 14. x: the window's N intervals (any unit)."""
    x = np.asarray(x, dtype=float)
    Y = np.cumsum(x - x.mean())                      # profile Y(k), k = 1..N   (G-D1)
    lnF, lnn = [], []
    for n in scales:
        Nb = len(Y) // n
        if Nb < 1:
            continue
        seg = Y[: Nb * n].reshape(Nb, n)             # boxes from the start, remainder dropped
        t = np.arange(n) - (n - 1) / 2               # local line vs. beat index   (G-D2)
        segc = seg - seg.mean(axis=1, keepdims=True)
        slope = segc @ t / (t @ t)
        resid = segc - np.outer(slope, t)
        F = np.sqrt((resid ** 2).sum() / (Nb * n))
        lnF.append(np.log(F))
        lnn.append(np.log(n))
    lnF, lnn = np.array(lnF), np.array(lnn)
    return np.polyfit(lnn, lnF, 1)[0]


# ======================================================================= M6: smoothness priors
def smoothness_priors(z, lam=LAMBDA):
    """Eq. 13: z - (I + lam^2 D2'D2)^-1 z, solved by a banded (pentadiagonal) Cholesky."""
    z = np.asarray(z, dtype=float)
    N = len(z)
    if N < 3:
        return z - z.mean()
    l2 = lam * lam
    # diagonals of D2'D2 (symmetric pentadiagonal)
    d0 = np.full(N, 6.0); d0[[0, -1]] = 1.0; d0[[1, -2]] = 5.0
    d1 = np.full(N - 1, -4.0); d1[[0, -1]] = -2.0
    d2 = np.ones(N - 2)
    if N == 3:
        d0 = np.array([1.0, 4.0, 1.0]); d1 = np.array([-2.0, -2.0])
    A0, A1, A2 = 1 + l2 * d0, l2 * d1, l2 * d2
    # LDL' for a pentadiagonal SPD matrix
    D = np.zeros(N); L1 = np.zeros(N - 1); L2 = np.zeros(N - 2)
    for i in range(N):
        s = A0[i]
        if i >= 1:
            s -= L1[i - 1] ** 2 * D[i - 1]
        if i >= 2:
            s -= L2[i - 2] ** 2 * D[i - 2]
        D[i] = s
        if i + 1 < N:
            v = A1[i]
            if i >= 1:
                v -= L2[i - 1] * L1[i - 1] * D[i - 1]
            L1[i] = v / D[i]
        if i + 2 < N:
            L2[i] = A2[i] / D[i]
    y = np.zeros(N)
    for i in range(N):
        s = z[i]
        if i >= 1:
            s -= L1[i - 1] * y[i - 1]
        if i >= 2:
            s -= L2[i - 2] * y[i - 2]
        y[i] = s
    y /= D
    trend = np.zeros(N)
    for i in range(N - 1, -1, -1):
        s = y[i]
        if i + 1 < N:
            s -= L1[i] * trend[i + 1]
        if i + 2 < N:
            s -= L2[i] * trend[i + 2]
        trend[i] = s
    return z - trend


# ======================================================================= M3: beat correction
def _qd(v):
    q1, q3 = np.percentile(v, [25, 75])              # linear interpolation (numpy default)
    return (q3 - q1) / 2


def _centered(arr, j, half):
    return arr[max(0, j - half): j + half + 1]


def classify_run(t):
    """Lipponen-Tarvainen labels for one run of N >= 4 beat times (ms), as written in M3.
    Returns (labels, RR, med11). labels[k] in {'N','ectopic','missed','extra','longshort'}."""
    t = np.asarray(t, dtype=float)
    N = len(t)
    RR = np.empty(N); RR[1:] = np.diff(t); RR[0] = RR[1:].mean()
    dRR = np.empty(N); dRR[1:] = np.diff(RR); dRR[0] = dRR[1:].mean()        # G-C1
    med = np.array([np.median(_centered(RR, j, 5)) for j in range(N)])
    mRR = RR - med
    mRR = np.where(mRR < 0, 2 * mRR, mRR)
    adRR, amRR = np.abs(dRR), np.abs(mRR)
    Th1 = np.array([max(10.0, ALPHA * _qd(_centered(adRR, j, 45))) for j in range(N)])
    Th2 = np.array([max(10.0, ALPHA * _qd(_centered(amRR, j, 45))) for j in range(N)])  # G-C2
    ds, ms = dRR / Th1, mRR / Th2

    def r(i):                                        # reflection at the run ends (G-C3)
        if i < 0:
            return -i
        if i > N - 1:
            return 2 * (N - 1) - i
        return i

    def S12(j):
        if ds[j] > 0:
            return max(ds[r(j - 1)], ds[r(j + 1)])
        if ds[j] < 0:
            return min(ds[r(j - 1)], ds[r(j + 1)])
        return 0.0

    def S22(j):
        if ds[j] >= 0:
            return min(ds[r(j + 1)], ds[r(j + 2)])
        return max(ds[r(j + 1)], ds[r(j + 2)])

    labels = ["N"] * N
    j = 1
    while j <= N - 3:
        if abs(ds[j]) > 1 and j >= 2 and (
            (ds[j] > 1 and S12(j) < -C1 * ds[j] - C2) or (ds[j] < -1 and S12(j) > -C1 * ds[j] + C2)
        ):
            labels[j - 1] = "ectopic"
            j += 2
            continue
        if abs(ds[j]) <= 1 and abs(ms[j]) <= 3:
            j += 1
            continue
        ks = [j]
        if j + 2 <= N - 1 and abs(ds[j + 1]) < abs(ds[j + 2]):
            ks.append(j + 1)
        nxt = j + 1                                  # G-C4: advance by one after examination
        for k in ks:
            long_ = ds[k] > 1 and S22(k) < -1
            short = ds[k] < -1 and S22(k) > 1
            if not long_ and not short and abs(ms[k]) <= 3:
                continue
            if short and k + 1 < N and abs(RR[k] + RR[k + 1] - med[k]) < Th2[k]:
                labels[k] = "extra"; nxt = k + 2; break
            if long_ and abs(RR[k] / 2 - med[k]) < Th2[k]:
                labels[k] = "missed"; nxt = k + 2; break
            labels[k] = "longshort"
        j = nxt
    for k in (N - 2, N - 1):                         # last two beats: |mRRs| > 3 alone (G-C5)
        if k >= 1 and labels[k] == "N" and abs(ms[k]) > 3:
            labels[k] = "longshort"
    return labels, RR, med


def correct(beat_ms):
    """M3 runs, labels and corrected series. Returns beats_t, beats_label ('artefact' for the
    first beat of every run after the first) and the corrected interval series iv_end, iv_val,
    iv_accepted (normal-to-normal)."""
    t = np.asarray(beat_ms, dtype=float)
    # runs: split where an interval exceeds 2500 ms (RR files have no gaps)
    cut = np.where(np.diff(t) > RUN_SPLIT_MS)[0] + 1
    runs = np.split(np.arange(len(t)), cut)
    beats_label = np.array(["N"] * len(t), dtype=object)
    iv_end, iv_val, iv_acc = [], [], []
    for r_i, idx in enumerate(runs):
        if r_i > 0:
            beats_label[idx[0]] = "artefact"
        tr = t[idx]
        if len(tr) < 4:                              # G-C6: too short to classify
            for k in idx[1:]:
                beats_label[k] = "artefact"
            continue
        labels, RR, med = classify_run(tr)
        if r_i > 0:
            labels[0] = "artefact"
        beats_label[idx] = labels
        # build intervals k=1..N-1 (interval k ends at beat k)
        ends, vals, repl, acc = [], [], [], []
        k = 1
        N = len(tr)
        lab = list(beats_label[idx])
        while k < N:
            if k + 1 < N and lab[k] == "extra":
                # remove beat k: intervals k and k+1 merge
                ends.append(tr[k + 1]); vals.append(tr[k + 1] - tr[k - 1]); repl.append(False)
                acc.append(lab[k - 1] == "N" and lab[k + 1] == "N")
                k += 2
                continue
            if lab[k] == "missed":
                mid = (tr[k - 1] + tr[k]) / 2
                half = (tr[k] - tr[k - 1]) / 2
                ends += [mid, tr[k]]; vals += [half, half]; repl += [False, False]; acc += [False, False]
                k += 1
                continue
            ends.append(tr[k]); vals.append(tr[k] - tr[k - 1])
            rp = lab[k] == "longshort" or lab[k] == "ectopic" or lab[k - 1] == "ectopic"
            repl.append(rp)
            acc.append(lab[k - 1] == "N" and lab[k] == "N")
            k += 1
        vals = np.array(vals, dtype=float); repl = np.array(repl, dtype=bool)
        good = np.where(~repl)[0]
        if len(good) and repl.any():
            bad = np.where(repl)[0]
            vals[bad] = np.interp(bad, good, vals[good])   # holds the end values = copy (G-C7)
        iv_end += ends; iv_val += list(vals); iv_acc += acc
    return dict(beats_t=t, beats_label=beats_label,
                iv_end=np.array(iv_end), iv_val=np.array(iv_val), iv_accepted=np.array(iv_acc, dtype=bool))


# ======================================================================= M5: windows, COSEn
def cosen(x_s):
    """Eq. 12, x in seconds, m = 1, r = 0.030 s. Returns None when undefined."""
    x = np.asarray(x_s, dtype=float)
    n = len(x)
    if n < 3:
        return None
    a = x[: n - 1]
    close = np.abs(a[:, None] - a[None, :]) <= COSEN_R
    nxt = np.abs(x[1:, None] - x[None, 1:]) <= COSEN_R
    iu = np.triu_indices(n - 1, 1)
    B = close[iu].sum()
    A = (close & nxt)[iu].sum()
    if A == 0:
        return None
    return -np.log(A / B) + np.log(2 * COSEN_R) - np.log(x.mean())


def analysis_windows(first_beat_ms, last_beat_ms):
    starts = []
    s = first_beat_ms
    while s + WIN_MS <= last_beat_ms:                # "as long as they end before the last beat" (G-W1)
        starts.append(s)
        s += STEP_MS
    return np.array(starts)


# ======================================================================= M7 + M9 driver
def analyse_ramp(beat_ms, effort_end_ms=None, detrend=True, settling_ms=SETTLING_MS, t0_ms=0.0):
    """Beat times (ms, recording clock starting at t0_ms) -> per-window table and threshold.

    Returns dict(windows=[...], estimate=dict or None, reason=str)."""
    t = np.asarray(beat_ms, dtype=float)
    t = t[t >= t0_ms + settling_ms]                  # M1 settling (G-T1)
    cor = correct(t)
    z = cor["iv_val"]
    zd = smoothness_priors(z) if detrend else z      # whole corrected series (M6)
    starts = analysis_windows(t[0], t[-1])
    rows = []
    for s in starts:
        e = s + WIN_MS
        inw = (cor["iv_end"] >= s) & (cor["iv_end"] < e)   # interval belongs where it ends (G-W2)
        acc = inw & cor["iv_accepted"]
        bt = (cor["beats_t"] >= s) & (cor["beats_t"] < e)
        nonnormal = np.mean(cor["beats_label"][bt] != "N") if bt.any() else 1.0
        acc_sum = z[acc].sum()
        c = cosen(z[acc] / 1000.0) if acc_sum >= 60_000 else None
        irregular = c is not None and c > COSEN_LIMIT
        N = int(inw.sum())
        hr = 60_000.0 * N / z[inw].sum() if N else np.nan
        valid = (not irregular) and N >= 100 and nonnormal <= 0.05
        a1 = dfa_alpha1(zd[inw]) if N >= 16 else np.nan
        rows.append(dict(start_ms=s, end_ms=e, n=N, hr=hr, alpha1=a1, nonnormal=nonnormal,
                         cosen=c, irregular=irregular, valid=valid))
    est, reason = threshold_from_windows(rows, effort_end_ms)
    return dict(windows=rows, estimate=est, reason=reason, correction=cor)


def threshold_from_windows(rows, effort_end_ms=None):
    """M9, DFA alpha1 half only."""
    use = [r for r in rows if r["valid"] and (effort_end_ms is None or r["end_ms"] <= effort_end_ms)]
    if len(use) < 8:
        return None, "fewer than 8 valid windows"
    hrs = np.array([r["hr"] for r in use])
    if hrs.max() - hrs.min() < 40:
        return None, "heart-rate span below 40 bpm"
    a = np.array([r["alpha1"] for r in use])
    cross = None
    for i in range(1, len(a) - 2):                   # needs windows i, i+1, i+2 to exist (G-T2)
        if a[i - 1] >= 0.75 and a[i] < 0.75 and a[i + 1] < 0.75 and a[i + 2] < 0.75:
            cross = i
            break
    if cross is None:
        return None, "no sustained crossing of 0.75"
    before = [k for k in range(cross) if a[k] >= 1.0]
    if before:
        lo = before[-1]
    else:                                            # G-T3: no window >= 1.0 before the crossing
        lo = int(np.argmax(a[:cross]))
    after = [k for k in range(cross, len(a)) if a[k] <= 0.5]
    hi = after[0] if after else cross + int(np.argmin(a[cross:]))   # G-T4: lowest from the crossing on
    idx = np.arange(lo, hi + 1)                      # every valid window in between (G-T5)
    if len(idx) < 3:
        return None, "fewer than 3 drop windows"
    beta, icpt = np.polyfit(hrs[idx], a[idx], 1)
    if beta >= 0:
        return None, "non-negative slope"
    hr_alpha = hrs[idx].mean() + (0.75 - a[idx].mean()) / beta
    return dict(hr_alpha=hr_alpha, slope=beta, drop_first=int(lo), drop_last=int(hi), crossing=int(cross),
                drop_start_ms=use[lo]["start_ms"], drop_end_ms=use[hi]["start_ms"]), "ok"
