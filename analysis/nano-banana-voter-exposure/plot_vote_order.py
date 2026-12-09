"""Plot vote-order group means relative to the pairs' own average v3 share.

Pass an anonymous CSV with columns user, pair, n (one-based vote number), and
y (1 for v3, 0 for v2.1). Requires numpy, pandas, and matplotlib.
"""
import argparse
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.ticker import MaxNLocator


def summarize(votes):
    voter, browsers = pd.factorize(votes["user"])
    pair, pairs = pd.factorize(votes["pair"])
    wins = votes["y"].to_numpy()
    order = votes["n"].to_numpy()
    if not np.isin(wins, [0, 1]).all() or not np.logical_and(order >= 1, order <= 60).all():
        raise ValueError("Expected binary choices and vote numbers from 1 through 60")
    pair_counts = np.bincount(pair)
    means = np.bincount(pair, weights=wins) / pair_counts
    residual = wins - means[pair]
    estimates = []
    for start, stop in [(1, 1), (2, 5), (6, 10), (11, 20), (21, 40), (41, 60)]:
        member = (order >= start) & (order <= stop)
        n = member.sum()
        delta = residual[member].mean()
        # Account for estimating the pair-wide baseline from these same voters.
        bin_fraction = np.bincount(pair[member], minlength=len(pairs)) / pair_counts
        influence = (member * (residual - delta) - bin_fraction[pair] * residual) / n
        by_browser = np.bincount(voter, weights=influence)
        se = np.sqrt(np.sum(by_browser**2) * len(browsers) / (len(browsers) - 1))
        label = str(start) if start == stop else f"{start}–{stop}"
        estimates.append((label, n, delta * 100, 1.96 * se * 100))
    return pd.DataFrame(estimates, columns=["vote_numbers", "votes", "change_pp", "half_ci95_pp"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("votes", type=Path)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parents[2]
                        / "content/blog/nano-banana-voter-exposure/v3-share-by-vote-number.png")
    args = parser.parse_args()
    votes = pd.read_csv(args.votes, usecols=["user", "pair", "n", "y"], dtype={"pair": str})
    summary = summarize(votes)
    fig, ax = plt.subplots(figsize=(7.2, 4.3), layout="constrained")
    teal = "#126b71"
    ax.set_axisbelow(True)
    ax.grid(axis="y", color="#dde5e5", lw=.65)
    ax.axhline(0, color="#7a8589", lw=1, linestyle="--")
    ax.errorbar(np.arange(len(summary)), summary.change_pp, yerr=summary.half_ci95_pp,
                fmt="o", ms=7, color=teal, ecolor=teal, capsize=4, lw=1.5)
    ax.set_xticks(np.arange(len(summary)), summary.vote_numbers)
    ax.set_xlim(-.45, len(summary)-.55)
    ax.yaxis.set_major_locator(MaxNLocator(nbins=6, integer=True))
    ax.set_title("V3 preference by vote number", loc="left", fontsize=19, weight="bold", pad=15)
    ax.set_ylabel("Points above or below the pair average", fontsize=12)
    ax.set_xlabel("Vote number within voter", fontsize=12, labelpad=8)
    ax.tick_params(labelsize=11, length=0, pad=6)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.spines["bottom"].set_color("#afbbbb")
    fig.savefig(args.output, dpi=200, facecolor="white")
    print(summary.to_string(index=False))


if __name__ == "__main__":
    main()
