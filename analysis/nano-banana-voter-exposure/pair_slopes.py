"""Estimate image-specific slopes from an anonymized ballot CSV.

Usage: python pair_slopes.py ballots.csv > pair-slopes.csv
Columns: user (browser key), pair, n (within-browser vote ordinal, starting at 1),
y (1 if v3 was chosen), side (1 if v3 was shown as A).
"""
import argparse
import sys

import numpy as np
import pandas as pd
from scipy.stats import t


def estimate(votes):
    users, user_ids = pd.factorize(votes["user"])
    pairs, pair_ids = pd.factorize(votes["pair"], sort=True)
    pair_count = len(pair_ids)
    user_count = len(user_ids)
    n = len(votes)
    if votes.duplicated(["user", "pair"]).any():
        raise ValueError("Expected one vote per browser and image pair")

    # The pair intercepts use a reference level; each pair has its own slope.
    pair_indicators = np.eye(pair_count)[pairs]
    design = np.column_stack([
        pair_indicators[:, 1:],
        pair_indicators * ((votes["n"].to_numpy() - 1) / 10)[:, None],
        votes["side"],
    ])
    y = votes["y"].to_numpy(dtype=float, copy=True)

    # Absorb the browser intercepts before estimating slopes.
    counts = np.bincount(users)
    for column in design.T:
        column -= (np.bincount(users, weights=column) / counts)[users]
    y -= (np.bincount(users, weights=y) / counts)[users]

    crossprod = design.T @ design
    beta = np.linalg.solve(crossprod, design.T @ y)
    resid = y - design @ beta
    scores = np.column_stack([
        np.bincount(users, weights=column * resid) for column in design.T
    ])
    # Browser-clustered sandwich. Browser fixed effects are nested in clusters.
    influence = np.linalg.solve(crossprod, scores.T)
    adjustment = (user_count / (user_count - 1)) * ((n - 1) / (n - design.shape[1] - 1))
    se = np.sqrt(adjustment * np.sum(influence ** 2, axis=1))
    crit = t.ppf(0.975, user_count - 1)
    slopes = slice(pair_count - 1, 2 * pair_count - 1)
    gain = beta[slopes] * 100
    margin = crit * se[slopes] * 100
    return pd.DataFrame({
        "pair": pair_ids,
        "points_per_ten_votes": gain,
        "ci_low": gain - margin,
        "ci_high": gain + margin,
    }).sort_values("points_per_ten_votes", ascending=False)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ballots")
    args = parser.parse_args()
    votes = pd.read_csv(args.ballots, dtype={"pair": str})
    estimate(votes).to_csv(sys.stdout, index=False)
