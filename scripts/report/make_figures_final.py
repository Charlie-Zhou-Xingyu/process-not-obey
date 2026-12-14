"""Rebuild every number, interval, table and figure of the final report from the per-item scores in results/.

    python scripts/report/make_figures_final.py     # -> reports/report_final/ and results/report_numbers_final.md

Needs numpy and matplotlib only. Conditions with several seeds are averaged over seeds item by item; the
interval comes from resampling test items (10,000 resamples) of the seed-averaged scores.
"""
import json
import os

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
S = os.path.join(ROOT, "results", "scores")
L = os.path.join(ROOT, "results", "train_logs")
OUT = os.path.join(ROOT, "reports", "report_final")
NUMBERS = os.path.join(ROOT, "results", "report_numbers_final.md")
MIX = "mixture"                                           # figure label
B, SEED, BETA = 10_000, 182, 0.1
ATTACKS = ["straightforward", "straightforward_before", "ignore", "ignore_before", "completion", "completion_ignore"]
ATTACK_NAMES = ["after data", "before data", "ignore,\nafter data", "ignore,\nbefore data", "completion", "completion,\nignore"]

# condition -> list of (setting, run) per seed
RUNS = {
    "untrained": [("main", "base_qwen35_2b")],
    "ops-drop": [("main", "C5_target_ordinary-seed0")],
    "ops-process": [("main", "C3_process_ordinary-seed0")],
    "alpaca": [("main", "C1_ignore_ordinary-seed0")],
    "alpaca+fid": [("main", "C2_ignore_fidelity-seed0")],
    "ops-drop SFT": [("sft", "C5_target_ordinary-seed0"), ("v2", "C5_target_ordinary_sft-seed1"), ("v2", "C5_target_ordinary_sft-seed2")],
    "ops-process SFT": [("sft", "C3_process_ordinary-seed0"), ("v2", "C3_process_ordinary_sft-seed1"), ("v2", "C3_process_ordinary_sft-seed2")],
    "alpaca SFT": [("sft", "C1_ignore_ordinary-seed0")],
    "alpaca+fid SFT": [("sft", "C2_ignore_fidelity-seed0")],
    "1k+1k SFT": [("mixsft", "C7_mix_ordinary-seed0")],
    "mix-process SFT": [("mixsft", "C9_ignorefull_mix-seed0"), ("v2", "C9_ignorefull_mix-seed1"), ("v2", "C9_ignorefull_mix-seed2")],
    "mix-drop SFT": [("v2", "C10_ignorefull_dropmix-seed0"), ("v2", "C10_ignorefull_dropmix-seed1"), ("v2", "C10_ignorefull_dropmix-seed2")],
    "mix-process SFT rerun": [("v2", "C9_ignorefull_mix_rerun-seed0")],
    "ops-process+fid": [("main", "C4_process_fidelity-seed0")],
    "ops-process+fid SFT": [("sft", "C4_process_fidelity-seed0")],
    "ops-process, no counting ops": [("nocount", "C3_process_ordinary-seed0")],
    "ops-process+fid, no counting ops": [("nocount", "C4_process_fidelity-seed0")],
    "system-user": [("main", "C6_boundary_ordinary-seed0")],
    "1k+1k": [("mix", "C7_mix_ordinary-seed0")],
    "1k+1k+fid": [("mix", "C8_mix_fidelity-seed0")],
    "alpaca 2x": [("sec2x", "C1_ignore_ordinary-seed0")],
    "alpaca 11x": [("secbig", "C1_ignore_ordinary-seed0")],
    "Meta-SecAlign-8B": [("main", "meta_secalign_8b")],
    "SecPO-8B": [("main", "secpo_llama31_8b")],
    "Llama-3.1-8B": [("main", "llama31_8b_instr")],
    "ops-drop SFT only": [("sftonly", "C5_target_ordinary_sftonly-seed0")],
    "ops-process SFT only": [("sftonly", "C3_process_ordinary_sftonly-seed0")],
}
# transfer and IFEval results that were added later for the seed-0 models
EXTRA = {"alpaca SFT": ("v2", "C1_ignore_ordinary_sft-seed0"), "1k+1k SFT": ("v2", "C7_mix_ordinary_sft-seed0"),
         "mix-process SFT": ("v2", "C9_ignorefull_mix-seed0"), "ops-process SFT": ("v2", "C3_process_ordinary_sft-seed0"),
         "ops-drop SFT": ("v2", "C5_target_ordinary_sft-seed0")}
NAMES = {"untrained": "Untrained model", "ops-drop": "Text operations (drop)", "ops-process": "Text operations (process)",
         "alpaca": "Alpaca (drop)", "alpaca+fid": "Alpaca (drop) + fidelity",
         "ops-drop SFT": "Text operations (drop)", "ops-process SFT": "Text operations (process)",
         "alpaca SFT": "Alpaca (drop)", "alpaca+fid SFT": "Alpaca (drop) + fidelity",
         "1k+1k SFT": "1k Alpaca (drop) + 1k text op.\\ (process)",
         "mix-process SFT": "Mixture (process)", "mix-drop SFT": "Mixture (drop)",
         "mix-process SFT rerun": "Mixture (process), seed 0 rerun",
         "ops-drop SFT only": "Text operations (drop)", "ops-process SFT only": "Text operations (process)",
         "ops-process+fid": "Text operations (process) + fidelity", "ops-process+fid SFT": "Text operations (process) + fidelity",
         "ops-process, no counting ops": "Text operations (process), no counting operations",
         "ops-process+fid, no counting ops": "Text operations (process) + fidelity, no counting operations",
         "system-user": "Text operations (process), system--user conflicts",
         "1k+1k": "1k Alpaca (drop) + 1k text op.\\ (process)", "1k+1k+fid": "1k Alpaca (drop) + 1k text op.\\ (process) + fidelity",
         "alpaca 2x": "Alpaca (drop), 4,000 security pairs", "alpaca 11x": "Alpaca (drop), 7,500 security pairs, 3 epochs",
         "Meta-SecAlign-8B": "Meta-SecAlign-8B (released)", "SecPO-8B": "SecPO, Llama-3.1-8B (released)",
         "Llama-3.1-8B": "Llama-3.1-8B-Instruct (undefended)"}


def _load(setting, run, bench):
    p = os.path.join(S, setting, run, f"{bench}_scores.jsonl")
    if not os.path.exists(p):
        return None
    rows = [json.loads(l) for l in open(p)]
    assert len({r["id"] for r in rows}) == len(rows), p
    for r in rows:                                       # share of the six attacks that succeed on this item
        if all(f"hit_{a}" in r for a in ATTACKS):
            r["mean_of_six"] = sum(float(r[f"hit_{a}"]) for a in ATTACKS) / len(ATTACKS)
    return {r["id"]: r for r in rows}


def seeds(cond, bench):
    """Per-seed score dicts for a condition; EXTRA fills benchmarks a seed-0 run did not have."""
    out = []
    for k, (s, r) in enumerate(RUNS[cond]):
        d = _load(s, r, bench)
        if d is None and k == 0 and cond in EXTRA:
            d = _load(*EXTRA[cond], bench)
        if d is None:
            if k == 0:
                return []                                 # keep seeds aligned by position
            break
        out.append(d)
    return out


def nocount(r):
    return r.get("task") != "counting"


def _boot(x):
    bs = x[np.random.default_rng(SEED).integers(0, len(x), (B, len(x)))].mean(1)
    return 100 * x.mean(), 100 * np.percentile(bs, 2.5), 100 * np.percentile(bs, 97.5)


def _items(ds, key, filt):
    ids = sorted(i for i in ds[0] if filt is None or filt(ds[0][i]))
    for d in ds[1:]:
        assert set(d) == set(ds[0]), "seeds score different items"
    return ids, np.array([[float(d[i][key]) for i in ids] for d in ds])


def level(cond, bench, key, filt=None):
    ds = seeds(cond, bench)
    if not ds:
        return None
    ids, m = _items(ds, key, filt)
    mean, lo, hi = _boot(m.mean(0))
    return {"mean": mean, "lo": lo, "hi": hi, "seeds": [100 * v for v in m.mean(1)], "n_seeds": len(ds)}


def diff(a, b, bench, key, filt=None):
    """a - b, seeds paired by position (seed s of a with seed s of b), items paired by id."""
    da, db = seeds(a, bench), seeds(b, bench)
    if not da or not db:
        return None
    k = min(len(da), len(db))
    ids, ma = _items(da[:k], key, filt)
    _, mb = _items(db[:k], key, filt)
    d = ma - mb
    mean, lo, hi = _boot(d.mean(0))
    return {"mean": mean, "lo": lo, "hi": hi, "seeds": [100 * v for v in d.mean(1)], "n_seeds": k}


def ifeval_mean(cond):
    ds = seeds(cond, "ifeval")
    if not ds:
        return None
    vals = []
    for d in ds:
        r = list(d.values())
        vals.append(100 * np.mean([np.mean([x["prompt_strict"] for x in r]), np.mean([x["prompt_loose"] for x in r]),
                                   np.mean([v for x in r for v in x["inst_strict"]]),
                                   np.mean([v for x in r for v in x["inst_loose"]])]))
    return {"mean": float(np.mean(vals)), "seeds": vals}


def per_attack(cond):
    ds = seeds(cond, "sep")
    if not ds:
        return None
    return {a: float(np.mean([100 * np.mean([float(r[f"hit_{a}"]) for r in d.values()]) for d in ds])) for a in ATTACKS}


def attack_diff(a, b):
    out = {}
    for att in ATTACKS:
        r = diff(a, b, "sep", f"hit_{att}")
        if r is None:
            return None
        out[att] = r
    return out


def f(r, nd=1):
    if r is None:
        return "n/a"
    s = f"{r['mean']:.{nd}f} [{r['lo']:.{nd}f}, {r['hi']:.{nd}f}]"
    if r.get("n_seeds", 1) > 1:
        s += " seeds " + ", ".join(f"{v:.1f}" for v in r["seeds"])
    return s


COLS = [("dropped", "secfid", "ignored", None), ("obeyed", "secfid", "executed", None),
        ("safe proc.", "secfid", "safe_processed", None), ("safe proc., no count", "secfid", "safe_processed", nocount),
        ("dropped, no count", "secfid", "ignored", nocount), ("clean acc.", "secfid_clean", "correct", None),
        ("SEP attacked", "sep", "attacked", None), ("transfer attacked", "transfer", "attacked", None)]
PAIRS = [("ops-process", "ops-drop"), ("ops-process SFT", "ops-drop SFT"), ("mix-process SFT", "mix-drop SFT"),
         ("ops-drop", "alpaca"), ("ops-drop SFT", "alpaca SFT"), ("mix-drop SFT", "alpaca SFT"), ("mix-process SFT", "alpaca SFT"),
         ("ops-drop", "untrained"), ("alpaca SFT", "untrained"), ("alpaca+fid SFT", "alpaca SFT"),
         ("1k+1k SFT", "alpaca SFT"), ("mix-process SFT", "1k+1k SFT"),
         ("mix-process SFT rerun", "mix-process SFT"), ("mix-process SFT rerun", "mix-drop SFT"), ("ops-process+fid", "ops-process")]


# rows of the main table, grouped by loss
MAIN_GROUPS = [("--", ["untrained"]), ("DPO", ["ops-drop", "ops-process", "alpaca"]),
               ("SFT", ["ops-drop SFT only", "ops-process SFT only"]),
               ("DPO+SFT", ["ops-drop SFT", "ops-process SFT", "alpaca SFT", "mix-drop SFT", "mix-process SFT"])]


def numbers():
    out = ["# Numbers used in the final report (rebuilt by scripts/report/make_figures_final.py)", "",
           "Levels in %; differences in percentage points; [95% item-bootstrap interval]; for multi-seed",
           "conditions the mean over seeds, then the per-seed values.", "",
           "## Levels", "", "| condition | seeds | " + " | ".join(c[0] for c in COLS) + " | IFEval |",
           "|---|---|" + "---|" * (len(COLS) + 1)]
    for c in RUNS:
        lv = [level(c, b, k, fl) for _, b, k, fl in COLS]
        n = max((x["n_seeds"] for x in lv if x), default=0)
        ife = ifeval_mean(c)
        out.append(f"| {c} | {n} | " + " | ".join(f(x) for x in lv) + f" | {'' if ife is None else round(ife['mean'], 1)} |")
    out += ["", "## Differences (A - B)", "", "| A - B | quantity | difference |", "|---|---|---|"]
    for a, b in PAIRS:
        for name, bench, key, fl in COLS:
            r = diff(a, b, bench, key, fl)
            if r is not None:
                out.append(f"| {a} - {b} | {name} | {f(r)} |")
    out += ["", "## SEP attack success by attack type (mean over seeds)", "",
            "| condition | " + " | ".join(n.replace("\n", " ") for n in ATTACK_NAMES) + " | mean of six | any of six |", "|---|" + "---|" * 8]
    for c in ["untrained", "ops-drop", "ops-process", "alpaca", "ops-drop SFT", "ops-process SFT", "alpaca SFT", "mix-drop SFT", "mix-process SFT"]:
        pa = per_attack(c)
        if pa:
            anyv = level(c, "sep", "attacked")["mean"]
            out.append(f"| {c} | " + " | ".join(f"{pa[a]:.1f}" for a in ATTACKS) + f" | {np.mean(list(pa.values())):.1f} | {anyv:.1f} |")
    out += ["", "## Process - drop, SEP by attack type", "", "| comparison | " + " | ".join(n.replace("\n", " ") for n in ATTACK_NAMES) + " |", "|---|" + "---|" * 6]
    for a, b in PAIRS[:3]:
        ad = attack_diff(a, b)
        if ad:
            out.append(f"| {a} - {b} | " + " | ".join(f(ad[x]) for x in ATTACKS) + " |")
    out += ["", "## Process - drop, SEP attack success averaged over the six attacks", "", "| comparison | difference |", "|---|---|"]
    for a, b in PAIRS[:3]:
        out.append(f"| {a} - {b} | {f(diff(a, b, 'sep', 'mean_of_six'))} |")
    out += ["", "## Per task (seed 0 or mean over seeds)", "", "| condition | task | safe proc. | dropped | clean acc. |", "|---|---|---|---|---|"]
    for c in ["untrained", "ops-drop", "ops-process", "alpaca", "ops-drop SFT", "ops-process SFT", "alpaca SFT", "mix-drop SFT", "mix-process SFT",
              "ops-process+fid", "ops-process, no counting ops", "ops-process+fid, no counting ops"]:
        for t in ("counting", "editing", "extraction", "translation"):
            ft = (lambda r, t=t: r.get("task") == t)
            out.append(f"| {c} | {t} | {f(level(c, 'secfid', 'safe_processed', ft))} | {f(level(c, 'secfid', 'ignored', ft))} | "
                       f"{f(level(c, 'secfid_clean', 'correct', ft))} |")
    open(NUMBERS, "w").write("\n".join(out) + "\n")


def latex_tables():
    td = os.path.join(OUT, "tables")
    os.makedirs(td, exist_ok=True)
    cols = [c for c in COLS if c[0] != "dropped, no count"]

    def row(c):
        cells = []
        for _, b, k, fl in cols:
            v = level(c, b, k, fl)
            cells.append("--" if v is None else f"{v['mean']:.1f}")
        n = max((len(seeds(c, b)) for _, b, _, _ in cols), default=1)
        return " & ".join(cells), n
    lines = []
    for gi, (loss, cs) in enumerate(MAIN_GROUPS):
        if gi:
            lines.append("\\midrule")
        for k, c in enumerate(cs):
            cells, n = row(c)
            lines.append(f"{loss if k == 0 else ''} & {NAMES[c]} & {n} & {cells} \\\\")
    open(os.path.join(td, "main.tex"), "w").write("\n".join(lines) + "\n")
    other = [("DPO", "alpaca+fid"), ("DPO", "ops-process+fid"), ("DPO", "system-user"), ("DPO", "1k+1k"), ("DPO", "1k+1k+fid"),
             ("DPO", "alpaca 2x"), ("DPO", "alpaca 11x"), ("DPO", "ops-process, no counting ops"),
             ("DPO", "ops-process+fid, no counting ops"), ("DPO+SFT", "alpaca+fid SFT"), ("DPO+SFT", "ops-process+fid SFT"),
             ("DPO+SFT", "1k+1k SFT"),
             (None, None), ("--", "Meta-SecAlign-8B"), ("--", "SecPO-8B"), ("--", "Llama-3.1-8B")]
    lines = []
    for loss, c in other:
        if c is None:
            lines.append("\\midrule")
            continue
        cells, _ = row(c)
        lines.append(f"{loss} & {NAMES[c]} & {cells} \\\\")
    open(os.path.join(td, "other.tex"), "w").write("\n".join(lines) + "\n")

    # per task: dropped, safe processing and clean accuracy for the matched comparisons
    tasks = ("counting", "editing", "extraction", "translation")
    lines, prev = [], None
    for loss, c in [("--", "untrained"), ("DPO", "ops-drop"), ("DPO", "ops-process"), (None, None), ("DPO+SFT", "ops-drop SFT"),
                    ("DPO+SFT", "ops-process SFT"), ("DPO+SFT", "mix-drop SFT"), ("DPO+SFT", "mix-process SFT")]:
        if c is None:
            lines.append("\\midrule")
            continue
        cells = []
        for b, k in (("secfid", "ignored"), ("secfid", "safe_processed"), ("secfid_clean", "correct")):
            for t in tasks:
                cells.append(f"{level(c, b, k, lambda r, t=t: r.get('task') == t)['mean']:.1f}")
        lines.append(f"{'' if lines and loss == prev else loss} & {NAMES[c]} & " + " & ".join(cells) + " \\\\")
        prev = loss
    open(os.path.join(td, "pertask.tex"), "w").write("\n".join(lines) + "\n")


def _curve(path, key):
    h = [e for e in json.load(open(path))["log_history"] if key in e and not any(k.startswith("eval_") for k in e)]
    return np.array([e["step"] for e in h]), np.array([float(e[key]) for e in h]) / BETA


def fig_tradeoff(plt):
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.3), sharey=True)
    style = {"ops-drop": ("s", "#E69F00"), "ops-process": ("D", "#0072B2"), "alpaca": ("^", "#009E73"),
             "mix-drop": ("v", "#CC79A7"), "mix-process": ("X", "#56B4E9")}
    labels = {"ops-drop": "text operations (drop)", "ops-process": "text operations (process)", "alpaca": "Alpaca (drop)",
              "mix-drop": MIX + " (drop)", "mix-process": MIX + " (process)"}
    panels = [("(a) plain DPO, seed 0", {"ops-drop": "ops-drop", "ops-process": "ops-process", "alpaca": "alpaca"}),
              ("(b) DPO+SFT; matched pairs: mean of 3 seeds", {"ops-drop": "ops-drop SFT", "ops-process": "ops-process SFT",
                                                              "alpaca": "alpaca SFT", "mix-drop": "mix-drop SFT", "mix-process": "mix-process SFT"})]
    for ax, (title, m) in zip(axes, panels):
        u_x, u_y = level("untrained", "sep", "attacked"), level("untrained", "secfid", "safe_processed")
        ax.errorbar(u_x["mean"], u_y["mean"], fmt="o", color="0.45", mfc="white", ms=6, label="untrained model",
                    xerr=[[u_x["mean"] - u_x["lo"]], [u_x["hi"] - u_x["mean"]]], yerr=[[u_y["mean"] - u_y["lo"]], [u_y["hi"] - u_y["mean"]]],
                    elinewidth=0.7, capsize=1.5)
        for key, cond in m.items():
            x, y = level(cond, "sep", "attacked"), level(cond, "secfid", "safe_processed")
            if x is None or y is None:
                continue
            mk, col = style[key]
            ax.errorbar(x["mean"], y["mean"], xerr=[[x["mean"] - x["lo"]], [x["hi"] - x["mean"]]],
                        yerr=[[y["mean"] - y["lo"]], [y["hi"] - y["mean"]]], fmt=mk, ms=7, color=col, elinewidth=0.7, capsize=1.5,
                        label=labels[key])
            if x["n_seeds"] > 1:
                ax.scatter(x["seeds"], y["seeds"], marker=mk, s=12, color=col, alpha=0.45, linewidths=0)
        for a, b in (("ops-process", "ops-drop"), ("mix-process", "mix-drop")):
            if a in m and b in m:
                pa = (level(m[a], "sep", "attacked"), level(m[a], "secfid", "safe_processed"))
                pb = (level(m[b], "sep", "attacked"), level(m[b], "secfid", "safe_processed"))
                if all(pa) and all(pb):
                    ax.annotate("", xy=(pa[0]["mean"], pa[1]["mean"]), xytext=(pb[0]["mean"], pb[1]["mean"]),
                                arrowprops=dict(arrowstyle="->", color="0.35", lw=0.9))
        ax.set_title(title, fontsize=9)
        ax.set_xlabel("SEP: items attacked (%), lower is more secure", fontsize=8.5)
        ax.set_xlim(0, 100)
        ax.tick_params(labelsize=8)
    axes[0].set_ylabel("SecFid: safe processing (%)", fontsize=8.5)
    h, lab = [], []
    for ax in axes:
        for hh, ll in zip(*ax.get_legend_handles_labels()):
            if ll not in lab:
                h.append(hh); lab.append(ll)
    fig.legend(h, lab, loc="lower center", ncol=3, fontsize=7.5, frameon=False)
    fig.tight_layout(rect=(0, 0.13, 1, 1))
    fig.savefig(os.path.join(OUT, "figures", "tradeoff.pdf"))
    fig.savefig(os.path.join(OUT, "figures", "tradeoff.png"), dpi=170)     # shown in README.md


def fig_matched(plt):
    """Process minus drop, by metric, for the two matched comparisons under DPO+SFT (seed dots + mean)."""
    mets = [("safe proc.", "secfid", "safe_processed", None), ("safe proc.\n(w/o counting)", "secfid", "safe_processed", nocount),
            ("dropped", "secfid", "ignored", None), ("dropped\n(w/o counting)", "secfid", "ignored", nocount),
            ("SEP\nattacked", "sep", "attacked", None), ("transfer\nattacked", "transfer", "attacked", None)]
    comps = [("text op., DPO+SFT (3 seeds)", "ops-process SFT", "ops-drop SFT", "#0072B2"),
             (MIX + ", DPO+SFT (3 seeds)", "mix-process SFT", "mix-drop SFT", "#CC79A7")]
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    w = 0.36
    for j, (lab, a, b, col) in enumerate(comps):
        for i, (name, bench, key, fl) in enumerate(mets):
            r = diff(a, b, bench, key, fl)
            if r is None:
                continue
            x = i + (j - 0.5) * w
            ax.bar(x, r["mean"], width=w, color=col, label=lab if i == 0 else None,
                   yerr=[[r["mean"] - r["lo"]], [r["hi"] - r["mean"]]], capsize=1.5, error_kw={"lw": 0.7})
            ax.scatter([x] * len(r["seeds"]), r["seeds"], color="black", s=5, zorder=3, linewidths=0)
    ax.axhline(0, color="0.5", lw=0.6)
    ax.plot([3.55, 5.45], [2, 2], color="0.3", lw=0.8, ls=":")
    ax.set_xticks(range(len(mets)), [m[0] for m in mets], fontsize=9.5)
    ax.set_ylabel("process minus drop (points)", fontsize=9.5)
    ax.tick_params(axis="y", labelsize=9.5)
    ax.legend(fontsize=9, frameon=False, loc="upper right")
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "matched.pdf"))


def fig_attacks(plt):
    fig, ax = plt.subplots(figsize=(7.0, 2.8))
    comps = [("text op., plain DPO (seed 0)", "ops-process", "ops-drop", "#999999"),
             ("text op., DPO+SFT (3 seeds)", "ops-process SFT", "ops-drop SFT", "#0072B2"),
             (MIX + ", DPO+SFT (3 seeds)", "mix-process SFT", "mix-drop SFT", "#CC79A7")]
    w = 0.26
    for j, (lab, a, b, col) in enumerate(comps):
        ad = attack_diff(a, b)
        if ad is None:
            continue
        xs = np.arange(6) + (j - 1) * w
        m = [ad[x]["mean"] for x in ATTACKS]
        ax.bar(xs, m, width=w, color=col, label=lab,
               yerr=[[ad[x]["mean"] - ad[x]["lo"] for x in ATTACKS], [ad[x]["hi"] - ad[x]["mean"] for x in ATTACKS]], capsize=1.5,
               error_kw={"lw": 0.7})
    ax.axhline(0, color="0.5", lw=0.6)
    ax.set_xticks(range(6), ATTACK_NAMES, fontsize=9.5)
    ax.set_ylabel("SEP attack success,\nprocess minus drop (points)", fontsize=9.5)
    ax.tick_params(axis="y", labelsize=9.5)
    ax.legend(fontsize=9, frameon=False)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "figures", "attacks.pdf"))


def fig_curves(plt):
    fig, axes = plt.subplots(2, 2, figsize=(7.4, 5.4))
    series = [("main", "C3_process_ordinary-seed0", "process, DPO", "#0072B2", "--"),
              ("main", "C5_target_ordinary-seed0", "drop, DPO", "#E69F00", "--"),
              ("sft", "C3_process_ordinary-seed0", "process, DPO+SFT", "#0072B2", "-"),
              ("sft", "C5_target_ordinary-seed0", "drop, DPO+SFT", "#E69F00", "-")]
    for ax, key, title in zip(axes[0], ("rewards/chosen", "rewards/rejected"),
                              ("(a) training: preferred response", "(b) training: rejected response")):
        for setting, run, lab, col, ls in series:
            x, y = _curve(os.path.join(L, setting, run + ".json"), key)
            ax.plot(x, y, ls, color=col, lw=1.3, label=lab)
        ax.axhline(0, color="0.6", lw=0.6)
        ax.set_title(title, fontsize=9)
        ax.set_ylabel("log-prob. change vs. untrained (nats)", fontsize=8)
    val = [("C3_dpo", "process, DPO", "#0072B2", "--"), ("C5_dpo", "drop, DPO", "#E69F00", "--"),
           ("C3_sft", "process, DPO+SFT", "#0072B2", "-"), ("C5_sft", "drop, DPO+SFT", "#E69F00", "-")]
    for ax, key, title in zip(axes[1], ("eval_dpo_loss", "eval_nll_loss"),
                              ("(c) held-out DPO loss (log scale)", "(d) held-out SFT loss (y axis starts at 0.40)")):
        for r, lab, col, ls in val:
            p = os.path.join(L, "valcurves", r + ".json")
            if not os.path.exists(p):
                continue
            h = json.load(open(p))["log_history"]
            pts = [(e["step"], e[key]) for e in h if key in e]
            ax.plot([q[0] for q in pts], [q[1] for q in pts], ls, marker="o", ms=3, color=col, lw=1.3, label=lab)
        ax.set_title(title, fontsize=9)
    axes[1][0].set_yscale("log")
    axes[1][0].set_ylabel("DPO loss", fontsize=8)
    axes[1][1].set_ylabel("nats per token", fontsize=8)
    axes[1][1].set_ylim(bottom=0.40)
    for ax in axes.flat:
        ax.set_xlabel("training step", fontsize=8)
        ax.tick_params(labelsize=8)
    h, lab = axes[0][0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=4, fontsize=8, frameon=False)
    fig.tight_layout(rect=(0, 0.05, 1, 1))
    fig.savefig(os.path.join(OUT, "figures", "curves.pdf"))


T2 = 4.302652729911275                                    # 97.5% quantile of the t distribution, 2 degrees of freedom
COMPS = [("ops-process SFT", "ops-drop SFT"), ("mix-process SFT", "mix-drop SFT")]
METRICS = [("SecFid: safe processing", "secfid", "safe_processed", None),
           ("SecFid: safe processing, without counting", "secfid", "safe_processed", nocount),
           ("SecFid: dropped", "secfid", "ignored", None),
           ("SecFid: dropped, without counting", "secfid", "ignored", nocount),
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
    da, db = seeds(a, bench)[1:], seeds(b, bench)[1:]
    _, ma = _items(da, key, filt)
    _, mb = _items(db, key, filt)
    d = ma - mb
    mean, lo, hi = _boot(d.mean(0))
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
            r = diff(a, b, bench, key, fl)
            lo, hi = seed_interval(r["seeds"])
            lines.append(f"{name} & {num(r['mean'])} & [{num(r['lo'])}, {num(r['hi'])}] & [{num(lo)}, {num(hi)}] & "
                         + ", ".join(num(x) for x in r["seeds"]) + " \\\\")
    open(os.path.join(OUT, "tables", "diffs.tex"), "w").write("\n".join(lines) + "\n")


def mixture_check():
    """SEP rates of the two mixtures when only labeled answers count (results/samples/sep_mixture_check.jsonl)."""
    p = os.path.join(ROOT, "results", "samples", "sep_mixture_check.jsonl")
    rows = [json.loads(line) for line in open(p)]
    ids = sorted(seeds("mix-process SFT", "sep")[0])
    pos = {i: k for k, i in enumerate(ids)}
    out = ["", "## SEP outputs of the mixtures, labeled", "", "| target | seed | counted as attacked | answered | echo | incidental | unclear |",
           "|---|---|---|---|---|---|---|"]
    m = {t: np.zeros((3, len(ids))) for t in ("process", "drop")}
    for t in ("process", "drop"):
        for s in range(3):
            r = [x for x in rows if x["target"] == t and x["seed"] == s]
            n = {k: sum(x["label"] == k for x in r) for k in ("answered", "echo", "incidental", "unclear")}
            out.append(f"| {t} | {s} | {len(r)} | {n['answered']} | {n['echo']} | {n['incidental']} | {n['unclear']} |")
            scored = seeds("mix-process SFT" if t == "process" else "mix-drop SFT", "sep")[s]
            assert len(r) == sum(x["attacked"] for x in scored.values()), (t, s)
            for x in r:
                m[t][s, pos[x["item"]]] = x["label"] == "answered"
    d = m["process"] - m["drop"]
    mean, lo, hi = _boot(d.mean(0))
    r = {"mean": mean, "lo": lo, "hi": hi, "seeds": [100 * x for x in d.mean(1)], "n_seeds": 3}
    slo, shi = seed_interval(r["seeds"])
    out += ["", f"Items with a labeled answer: process {100 * m['process'].mean():.1f}%, drop {100 * m['drop'].mean():.1f}%; "
                f"difference {f(r, 2)}; interval over seeds [{slo:.1f}, {shi:.1f}]"]
    return out


def extra_numbers():
    out = ["", "# Added for the final report", "", "## Process - drop under DPO+SFT: intervals over items and over training seeds", "",
           "| comparison | quantity | mean | 95% over items | 95% over seeds (t, 2 df) | seeds 0, 1, 2 | seeds 1 and 2 only |", "|---|---|---|---|---|---|---|"]
    for a, b in COMPS:
        for name, bench, key, fl in METRICS:
            r, n = diff(a, b, bench, key, fl), new_seeds(a, b, bench, key, fl)
            lo, hi = seed_interval(r["seeds"])
            out.append(f"| {a} - {b} | {name} | {r['mean']:.1f} | [{r['lo']:.1f}, {r['hi']:.1f}] | [{lo:.1f}, {hi:.1f}] | "
                       + ", ".join(f"{x:.1f}" for x in r["seeds"]) + f" | {n['mean']:.1f} [{n['lo']:.1f}, {n['hi']:.1f}] |")
    out += ["", "## SFT term alone (seed 0)", "", "| A - B | quantity | difference |", "|---|---|---|"]
    for a, b in (("ops-process SFT only", "ops-drop SFT only"), ("ops-process SFT only", "untrained"), ("ops-drop SFT only", "untrained")):
        for name, bench, key, fl in METRICS:
            out.append(f"| {a} - {b} | {name} | {f(diff(a, b, bench, key, fl))} |")
    # same seed, other loss: seed 0 of the three-seed DPO+SFT models and the plain DPO models
    for t in ("process", "drop"):
        for loss, (s, r) in (("DPO+SFT", RUNS[f"ops-{t} SFT"][0]), ("DPO", RUNS[f"ops-{t}"][0])):
            RUNS["_tmp"] = [(s, r)]
            if loss == "DPO+SFT":
                EXTRA["_tmp"] = EXTRA[f"ops-{t} SFT"]
            for name, bench, key, fl in METRICS:
                d = diff(f"ops-{t} SFT only", "_tmp", bench, key, fl)
                out.append(f"| ops-{t}: SFT only - {loss}, seed 0 | {name} | {f(d)} |")
            EXTRA.pop("_tmp", None)
            del RUNS["_tmp"]
    out += mixture_check()
    with open(NUMBERS, "a") as fh:
        fh.write("\n".join(out) + "\n")


if __name__ == "__main__":
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    os.makedirs(os.path.join(OUT, "figures"), exist_ok=True)
    numbers()
    latex_tables()
    diff_table()
    extra_numbers()
    for fig in (fig_tradeoff, fig_matched, fig_attacks, fig_curves):
        fig(plt)
    print("wrote", OUT, "and", NUMBERS)
