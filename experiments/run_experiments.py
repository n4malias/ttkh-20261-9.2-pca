"""Run Holmes Section 9.2 PCA experiments on Word Length and Crime Data."""

from __future__ import annotations

import json
from pathlib import Path
import numpy as np

from pca_core import (
    fit_pca_svd,
    normalize_data,
    predict_1d,
    predict_7d,
    regression_metrics,
)

BASE_DIR = Path(__file__).resolve().parent
DATA_FILE = BASE_DIR / "data" / "crime_data_2009.txt"
OUT_DIR = BASE_DIR / "outputs"

CRIME_COLUMNS = [
    "Population",
    "Murder",
    "Rape",
    "Robbery",
    "Assault",
    "Burglary",
    "Larceny",
    "Vehicle Theft",
]

# Du lieu Word Length (Bang 9.1, Holmes tr. 398)
WORD_LENGTH_DATA = [
    ("bag", 223), ("across", 117), ("if", 101), ("insane", 40), ("by", 217),
    ("detective", 41), ("relief", 153), ("slope", 87), ("scoundrel", 4), ("look", 212),
    ("neither", 51), ("pretentious", 70), ("solid", 259), ("gone", 90), ("fun", 78),
    ("therefore", 13), ("generality", 22), ("month", 57), ("blot", 185), ("infectious", 86),
]


def load_crime_data() -> np.ndarray:
    """Doc du lieu crime_data_2009.txt gom 105 thanh pho va 8 bien."""
    raw_text = DATA_FILE.read_bytes().decode("utf-8")
    lines = [line.strip() for line in raw_text.replace("\r", "\n").splitlines() if line.strip()]
    return np.array([[float(tok) for tok in line.split()] for line in lines], dtype=float)


def run_word_length() -> dict:
    """Thuc nghiem vi du mo dau Word Length 9.2.1 (n=20, m=2)."""
    raw = np.array([[len(w), cnt] for w, cnt in WORD_LENGTH_DATA], dtype=float)
    p_mat, mean, scale = normalize_data(raw, method="linf")
    _, sigmas, v_mat, rel_errors = fit_pca_svd(p_mat)

    # Dam bao chieu v_1 co thanh phan thu nhat duong cho de doc he so goc
    if v_mat[0, 0] < 0:
        v_mat[:, 0] = -v_mat[:, 0]
    alpha_norm = float(v_mat[1, 0] / v_mat[0, 0])
    slope_orig = float(alpha_norm * (scale[1] / scale[0]))

    # Tinh hai duong OLS de so sanh tinh bat doi xung
    x_c = raw[:, 0] - mean[0]
    y_c = raw[:, 1] - mean[1]
    ols_w_on_l = float(np.dot(x_c, y_c) / np.dot(x_c, x_c))
    ols_l_on_w_inv = float(np.dot(y_c, y_c) / np.dot(x_c, y_c))

    return {
        "n_samples": int(raw.shape[0]),
        "mean": mean.tolist(),
        "linf_scale": scale.tolist(),
        "sigmas": sigmas.tolist(),
        "v_matrix": v_mat.tolist(),
        "alpha_normalized": alpha_norm,
        "slope_original": slope_orig,
        "ols_slope_w_on_l": ols_w_on_l,
        "ols_slope_from_l_on_w": ols_l_on_w_inv,
        "r1": float(rel_errors[0]),
    }


def run_crime_experiments() -> dict:
    """Chay bo thuc nghiem Crime Data 9.2.4 (Train/Test 52/52 xen ke nhu Holmes)."""
    raw_all = load_crime_data()
    # Tach xen ke hang le -> Train (52), hang chan -> Test (52) giong fig10_5.m
    raw_train = raw_all[0:104:2, :]
    raw_test = raw_all[1:104:2, :]

    p_train, mean, scale = normalize_data(raw_train, method="rms")
    p_test, _, _ = normalize_data(raw_test, mean=mean, scale=scale, method="rms")
    _, sigmas, v_mat, rel_errors = fit_pca_svd(p_train)

    # Thong ke mo ta tap Train
    summary_stats = []
    for idx, name in enumerate(CRIME_COLUMNS):
        col = raw_train[:, idx]
        summary_stats.append({
            "feature": name,
            "mean": float(mean[idx]),
            "rms_scale": float(scale[idx]),
            "min": float(np.min(col)),
            "max": float(np.max(col)),
        })

    # Thi nghiem 1-D: dung Murder (cot 1) du doan 7 bien con lai
    preds_1d, slopes_1d = predict_1d(p_test, v_mat, known_idx=1)
    metrics_1d = {}
    for idx, name in enumerate(CRIME_COLUMNS):
        if idx == 1:
            continue
        m = regression_metrics(p_test[:, idx], preds_1d[:, idx])
        m["slope_ai"] = float(slopes_1d[idx])
        metrics_1d[name] = m

    # Thi nghiem 7-D: du doan Vehicle Theft (cot 7) va Murder (cot 1)
    exp_7d = {}
    for idx, key in [(7, "Vehicle Theft"), (1, "Murder")]:
        y_true, y_pred, coeffs, _ = predict_7d(raw_train, raw_test, target_idx=idx, method="rms")
        exp_7d[key] = {
            "metrics": regression_metrics(y_true, y_pred),
            "coeffs": coeffs.tolist(),
        }

    # Thi nghiem 3: so sanh do nhay Scaling (none vs rms vs linf)
    scaling_cmp = {}
    for method in ["none", "rms", "linf"]:
        p_s, _, _ = normalize_data(raw_train, method=method)
        _, sig_s, v_s, rel_s = fit_pca_svd(p_s)
        scaling_cmp[method] = {
            "sigmas": sig_s.tolist(),
            "var_ratio_pc1": float(1.0 - rel_s[0]),
            "r1": float(rel_s[0]),
            "r2": float(rel_s[1]),
            "pop_loading_v1": float(abs(v_s[0, 0])),
        }

    return {
        "n_total": int(raw_all.shape[0]),
        "n_train": int(raw_train.shape[0]),
        "n_test": int(raw_test.shape[0]),
        "summary_stats": summary_stats,
        "sigmas": sigmas.tolist(),
        "sigma_mean_gk": float(np.mean(sigmas)),
        "rel_errors": rel_errors.tolist(),
        "v1": v_mat[:, 0].tolist(),
        "v2": v_mat[:, 1].tolist(),
        "exp_1d_from_murder": metrics_1d,
        "exp_7d": exp_7d,
        "scaling_comparison": scaling_cmp,
    }


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    results = {
        "word_length": run_word_length(),
        "crime_data": run_crime_experiments(),
    }
    out_path = OUT_DIR / "results.json"
    out_path.write_text(json.dumps(results, indent=2), encoding="utf-8")

    wl = results["word_length"]
    cr = results["crime_data"]
    print(f"[Word Length] sigma1={wl['sigmas'][0]:.4f}, sigma2={wl['sigmas'][1]:.4f}, alpha={wl['alpha_normalized']:.4f}")
    print(f"[Crime Data] n_total={cr['n_total']}, train={cr['n_train']}, test={cr['n_test']}")
    print(f"[Crime SVD] sigmas={[round(s, 4) for s in cr['sigmas']]}, mean_sigma={cr['sigma_mean_gk']:.4f}")
    print(f"[Crime R(k)] R(1)={cr['rel_errors'][0]:.4f}, R(2)={cr['rel_errors'][1]:.4f}")
    print(f"[1D Assault] R2={cr['exp_1d_from_murder']['Assault']['r2']:.3f}, [1D Vehicle] R2={cr['exp_1d_from_murder']['Vehicle Theft']['r2']:.3f}")
    print(f"[7D Vehicle] R2={cr['exp_7d']['Vehicle Theft']['metrics']['r2']:.3f}, [7D Murder] R2={cr['exp_7d']['Murder']['metrics']['r2']:.3f}")
    print(f"Saved results to {out_path}")


if __name__ == "__main__":
    main()
