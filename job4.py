# Copyright 2026 Munim, Inc. Licensed under the Apache License, Version 2.0 (Apache-2.0).
"""Run stage 4 of the vol-of-vol term-structure study (PREREG4.md, exploratory) end to end. Stdlib only.

Same six Cboe histories and the same primary sample as stages 1-2 (A_daily: consecutive calendar days, all six indices),
with pairs ending no later than 2026-11-25, the last data day of the graded stage-1 run. Writes results4.json and
results4.md to --out-dir (derived statistics only, never Cboe's raw data).

    python job4.py --data-dir /data --out-dir /out
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import random
import sys
import time
from datetime import date, datetime, timezone

import job
import job2
import stage2 as s2
import stage4 as s4
import volvol as vv

# ---- fixed in PREREG4.md
SEED4 = 20261202
END = date(2026, 11, 25)
FAMILIES = ("power", "gamma", "exp2")
LABELS = (("plain", False), ("dow", True))


def measure(idx, ctx) -> dict:
    """Every stage-4 statistic for one set of pair indices (the full sample or one bootstrap draw)."""
    tenors = ctx["tenors"]
    out = {}
    for label, centred in LABELS:
        y = job2.log_scales(ctx["cols"], idx, ctx["weekday"] if centred else None)
        if y is None:
            continue
        for j, v in enumerate(s4.local_slopes(y, tenors)):
            out[f"{label}_slope_{tenors[j]:g}_{tenors[j + 1]:g}"] = v
        a = s4.chord_slope(y, tenors, 0, 3)
        b = s4.chord_slope(y, tenors, 3, 5)
        out[f"{label}_slope_1_93"], out[f"{label}_slope_93_365"] = a, b
        out[f"{label}_steepening"] = b - a
        H, lr = s2.long_end(y, tenors, ctx["power"], ctx["power_long"], ctx["long_idx"])
        out[f"{label}_power_long_H"], out[f"{label}_ln_R1"], out[f"{label}_ln_R9"] = H, lr[1.0], lr[9.0]
        key, _, sse = vv.fit_curves(y, ctx["power"])
        out[f"{label}_power_H"], out[f"{label}_power_sse"] = key, sse
        key, _, sse = vv.fit_curves(y, ctx["gamma"])
        out[f"{label}_gamma_H"], out[f"{label}_gamma_lam"], out[f"{label}_gamma_sse"] = key[0], key[1], sse
        for fam in FAMILIES:
            e1, _ = s2.holdout_error(y, ctx["keep1"], 0, ctx["families"][fam], ctx["subs1"][fam])
            out[f"{label}_err1_{fam}"] = e1
        out[f"{label}_abs_err1_gamma_minus_exp2"] = abs(out[f"{label}_err1_gamma"]) - abs(out[f"{label}_err1_exp2"])
        out[f"{label}_abs_err1_gamma_minus_power"] = abs(out[f"{label}_err1_gamma"]) - abs(out[f"{label}_err1_power"])
    return out


def predictions(point, boot) -> dict:
    """S1-S9 of PREREG4.md, on the weekday-centred ("dow") sample."""
    try:
        lam = point["dow_gamma_lam"]
        return {
            "S1_power_long_H_below_0": point["dow_power_long_H"] < 0,
            "S2_power_long_H_90pct_interval_below_0": boot["dow_power_long_H"]["p95"] < 0,
            "S3_gamma_fit_interior": (not s4.on_edge(point["dow_gamma_H"], s4.G_H_GRID))
            and (not s4.on_edge(lam, s4.G_LAM_GRID)),
            "S4_gamma_sse_below_half_power_sse": point["dow_gamma_sse"] < 0.5 * point["dow_power_sse"],
            "S5_gamma_H_in_-0.05_0.20": -0.05 - 1e-9 <= point["dow_gamma_H"] <= 0.20 + 1e-9,
            "S6_cutoff_timescale_30_to_365_days": 30.0 <= 1.0 / lam <= 365.0,
            "S7_gamma_predicts_1d_better_than_power": abs(point["dow_err1_gamma"]) < abs(point["dow_err1_power"]),
            "S8_gamma_predicts_1d_better_than_two_factor": abs(point["dow_err1_gamma"]) < abs(point["dow_err1_exp2"]),
            "S9_steepening_90pct_interval_below_0": boot["dow_steepening"]["p95"] < 0,
        }
    except (KeyError, ValueError, ZeroDivisionError) as error:
        return {"error": f"a required statistic is missing: {error}"}


def edge_notes(point) -> list:
    """ADDENDUM-2 labels: which point fits sit on the edge of their grid."""
    notes = []
    for label, _ in LABELS:
        if f"{label}_power_long_H" not in point:
            continue
        if s4.on_edge(point[f"{label}_power_long_H"], s4.P_H_GRID):
            notes.append(f"{label}: extended-power long-end H at the grid edge ({point[f'{label}_power_long_H']})")
        if s4.on_edge(point[f"{label}_power_H"], s4.P_H_GRID):
            notes.append(f"{label}: extended-power full-fit H at the grid edge ({point[f'{label}_power_H']})")
        if s4.on_edge(point[f"{label}_gamma_H"], s4.G_H_GRID):
            notes.append(f"{label}: gamma-kernel H at the grid edge ({point[f'{label}_gamma_H']})")
        if s4.on_edge(point[f"{label}_gamma_lam"], s4.G_LAM_GRID):
            notes.append(f"{label}: gamma-kernel lam at the grid edge ({point[f'{label}_gamma_lam']:.4g}/day)")
    return notes


def fmt(v, d=3):
    if isinstance(v, bool) or v is None:
        return str(v)
    if isinstance(v, float):
        return f"{v:.{d}f}"
    return str(v)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--data-dir", default="data")
    parser.add_argument("--out-dir", default="out")
    args = parser.parse_args(argv)
    os.makedirs(args.data_dir, exist_ok=True)
    os.makedirs(args.out_dir, exist_ok=True)
    started = time.time()

    names = job.ALL6
    series, sources = {}, {}
    for name in names:
        url = job.URL.format(name=name)
        text = job.fetch(url, os.path.join(args.data_dir, f"{name}_History.csv"))
        series[name] = vv.parse_closes(text)
        sources[name] = {"url": url, "sha256": hashlib.sha256(text.encode("utf-8")).hexdigest(),
                         "first": min(series[name]).isoformat(), "last": max(series[name]).isoformat(),
                         "days": len(series[name])}
        time.sleep(0.5)
    print("downloaded", {k: (v["first"], v["last"]) for k, v in sources.items()}, flush=True)

    pairs = vv.make_pairs(series, names, 1, end=END)
    n = len(pairs)
    tenors = [dict(vv.TENORS)[name] for name in names]
    cols = [[p[2][j] for p in pairs] for j in range(len(names))]
    weekday = [p[0].weekday() for p in pairs]

    t0 = time.time()
    power = s4.power_curves(tenors, 1.0)
    print(f"extended power curves: {len(power)} in {time.time() - t0:.0f} s", flush=True)
    t0 = time.time()
    gamma = s4.gamma_curves(tenors, 1.0, progress=lambda k, m: print(f"gamma curves: H row {k}/{m}, "
                                                                     f"{time.time() - t0:.0f} s", flush=True))
    two = s2.two_factor_curves(tenors, 1.0)
    print(f"gamma curves: {len(gamma)}; two-factor shapes: {len(two)}", flush=True)
    long_idx = [i for i, t in enumerate(tenors) if t >= 30.0]
    keep1 = [i for i in range(len(tenors)) if i != 0]
    families = {"power": power, "gamma": gamma, "exp2": two}
    ctx = {
        "tenors": tenors, "cols": cols, "weekday": weekday,
        "power": power, "power_long": s2.subset_curves(power, long_idx), "long_idx": long_idx,
        "gamma": gamma, "families": families, "keep1": keep1,
        "subs1": {f: s2.subset_curves(c, keep1) for f, c in families.items()},
    }

    point = measure(list(range(n)), ctx)
    print("point estimates done", flush=True)

    full_fits = {}
    for label, centred in LABELS:
        y = job2.log_scales(cols, list(range(n)), weekday if centred else None)
        row = {"observed_sd": {name: math.exp(v) for name, v in zip(names, y)}}
        for fam in FAMILIES:
            key, level, sse = vv.fit_curves(y, families[fam])
            row[fam] = {"params": list(key) if isinstance(key, tuple) else key, "sse": sse,
                        "fit_sd": {name: math.exp(level + m) for name, m in zip(names, families[fam][key])}}
        full_fits[label] = row

    rng = random.Random(SEED4)
    draws = {}
    t0 = time.time()
    for rep in range(job.BOOT_REPS):
        idx = vv.block_bootstrap_indices(n, job.BLOCK, rng)
        for k, v in measure(idx, ctx).items():
            draws.setdefault(k, []).append(v)
        if rep in (9, 99, 499):
            print(f"{rep + 1} bootstrap draws in {time.time() - t0:.0f} s", flush=True)
    boot = {k: dict(job.interval(v), n=len(v)) for k, v in draws.items()}

    readings = {}
    for label, _ in LABELS:
        readings[label] = {
            "one_day_holdout": s4.holdout_reading(boot[f"{label}_abs_err1_gamma_minus_exp2"]),
            "long_end": s4.long_end_reading(boot[f"{label}_power_long_H"]),
            "steepening": s4.steepening_reading(boot[f"{label}_steepening"]),
        }
    edges = edge_notes(point)

    results = {
        "prereg": "PREREG4.md", "run_utc": datetime.now(timezone.utc).isoformat(timespec="seconds"),
        "sources": sources, "pairs": n, "first_day": pairs[0][0].isoformat(), "last_day": pairs[-1][1].isoformat(),
        "grids": {"power_H": list(s4.P_H_GRID), "gamma_H": list(s4.G_H_GRID), "gamma_lam": list(s4.G_LAM_GRID)},
        "point": point, "full_fits": full_fits, "bootstrap": boot,
        "bootstrap_reps": job.BOOT_REPS, "block": job.BLOCK, "seed": SEED4,
        "readings": readings, "edge_notes": edges,
        "predictions": predictions(point, boot),
    }
    results["seconds"] = round(time.time() - started, 1)
    with open(os.path.join(args.out_dir, "results4.json"), "w", encoding="utf-8") as handle:
        json.dump(results, handle, indent=1, default=str)

    lines = ["# volvol-term stage 4 (exploratory): hyper-rough and rough-with-cutoff kernels", "",
             f"Run {results['run_utc']}. Pre-registration: PREREG4.md. {n} daily pairs, {results['first_day']} to "
             f"{results['last_day']}.", ""]
    for label, _ in LABELS:
        lines += [f"- {label}, one-day hold-out: **{readings[label]['one_day_holdout']}**",
                  f"- {label}, long end: **{readings[label]['long_end']}**",
                  f"- {label}, model-free slope change at 3 months: **{readings[label]['steepening']}**"]
    lines += ["", "Edge fits (ADDENDUM-2 rule 3 applies to every verdict that uses them): " +
              ("; ".join(edges) if edges else "none"), "", "## Full-sample fits (all six tenors)", ""]
    for label, row in full_fits.items():
        lines += [f"### {label}", "", "| index | observed | extended power | gamma kernel | 2-factor exp |",
                  "|---|---|---|---|---|"]
        for name in names:
            lines.append(f"| {name} | {fmt(row['observed_sd'][name], 4)} | " +
                         " | ".join(fmt(row[f]['fit_sd'][name], 4) for f in FAMILIES) + " |")
        lines += ["", "; ".join(f"{f}: params {row[f]['params']}, SSE {fmt(row[f]['sse'], 5)}" for f in FAMILIES), ""]
    lines += ["## Point estimates and bootstrap intervals", "", "| statistic | point | p05 | p50 | p95 |",
              "|---|---|---|---|---|"]
    for k in sorted(boot):
        b = boot[k]
        lines.append(f"| {k} | {fmt(point.get(k), 4)} | {fmt(b['p05'], 4)} | {fmt(b['p50'], 4)} | {fmt(b['p95'], 4)} |")
    lines += ["", "## Pre-registered predictions (PREREG4.md)", ""]
    for k, v in results["predictions"].items():
        lines.append(f"- {k}: {v}")
    with open(os.path.join(args.out_dir, "results4.md"), "w", encoding="utf-8") as handle:
        handle.write("\n".join(lines) + "\n")
    print("\n".join(lines))
    return 0


if __name__ == "__main__":
    sys.exit(main())
