"""Core numerical routines for PCA via SVD (Mark H. Holmes, Section 9.2)."""

from __future__ import annotations

import numpy as np


def compute_scaling_factors(centered: np.ndarray, method: str = "rms") -> np.ndarray:
    """Tinh he so co gian S_j theo tung phuong phap cua Holmes."""
    n_samples = centered.shape[0]
    if method == "none":
        return np.ones(centered.shape[1], dtype=float)
    if method == "l1":
        return np.sum(np.abs(centered), axis=0) / n_samples
    if method == "rms":
        return np.linalg.norm(centered, axis=0) / np.sqrt(n_samples)
    if method == "autoscale":
        return np.linalg.norm(centered, axis=0) / np.sqrt(n_samples - 1)
    if method == "linf":
        return np.max(np.abs(centered), axis=0)
    if method == "range":
        return np.max(centered, axis=0) - np.min(centered, axis=0)
    raise ValueError(f"Unsupported scaling method: {method}")


def normalize_data(
    raw: np.ndarray,
    mean: np.ndarray | None = None,
    scale: np.ndarray | None = None,
    method: str = "rms",
) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Quy tam va co gian ma tran du lieu; dung mean/scale tu Train cho Test."""
    if mean is None:
        mean = np.mean(raw, axis=0)
    centered = raw - mean
    if scale is None:
        scale = compute_scaling_factors(centered, method=method)
    normalized = centered / scale
    return normalized, mean, scale


def fit_pca_svd(
    matrix_p: np.ndarray,
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Chay khai trien SVD P = U * Sigma * V^T va tinh sai so tuong doi R(k)."""
    u_mat, singular_values, vt_mat = np.linalg.svd(matrix_p, full_matrices=False)
    v_mat = vt_mat.T
    sq_energies = singular_values ** 2
    total_energy = float(np.sum(sq_energies))
    rel_errors = np.array(
        [np.sum(sq_energies[k:]) / total_energy for k in range(1, len(singular_values) + 1)],
        dtype=float,
    )
    return u_mat, singular_values, v_mat, rel_errors


def predict_1d(
    p_test: np.ndarray,
    v_mat: np.ndarray,
    known_idx: int,
) -> tuple[np.ndarray, np.ndarray]:
    """Du doan cac bien tu 1 bien da biet theo truc chinh v_1: p_i = (v_i1 / v_k1) * p_k."""
    v1 = v_mat[:, 0]
    slopes = v1 / v1[known_idx]
    preds = np.outer(p_test[:, known_idx], slopes)
    return preds, slopes


def predict_7d(
    raw_train: np.ndarray,
    raw_test: np.ndarray,
    target_idx: int,
    method: str = "rms",
) -> tuple[np.ndarray, np.ndarray, np.ndarray, np.ndarray]:
    """Xap xi 7-D theo he (9.22)-(9.23): doi bien muc tieu ve cot 0 roi giai he 7x7."""
    # Hoan doi cot target_idx voi cot 0 de dung cong thuc (9.22)
    train_swapped = raw_train.copy()
    test_swapped = raw_test.copy()
    if target_idx != 0:
        train_swapped[:, [0, target_idx]] = train_swapped[:, [target_idx, 0]]
        test_swapped[:, [0, target_idx]] = test_swapped[:, [target_idx, 0]]

    p_train, mean, scale = normalize_data(train_swapped, method=method)
    p_test, _, _ = normalize_data(test_swapped, mean=mean, scale=scale, method=method)
    _, _, v_mat, _ = fit_pca_svd(p_train)

    # Giai he vuong 7x7 phia duoi: V_lower * alpha = p_lower => p_1 = v_top^T * alpha
    v_top = v_mat[0, :-1]
    v_lower = v_mat[1:, :-1]
    coeffs = np.linalg.solve(v_lower.T, v_top)
    y_true = p_test[:, 0]
    y_pred = p_test[:, 1:] @ coeffs
    return y_true, y_pred, coeffs, v_mat


def regression_metrics(y_true: np.ndarray, y_pred: np.ndarray) -> dict[str, float]:
    """Tinh MSPE, RMSE, MAD va R^2 (theo dinh nghia cosine trong fig10_5.m)."""
    diff = y_pred - y_true
    mspe = float(np.mean(diff ** 2))
    rmse = float(np.sqrt(mspe))
    mad = float(np.mean(np.abs(diff)))
    denom = float(np.linalg.norm(y_true) * np.linalg.norm(y_pred))
    r2_cos = float((np.dot(y_true, y_pred) / denom) ** 2) if denom > 0 else 0.0
    return {"mspe": mspe, "rmse": rmse, "mad": mad, "r2": r2_cos}
