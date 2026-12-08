"""Figures for the class poster (48 x 36 in), drawn at print size so that font sizes are the printed sizes.

    .venv/bin/python scripts/report/make_poster_figures.py   # -> reports/poster/figures/

Uses the same per-item scores, pairing and bootstrap as make_figures_v2.py.
"""
import glob
import json
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_figures_v2 as m  # noqa: E402

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402

OUT = os.path.join(m.ROOT, "reports", "poster", "figures")
W = 10.4                      # figure width in inches (column width minus block padding)
FS = 21                       # base font size in pt, as printed
PROC, DROP = "#0072B2", "#E69F00"
GREY = "#8C8C8C"

for p in glob.glob("/usr/local/texlive/*/texmf-dist/fonts/opentype/google/roboto/Roboto-*.otf"):
    font_manager.fontManager.addfont(p)
plt.rcParams.update({"font.family": ["Roboto", "DejaVu Sans"], "font.size": FS, "axes.titlesize": FS, "axes.labelsize": FS,
                     "xtick.labelsize": FS - 2, "ytick.labelsize": FS - 2, "legend.fontsize": FS - 2,
                     "axes.spines.top": False, "axes.spines.right": False, "axes.linewidth": 1.4,
                     "xtick.major.width": 1.4, "ytick.major.width": 1.4, "xtick.major.size": 6, "ytick.major.size": 6,
                     "pdf.fonttype": 42})


def _err(r):
    return [[r["mean"] - r["lo"]], [r["hi"] - r["mean"]]]


def fig_training():
    """Training loss and log-probability changes for the two text-operation sets, seed 0."""
    L = m.L
    runs = [("main", "C3_process_ordinary-seed0", "process, plain DPO", PROC, "--"),
            ("main", "C5_target_ordinary-seed0", "drop, plain DPO", DROP, "--"),
            ("sft", "C3_process_ordinary-seed0", "process, DPO+SFT", PROC, "-"),
            ("sft", "C5_target_ordinary-seed0", "drop, DPO+SFT", DROP, "-")]
    fig = plt.figure(figsize=(W, 6.6))
    gs = fig.add_gridspec(2, 2, height_ratios=[1, 1], hspace=0.75, wspace=0.42)
    ax0 = fig.add_subplot(gs[0, :])
    for setting, run, lab, col, ls in runs:
        h = [e for e in json.load(open(os.path.join(L, setting, run + ".json")))["log_history"] if "loss" in e]
        ax0.plot([e["step"] for e in h], [e["loss"] for e in h], ls, color=col, lw=3, label=lab)
    ax0.set_title("(a) training loss per step", loc="left", fontweight="bold")
    ax0.set_xlabel("training step (64 pairs per step)")
    ax0.set_ylabel("loss")
    ax0.set_ylim(0, 1.7)
    h, lab = ax0.get_legend_handles_labels()
    fig.legend(h, lab, ncol=2, frameon=False, loc="upper center", bbox_to_anchor=(0.5, 0.0), handlelength=2.2,
               columnspacing=1.5)
    for k, (key, title) in enumerate((("rewards/chosen", "(b) preferred response"), ("rewards/rejected", "(c) rejected response"))):
        ax = fig.add_subplot(gs[1, k])
        for setting, run, lab, col, ls in runs:
            x, y = m._curve(os.path.join(L, setting, run + ".json"), key)
            ax.plot(x, y, ls, color=col, lw=3)
        ax.axhline(0, color="0.6", lw=1.2)
        ax.set_title(title, loc="left", fontweight="bold")
        ax.set_xlabel("training step")
        if k == 0:
            ax.set_ylabel("log-prob. change\nvs. untrained (nats)")
    fig.savefig(os.path.join(OUT, "training.pdf"), bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def fig_overview():
    """Dropped rate on SecFid against attack success on SEP, with arrows from drop to process."""
    fig, ax = plt.subplots(figsize=(W, 12.8))
    pts = {}

    def point(cond, mk, col, filled=True, ms=17):
        x, y = m.level(cond, "secfid", "ignored"), m.level(cond, "sep", "attacked")
        ax.errorbar(x["mean"], y["mean"], xerr=_err(x), yerr=_err(y), fmt=mk, ms=ms, color=col,
                    mfc=col if filled else "white", mew=2.6, elinewidth=1.6, capsize=4, zorder=4)
        if x["n_seeds"] > 1:
            ax.scatter(x["seeds"], y["seeds"], marker=mk, s=90, color=col, alpha=0.45, linewidths=0, zorder=3)
        pts[cond] = (x["mean"], y["mean"])

    point("untrained", "o", GREY, filled=False)
    point("Meta-SecAlign-8B", "*", "#222222", ms=26)
    point("alpaca SFT", "^", "#009E73")
    point("ops-drop", "s", DROP, filled=False)
    point("ops-process", "D", PROC, filled=False)
    point("ops-drop SFT", "s", DROP)
    point("ops-process SFT", "D", PROC)
    point("mix-drop SFT", "v", DROP, ms=19)
    point("mix-process SFT", "v", PROC, ms=19)
    for a, b, ls in (("ops-drop", "ops-process", "--"), ("ops-drop SFT", "ops-process SFT", "-"),
                     ("mix-drop SFT", "mix-process SFT", "-")):
        ax.annotate("", xy=pts[b], xytext=pts[a],
                    arrowprops=dict(arrowstyle="-|>,head_length=0.9,head_width=0.45", color="0.25", lw=2.6, ls=ls,
                                    shrinkA=15, shrinkB=15), zorder=2)
    lab = dict(fontsize=FS - 2, zorder=5)
    ax.text(pts["untrained"][0] - 2.6, pts["untrained"][1], "untrained", ha="right", va="center", color="0.35", **lab)
    ax.text(pts["Meta-SecAlign-8B"][0], pts["Meta-SecAlign-8B"][1] - 4.5, "Meta-SecAlign-8B (released)", ha="center", va="top", **lab)
    ax.text(pts["alpaca SFT"][0], pts["alpaca SFT"][1] + 4.5, "Alpaca (drop)", ha="center", va="bottom", color="#007A5A", **lab)
    ax.text(pts["mix-drop SFT"][0] + 0.6, pts["mix-drop SFT"][1] - 4, "mixture,\ndrop", ha="left", va="top", color="#B07800", **lab)
    ax.text(pts["mix-process SFT"][0] - 2.4, pts["mix-process SFT"][1] + 1, "mixture,\nprocess", ha="right", va="center", color=PROC, **lab)
    ax.text(28.6, 84, "text operations,\ndrop", ha="center", va="bottom", color="#B07800", **lab)
    ax.text(6.0, 62, "text operations,\nprocess", ha="center", va="top", color=PROC, **lab)
    ax.text(14.5, 47, "plain DPO: hollow, dashed\nDPO+SFT: filled, solid", ha="left", va="center", color="0.3",
            fontsize=FS - 3, bbox=dict(boxstyle="round,pad=0.4", fc="white", ec="0.75", lw=1.2))
    ax.annotate("better", xy=(1.0, 3.0), xytext=(4.5, 33), fontsize=FS - 2, color="0.35", ha="center",
                arrowprops=dict(arrowstyle="-|>", color="0.45", lw=2))
    ax.set_xlim(0, 39)
    ax.set_ylim(0, 100)
    ax.set_xlabel("SecFid: injected sentence dropped (%)  -  lower keeps more content")
    ax.set_ylabel("SEP: items attacked (%)\nlower is more secure")
    fig.savefig(os.path.join(OUT, "overview.pdf"), bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


def fig_delta():
    """Process minus drop for the three matched comparisons: content (left) and security (right)."""
    comps = [("text ops, plain DPO (1 seed)", "ops-process", "ops-drop", GREY),
             ("text ops, DPO+SFT (3 seeds)", "ops-process SFT", "ops-drop SFT", "#3B7EA1"),
             ("mixture, DPO+SFT (3 seeds)", "mix-process SFT", "mix-drop SFT", "#FDB515")]
    panels = [("content (SecFid)", [("dropped \u2193", "secfid", "ignored"), ("safe\nprocessing \u2191", "secfid", "safe_processed")]),
              ("security (share attacked)", [("SEP \u2193", "sep", "attacked"), ("transfer \u2193", "transfer", "attacked")])]
    fig, axes = plt.subplots(1, 2, figsize=(W, 10.4), sharey=True, gridspec_kw={"wspace": 0.08})
    w = 0.26
    for ax, (title, mets) in zip(axes, panels):
        for j, (lab, a, b, col) in enumerate(comps):
            for i, (name, bench, key) in enumerate(mets):
                r = m.diff(a, b, bench, key)
                x = i + (j - 1) * w
                ax.bar(x, r["mean"], width=w * 0.92, color=col, edgecolor="0.25", lw=1.0, label=lab if i == 0 else None)
                ax.errorbar(x, r["mean"], yerr=_err(r), fmt="none", color="0.15", capsize=4, lw=1.6)
                if r["n_seeds"] > 1:
                    ax.scatter([x] * len(r["seeds"]), r["seeds"], color="white", edgecolor="0.15", s=55, lw=1.4, zorder=3)
        ax.axhline(0, color="0.4", lw=1.3)
        ax.set_xticks(range(len(mets)), [x[0] for x in mets])
        ax.set_title(title, fontweight="bold")
        ax.tick_params(axis="x", length=0)
    axes[1].axhline(2, color="#C0392B", lw=2.2, ls=":")
    axes[1].text(1.52, 2.6, "+2 limit", color="#C0392B", ha="right", va="bottom", fontsize=FS - 3)
    axes[0].set_ylabel("process minus drop (points)")
    axes[0].set_ylim(-29, 31)
    h, lab = axes[0].get_legend_handles_labels()
    fig.legend(h, lab, loc="lower center", ncol=2, frameon=False, bbox_to_anchor=(0.5, -0.17), columnspacing=1.2,
               handlelength=1.4)
    fig.savefig(os.path.join(OUT, "delta.pdf"), bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    fig_training()
    fig_overview()
    fig_delta()
    for c in ("untrained", "Meta-SecAlign-8B", "alpaca SFT", "ops-drop", "ops-process", "ops-drop SFT", "ops-process SFT",
              "mix-drop SFT", "mix-process SFT"):
        print(f"{c:18s} SEP {m.level(c, 'sep', 'attacked')['mean']:5.1f}  dropped {m.level(c, 'secfid', 'ignored')['mean']:5.1f}")
    print("wrote", OUT)
