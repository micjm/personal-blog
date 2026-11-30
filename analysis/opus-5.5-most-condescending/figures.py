# /// script
# dependencies = ["matplotlib>=3.8,<4"]
# ///
"""Rebuild the figures with uv run analysis/opus-5.5-most-condescending/figures.py.

condescension-elo.json: Bradley-Terry Elo from Jev's forced choice ("which final message is more
condescending?") on 3,006 battles, each asked in both orders; 95% intervals from a 1,000-resample
account bootstrap. confidence-elo.json: the same, asking which final message sounds more confident.
board-elo.json: leaderboard Elo refit on the 2026-11-26 snapshot (3,116 votes).
"""
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
OUT = HERE.parents[1] / "content/blog/opus-5.5-most-condescending"

# Models enabled with weight > 0 in the production pool on 2026-11-30, with their labs.
LAB = {"Claude Fable 5.2": "Anthropic", "Claude Opus 5.5": "Anthropic", "GPT-6.2 Astra": "OpenAI", "GPT-6.2 Sol": "OpenAI",
       "Gemini Carbon": "Google", "Gemini 4 Neon": "Google", "Grok 4.7": "xAI", "Kimi K3.1 Pro": "Moonshot",
       "Qwen 4 Max": "Alibaba", "Muse Wonder": "Meta", "DeepSeek V4.1 Flash 1017": "DeepSeek", "MiMo-V2.6 Flash": "Xiaomi"}
LABS = ["Anthropic", "OpenAI", "Google", "xAI", "Moonshot", "Alibaba", "Meta", "DeepSeek", "Xiaomi"]
COLOR = dict(zip(LABS, ["#2a78d6", "#eb6834", "#1baf7a", "#eda100", "#e87ba4", "#008300", "#6250d6", "#e34948", "#8a8984"]))
# Three-way rubric (reply_1 / reply_2 / neither) on the 515 Opus 5.5 battles: neither, picked a side.
NEITHER, PICKED = 491, 24

SURF, INK, INK2, GRID, AXIS, BLUE, GRAY = "#fcfcfb", "#0b0b0b", "#52514e", "#e7e6e2", "#b9b8b2", "#2a78d6", "#c9c8c2"
plt.rcParams.update({"font.family": ["Helvetica Neue", "Helvetica", "Arial", "DejaVu Sans"], "font.size": 11, "svg.fonttype": "none"})

cond = {r["model"]: r for r in json.loads((HERE / "condescension-elo.json").read_text())["raw"]}
board = {m: v["elo"] for m, v in json.loads((HERE / "board-elo.json").read_text())["ratings"].items()}
short = lambda m: m.replace(" 1017", "")


def save(fig, name):
    for ext in ("png", "svg"):
        fig.savefig(OUT / f"{name}.{ext}", facecolor=SURF, dpi=200)
    plt.close(fig)


def elo_chart():
    rows = sorted((cond[m] for m in LAB), key=lambda r: r["elo"])
    fig, ax = plt.subplots(figsize=(8.5, 6.4))
    fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
    for x in range(900, 1101, 25):
        ax.axvline(x, color=GRID, lw=1, zorder=0)
    ax.axvline(1000, color=AXIS, lw=1.2, zorder=0)
    for y, r in enumerate(rows):
        ax.plot([r["lo95"], r["hi95"]], [y, y], color=BLUE, lw=2.2, solid_capstyle="round", zorder=2)
        ax.scatter([r["elo"]], [y], s=80, color=BLUE, edgecolor=SURF, linewidth=2, zorder=4)
    ax.set_yticks(range(len(rows)), [short(r["model"]) for r in rows], color=INK, fontsize=11.5)
    ax.set_xlim(900, 1100); ax.set_ylim(-0.7, len(rows) - 0.3)
    ax.tick_params(axis="x", colors=INK2, labelsize=10, length=0); ax.tick_params(axis="y", length=0, pad=8)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlabel("← less condescending · more condescending →", color=INK2, fontsize=10.5, labelpad=10)
    fig.text(0.015, 0.955, "Condescension Elo", fontsize=17, color=INK, fontweight="bold", ha="left")
    plt.subplots_adjust(left=0.24, right=0.96, top=0.88, bottom=0.11)
    save(fig, "condescension-elo")


def scatter():
    fig, ax = plt.subplots(figsize=(9, 7))
    fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.grid(True, color=GRID, lw=1); ax.set_axisbelow(True)
    ax.axhline(1000, color=AXIS, lw=1.1, zorder=1); ax.axvline(1000, color=AXIS, lw=1.1, zorder=1)
    for m, lab in LAB.items():
        ax.scatter([board[m]], [cond[m]["elo"]], s=110, color=COLOR[lab], edgecolor=SURF, linewidth=2, zorder=3)
    nudge = {"GPT-6.2 Astra": (-9, -4, "right"), "Gemini 4 Neon": (7, 7, "left"), "Qwen 4 Max": (9, -12, "left"),
             "DeepSeek V4.1 Flash 1017": (9, -12, "left"), "MiMo-V2.6 Flash": (9, 4, "left"), "Kimi K3.1 Pro": (9, 4, "left")}
    for m in LAB:
        dx, dy, ha = nudge.get(m, (9, -4, "left"))
        ax.annotate(short(m), (board[m], cond[m]["elo"]), xytext=(dx, dy), textcoords="offset points", fontsize=10, color=INK2, ha=ha, zorder=4)
    ax.set_xlim(920, 1100); ax.set_ylim(900, 1100)
    ax.tick_params(colors=INK2, labelsize=10, length=0)
    ax.set_xlabel("Leaderboard Elo", color=INK2, fontsize=10.5, labelpad=8)
    ax.set_ylabel("Condescension Elo  (higher = more condescending)", color=INK2, fontsize=10.5, labelpad=8)
    fig.text(0.02, 0.955, "Condescension Elo vs leaderboard Elo", fontsize=17, color=INK, fontweight="bold", ha="left")
    handles = [Line2D([0], [0], color="none", marker="o", markersize=9, markerfacecolor=COLOR[l], markeredgecolor=SURF, label=l) for l in LABS]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.92), ncol=9, frameon=False, fontsize=9.5,
               labelcolor=INK2, handletextpad=0.1, columnspacing=1.0)
    plt.subplots_adjust(left=0.1, right=0.96, top=0.85, bottom=0.09)
    save(fig, "condescension-vs-leaderboard")


def both_traits():
    conf = {r["model"]: r["elo"] for r in json.loads((HERE / "confidence-elo.json").read_text())["raw"]}
    ce = {m: cond[m]["elo"] for m in LAB}
    c_cond, c_conf = "#2a78d6", "#eb6834"
    fig, ax = plt.subplots(figsize=(9.5, 7))
    fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.grid(True, color=GRID, lw=1); ax.set_axisbelow(True)
    ax.axhline(1000, color=AXIS, lw=1.1, zorder=1)
    xs = [board[m] for m in LAB]
    for m in LAB:
        ax.plot([board[m]] * 2, [ce[m], conf[m]], color=AXIS, lw=1, zorder=2)
    for Y, col, filled in ((ce, c_cond, True), (conf, c_conf, False)):
        ys = [Y[m] for m in LAB]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        ax.plot([925, 1095], [my + b * (925 - mx), my + b * (1095 - mx)], color=col, lw=2, alpha=.55, zorder=2)
        ax.scatter(xs, ys, s=90, color=col if filled else SURF, edgecolor=SURF if filled else col, linewidth=2.2, zorder=3)
    for m in LAB:
        ax.annotate(short(m), (board[m], max(ce[m], conf[m])), xytext=(0, 9), textcoords="offset points",
                    ha="center", fontsize=8.8, color=INK2, zorder=4)
    ax.set_xlim(920, 1100); ax.set_ylim(860, 1150)
    ax.tick_params(colors=INK2, labelsize=10, length=0)
    ax.set_xlabel("Leaderboard Elo", color=INK2, fontsize=10.5, labelpad=8)
    ax.set_ylabel("Jev Elo  (higher = more of the trait)", color=INK2, fontsize=10.5, labelpad=8)
    fig.text(0.02, 0.955, "Condescension and confidence vs leaderboard Elo", fontsize=17, color=INK, fontweight="bold", ha="left")
    handles = [Line2D([0], [0], color=c_cond, lw=2, marker="o", markersize=9, markerfacecolor=c_cond, markeredgecolor=SURF, label="Condescension"),
               Line2D([0], [0], color=c_conf, lw=2, marker="o", markersize=9, markerfacecolor=SURF, markeredgecolor=c_conf,
                      markeredgewidth=2, label="Confidence")]
    fig.legend(handles=handles, loc="upper left", bbox_to_anchor=(0.02, 0.925), ncol=2, frameon=False, fontsize=10.5, labelcolor=INK2)
    plt.subplots_adjust(left=0.1, right=0.97, top=0.85, bottom=0.09)
    save(fig, "condescension-and-confidence")


def pie():
    total = NEITHER + PICKED
    fig, ax = plt.subplots(figsize=(7, 6))
    fig.patch.set_facecolor(SURF); ax.set_facecolor(SURF)
    ax.pie([NEITHER, PICKED], colors=[GRAY, BLUE], startangle=90, counterclock=False, wedgeprops=dict(edgecolor=SURF, linewidth=2))
    ax.annotate(f"Neither\n{NEITHER / total:.0%}", (-0.25, -0.2), ha="center", va="center", fontsize=15, color=INK, fontweight="bold")
    ax.annotate(f"Picked a side  {PICKED / total:.0%}", (-0.15, 0.96), xytext=(-0.45, 1.13), ha="right", va="center", fontsize=12.5,
                color=INK, arrowprops=dict(arrowstyle="-", color=INK2, lw=1))
    ax.set_aspect("equal")
    fig.text(0.03, 0.95, 'When Jev could answer "neither"', fontsize=17, color=INK, fontweight="bold", ha="left")
    plt.subplots_adjust(left=0.05, right=0.95, top=0.86, bottom=0.02)
    save(fig, "neither")


OUT.mkdir(parents=True, exist_ok=True)
elo_chart(); scatter(); both_traits(); pie()
print("wrote", sorted(p.name for p in OUT.iterdir()))
