"""Generate 300-DPI figures for Crime Data 1-D, 7-D and scaling experiments."""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from pca_core import fit_pca_svd, normalize_data, predict_1d, predict_7d
from run_experiments import load_crime_data

FIG_DIR = Path(__file__).resolve().parent.parent / "drafts" / "figures"
RED, BLUE, GREEN = "#CE1628", "#0B5394", "#15803D"

plt.rcParams.update({
    "font.sans-serif": "DejaVu Sans",
    "axes.edgecolor": "#475569",
    "axes.linewidth": 0.9,
    "grid.color": "#CBD5E1",
    "grid.linestyle": "--",
    "grid.alpha": 0.7,
})


def plot_crime_1d(p_test: np.ndarray, v_mat: np.ndarray) -> None:
    """Ve hinh 4: du doan 1-D tu Murder cho 4 bien dai dien tren tap Test."""
    _, slopes = predict_1d(p_test, v_mat, known_idx=1)
    targets = [(7, "Vehicle Theft"), (4, "Assault"), (3, "Robbery"), (0, "Population")]

    fig, axes = plt.subplots(2, 2, figsize=(8.2, 6.8), dpi=300)
    x_test = p_test[:, 1]
    x_line = np.array([x_test.min(), x_test.max()])

    for ax, (idx, label) in zip(axes.flat, targets):
        y_test = p_test[:, idx]
        ax.plot(x_line, slopes[idx] * x_line, color=RED, lw=1.8, label="Đường 1-D PCA")
        ax.scatter(x_test, y_test, s=36, facecolors="none", edgecolors=BLUE, lw=1.6, label="Test thực tế")
        ax.set_xlabel("Murder (chuẩn hóa)")
        ax.set_ylabel(f"{label} (chuẩn hóa)")
        ax.grid(True)
        ax.set_box_aspect(1)

    fig.suptitle("Thí nghiệm 1-D: Dùng Murder dự đoán trên tập Test (n=52)", fontsize=11.5, fontweight="bold")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig4_crime_1d.png", dpi=300)
    plt.close(fig)


def plot_crime_7d(raw_train: np.ndarray, raw_test: np.ndarray) -> None:
    """Ve hinh 5: du doan 7-D cho Vehicle Theft va Murder tren tap Test (doi chieu Fig 9.5)."""
    fig, axes = plt.subplots(1, 2, figsize=(9.2, 4.3), dpi=300)
    configs = [(7, "Vehicle Theft", (-1.0, 3.0), (-1.0, 3.0)), (1, "Murder", (-1.0, 3.0), (-15.0, 52.0))]

    for ax, (idx, label, xlim, ylim) in zip(axes, configs):
        y_true, y_pred, _, _ = predict_7d(raw_train, raw_test, target_idx=idx, method="rms")
        ax.scatter(y_true, y_pred, s=38, facecolors="none", edgecolors=BLUE, lw=1.6)
        ax.plot([xlim[0], xlim[1]], [xlim[0], xlim[1]], color=RED, lw=1.8, label="$y = x$ (khớp hoàn hảo)")
        ax.set_xlim(xlim)
        ax.set_ylim(ylim)
        ax.set_xlabel("Giá trị thực tế (chuẩn hóa)")
        ax.set_ylabel("Giá trị dự đoán 7-D")
        ax.set_title(label, fontsize=11, fontweight="bold")
        ax.set_box_aspect(1)
        ax.grid(True)
        ax.legend(loc="upper left", fontsize=8.5)

    fig.suptitle("Thí nghiệm 7-D: Dự đoán từ 7 biến còn lại trên tập Test", fontsize=11.5, fontweight="bold")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig5_crime_7d.png", dpi=300)
    plt.close(fig)


def plot_scaling_comparison(raw_train: np.ndarray) -> None:
    """Ve hinh 6: so sanh ty le phuong sai giu lai theo 3 kieu co gian."""
    methods = [("none", "Không Scaling"), ("rms", "RMS / Autoscaling"), ("linf", "Chuẩn $L_\\infty$")]
    ks = np.arange(1, 9)
    width = 0.26

    fig, ax = plt.subplots(figsize=(8.6, 4.2), dpi=300)
    for offset, (method, label), color in zip([-width, 0.0, width], methods, [RED, BLUE, GREEN]):
        p_mat, _, _ = normalize_data(raw_train, method=method)
        _, sigmas, _, _ = fit_pca_svd(p_mat)
        ratios = (sigmas ** 2) / np.sum(sigmas ** 2) * 100.0
        ax.bar(ks + offset, ratios, width=width, label=label, color=color, alpha=0.88)

    ax.set_xticks(ks)
    ax.set_xlabel("Thành phần chính $k$", fontweight="bold")
    ax.set_ylabel("Tỷ lệ phương sai đóng góp (%)", fontweight="bold")
    ax.set_title("Tác động của Scaling lên phân bố phương sai Crime Data", fontsize=11, fontweight="bold")
    ax.grid(True, axis="y")
    ax.legend(loc="upper right")
    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig6_scaling_comparison.png", dpi=300)
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    raw_all = load_crime_data()
    raw_train = raw_all[0:104:2, :]
    raw_test = raw_all[1:104:2, :]
    p_train, mean, scale = normalize_data(raw_train, method="rms")
    p_test, _, _ = normalize_data(raw_test, mean=mean, scale=scale, method="rms")
    _, _, v_mat, _ = fit_pca_svd(p_train)

    plot_crime_1d(p_test, v_mat)
    plot_crime_7d(raw_train, raw_test)
    plot_scaling_comparison(raw_train)
    print(f"Generated crime figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
