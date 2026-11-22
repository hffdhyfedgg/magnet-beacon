#!/usr/bin/env python3
"""Визуализация полёта: истинная / дипольная / CatBoost траектории."""

import argparse

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from catboost import CatBoostRegressor


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--model", default="ml_proto/results/sigma1nT/model.cbm")
    ap.add_argument("--data", default="ml_proto/data/test.npz")
    ap.add_argument("--out", default="ml_proto/results/sigma1nT/flight.png")
    ap.add_argument("--seg", type=int, default=None, help="индекс сегмента (0..n-1)")
    args = ap.parse_args()

    model = CatBoostRegressor()
    model.load_model(args.model)

    with np.load(args.data, allow_pickle=False) as f:
        data = {k: f[k] for k in f.files}

    X = data["X"]
    p_dip = data["p_dip"]
    p_true = data["p_true"]
    r_dip = np.linalg.norm(p_dip, axis=1)
    delta = model.predict(X)
    p_ml = p_dip + r_dip[:, None] * delta

    err_dip = np.linalg.norm(p_dip - p_true, axis=1)
    err_ml = np.linalg.norm(p_ml - p_true, axis=1)

    def rms(a):
        return float(np.sqrt(np.mean(a**2))) if a.size else float("nan")

    print(
        f"RMS  диполь={rms(err_dip):.4f} м  CatBoost={rms(err_ml):.4f} м  "
        f"улучшение={rms(err_dip) / rms(err_ml):.1f}x"
    )

    if args.seg is not None:
        p_true, p_dip, p_ml = p_true[args.seg], p_dip[args.seg], p_ml[args.seg]

    fig = plt.figure(figsize=(9, 7))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot(p_true[:, 0], p_true[:, 1], p_true[:, 2], "k-", lw=2, label="Истинная")
    ax.plot(p_dip[:, 0], p_dip[:, 1], p_dip[:, 2], "r--", lw=1.5, label="Дипольное")
    ax.plot(p_ml[:, 0], p_ml[:, 1], p_ml[:, 2], "g-", lw=1.5, label="CatBoost")
    ax.scatter([0], [0], [0], c="black", s=120, marker="*", zorder=10, label="Маяк")
    ax.set_xlabel("X, м")
    ax.set_ylabel("Y, м")
    ax.set_zlabel("Z, м")
    ax.set_title("Траектория: диполь vs CatBoost")
    ax.legend()
    fig.tight_layout()
    fig.savefig(args.out, dpi=130)
    print(f"Сохранено: {args.out}")


if __name__ == "__main__":
    main()
