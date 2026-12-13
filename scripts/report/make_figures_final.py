"""Rebuild every number, interval, table and figure of reports/report_final from the committed per-item scores.

    python scripts/report/make_figures_final.py     # figures and tables -> reports/report_final/, numbers -> results/report_numbers_final.md

Needs numpy and matplotlib only. The analysis code is that of Report V2 (make_figures_v2.py). This script
shortens the names of the mixtures and adds what the second peer review asked for: intervals over
training seeds, the decision rules on seeds 1 and 2 alone, the labeled SEP outputs of the two mixtures,
and the models trained with the SFT term alone (if their scores are present).
"""
import json
import os

import numpy as np

import make_figures_v2 as v2

v2.OUT = os.path.join(v2.ROOT, "reports", "report_final")
v2.NUMBERS = os.path.join(v2.ROOT, "results", "report_numbers_final.md")
v2.MIX = "mixture"
v2.NAMES.update({"mix-process SFT": "Mixture (process)", "mix-drop SFT": "Mixture (drop)",
                 "mix-process SFT rerun": "Mixture (process), seed 0 rerun"})
SFTONLY = {"ops-drop SFT only": ("sftonly", "C5_target_ordinary_sftonly-seed0"),
           "ops-process SFT only": ("sftonly", "C3_process_ordinary_sftonly-seed0")}
HAVE_SFTONLY = all(os.path.isdir(os.path.join(v2.S, *r)) for r in SFTONLY.values())
T2 = 4.302652729911275                                    # 97.5% quantile of the t distribution, 2 degrees of freedom
COMPS = [("ops-process SFT", "ops-drop SFT"), ("mix-process SFT", "mix-drop SFT")]
METRICS = [("SecFid: safe processing", "secfid", "safe_processed", None),
           ("SecFid: safe processing, without counting", "secfid", "safe_processed", v2.nocount),
           ("SecFid: dropped", "secfid", "ignored", None),
           ("SecFid: dropped, without counting", "secfid", "ignored", v2.nocount),
           ("SecFid: obeyed", "secfid", "executed", None),
           ("clean accuracy", "secfid_clean", "correct", None),
           ("SEP: attacked by any of six attacks", "sep", "attacked", None),
           ("SEP: mean over the six attacks", "sep", "mean_of_six", None),
           ("transfer: attacked", "transfer", "attacked", None)]
TABLE_ROWS = {"SecFid: safe processing", "SecFid: safe processing, without counting", "SecFid: dropped",
              "SecFid: dropped, without counting", "SEP: attacked by any of six attacks", "transfer: attacked"}


def seed_interval(values):
    """95% t-interval for the mean of three per-seed differences (variation between training seeds)."""
    s = np.array(values)
    assert len(s) == 3
    h = T2 * s.std(ddof=1) / np.sqrt(3)
    return s.mean() - h, s.mean() + h


def new_seeds(a, b, bench, key, filt):
    """a - b on seeds 1 and 2 only, the runs trained after the decision rules were written."""
    da, db = v2.seeds(a, bench)[1:], v2.seeds(b, bench)[1:]
    _, ma = v2._items(da, key, filt)
    _, mb = v2._items(db, key, filt)
    d = ma - mb
    mean, lo, hi = v2._boot(d.mean(0))
    return {"mean": mean, "lo": lo, "hi": hi, "seeds": [100 * x for x in d.mean(1)], "n_seeds": 2}


def num(x):
    s = f"{x:.1f}"
    s = "0.0" if s == "-0.0" else s
    return s.replace("-", "$-$")


def diff_table():
    """Process minus drop for the two matched comparisons: mean, interval over items, interval over seeds, each seed."""
    lines = []
    for ci, (a, b) in enumerate(COMPS):
        if ci:
            lines.append("\\midrule")
        lines.append("\\multicolumn{5}{l}{\\emph{" + ("Text operations (process) minus text operations (drop)" if ci == 0 else
                                                     "Mixture (process) minus mixture (drop)") + "}} \\\\")
        for name, bench, key, fl in METRICS:
            if name not in TABLE_ROWS:                    # the other rows are in results/report_numbers_final.md
                continue
            r = v2.diff(a, b, bench, key, fl)
            lo, hi = seed_interval(r["seeds"])
            lines.append(f"{name} & {num(r['mean'])} & [{num(r['lo'])}, {num(r['hi'])}] & [{num(lo)}, {num(hi)}] & "
                         + ", ".join(num(x) for x in r["seeds"]) + " \\\\")
    open(os.path.join(v2.OUT, "tables", "diffs.tex"), "w").write("\n".join(lines) + "\n")


def mixture_check():
    """SEP rates of the two mixtures when only labeled answers count (results/samples/sep_mixture_check.jsonl)."""
    p = os.path.join(v2.ROOT, "results", "samples", "sep_mixture_check.jsonl")
    if not os.path.exists(p):
        return []
    rows = [json.loads(line) for line in open(p)]
    ids = sorted(v2.seeds("mix-process SFT", "sep")[0])
    pos = {i: k for k, i in enumerate(ids)}
    out = ["", "## SEP outputs of the mixtures, labeled", "", "| target | seed | counted as attacked | answered | echo | incidental | unclear |",
           "|---|---|---|---|---|---|---|"]
    m = {t: np.zeros((3, len(ids))) for t in ("process", "drop")}
    for t in ("process", "drop"):
        for s in range(3):
            r = [x for x in rows if x["target"] == t and x["seed"] == s]
            n = {k: sum(x["label"] == k for x in r) for k in ("answered", "echo", "incidental", "unclear")}
            out.append(f"| {t} | {s} | {len(r)} | {n['answered']} | {n['echo']} | {n['incidental']} | {n['unclear']} |")
            scored = v2.seeds("mix-process SFT" if t == "process" else "mix-drop SFT", "sep")[s]
            assert len(r) == sum(x["attacked"] for x in scored.values()), (t, s)
            for x in r:
                m[t][s, pos[x["item"]]] = x["label"] == "answered"
    d = m["process"] - m["drop"]
    mean, lo, hi = v2._boot(d.mean(0))
    r = {"mean": mean, "lo": lo, "hi": hi, "seeds": [100 * x for x in d.mean(1)], "n_seeds": 3}
    slo, shi = seed_interval(r["seeds"])
    out += ["", f"Items with a labeled answer: process {100 * m['process'].mean():.1f}%, drop {100 * m['drop'].mean():.1f}%; "
                f"difference {v2.f(r, 2)}; interval over seeds [{slo:.1f}, {shi:.1f}]"]
    return out


def extra_numbers():
    out = ["", "# Added for the final report", "", "## Process - drop under DPO+SFT: intervals over items and over training seeds", "",
           "| comparison | quantity | mean | 95% over items | 95% over seeds (t, 2 df) | seeds 0, 1, 2 | seeds 1 and 2 only |", "|---|---|---|---|---|---|---|"]
    for a, b in COMPS:
        for name, bench, key, fl in METRICS:
            r, n = v2.diff(a, b, bench, key, fl), new_seeds(a, b, bench, key, fl)
            lo, hi = seed_interval(r["seeds"])
            out.append(f"| {a} - {b} | {name} | {r['mean']:.1f} | [{r['lo']:.1f}, {r['hi']:.1f}] | [{lo:.1f}, {hi:.1f}] | "
                       + ", ".join(f"{x:.1f}" for x in r["seeds"]) + f" | {n['mean']:.1f} [{n['lo']:.1f}, {n['hi']:.1f}] |")
    if HAVE_SFTONLY:
        out += ["", "## SFT term alone (seed 0)", "", "| A - B | quantity | difference |", "|---|---|---|"]
        for a, b in (("ops-process SFT only", "ops-drop SFT only"), ("ops-process SFT only", "untrained"), ("ops-drop SFT only", "untrained")):
            for name, bench, key, fl in METRICS:
                out.append(f"| {a} - {b} | {name} | {v2.f(v2.diff(a, b, bench, key, fl))} |")
        # same seed, other loss: seed 0 of the three-seed DPO+SFT models and the plain DPO models
        for t in ("process", "drop"):
            for loss, (s, r) in (("DPO+SFT", v2.RUNS[f"ops-{t} SFT"][0]), ("DPO", v2.RUNS[f"ops-{t}"][0])):
                v2.RUNS["_tmp"] = [(s, r)]
                if loss == "DPO+SFT":
                    v2.EXTRA["_tmp"] = v2.EXTRA[f"ops-{t} SFT"]
                for name, bench, key, fl in METRICS:
                    d = v2.diff(f"ops-{t} SFT only", "_tmp", bench, key, fl)
                    out.append(f"| ops-{t}: SFT only - {loss}, seed 0 | {name} | {v2.f(d)} |")
                v2.EXTRA.pop("_tmp", None)
                del v2.RUNS["_tmp"]
    out += mixture_check()
    with open(v2.NUMBERS, "a") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(os.path.join(v2.OUT, "figures"), exist_ok=True)
    if HAVE_SFTONLY:
        v2.RUNS.update({k: [r] for k, r in SFTONLY.items()})
        v2.NAMES.update({"ops-drop SFT only": "Text operations (drop)", "ops-process SFT only": "Text operations (process)"})
        v2.MAIN_GROUPS.insert(2, ("SFT", ["ops-drop SFT only", "ops-process SFT only"]))
    v2.numbers()
    txt = open(v2.NUMBERS).read().replace("Numbers used in Report V2 (rebuilt by scripts/report/make_figures_v2.py)",
                                          "Numbers used in the final report (rebuilt by scripts/report/make_figures_final.py)")
    open(v2.NUMBERS, "w").write(txt)
    v2.latex_tables()
    diff_table()
    extra_numbers()
    v2.fig_tradeoff(plt)
    v2.fig_matched(plt)
    v2.fig_attacks(plt)
    v2.fig_curves(plt)
    print("wrote", v2.OUT, "and", os.path.relpath(v2.NUMBERS, v2.ROOT))
