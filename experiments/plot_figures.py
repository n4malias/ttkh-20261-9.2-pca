"""Generate 300-DPI figures for PCA report (part 1: geometry & scree plots)."""

from __future__ import annotations

from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

from pca_core import fit_pca_svd, normalize_data
from run_experiments import WORD_LENGTH_DATA, load_crime_data

FIG_DIR = Path(__file__).resolve().parent.parent / "drafts" / "figures"
RED, BLUE, GREEN, SLATE = "#CE1628", "#0B5394", "#15803D", "#334155"

plt.rcParams.update({
    "font.sans-serif": "DejaVu Sans",
    "axes.edgecolor": "#475569",
    "axes.linewidth": 0.9,
    "grid.color": "#CBD5E1",
    "grid.linestyle": "--",
    "grid.alpha": 0.7,
})


def plot_ols_vs_pca() -> None:
    """Ve hinh 1: so sanh sai so dung (OLS) va sai so vuong goc (PCA) tren Word Length."""
    raw = np.array([[len(w), cnt] for w, cnt in WORD_LENGTH_DATA], dtype=float)
    p_mat, _, _ = normalize_data(raw, method="linf")
    _, _, v_mat, _ = fit_pca_svd(p_mat)
    if v_mat[0, 0] < 0:
        v_mat[:, 0] = -v_mat[:, 0]

    x, y = p_mat[:, 0], p_mat[:, 1]
    m_ols = float(np.dot(x, y) / np.dot(x, x))
    v1 = v_mat[:, 0]
    m_pca = float(v1[1] / v1[0])

    fig, axes = plt.subplots(1, 2, figsize=(10.5, 4.4), dpi=300)
    xs = np.array([-1.05, 1.05])

    axes[0].scatter(x, y, color=BLUE, s=42, zorder=4)
    axes[0].plot(xs, m_ols * xs, color=RED, lw=2.0, label=f"OLS (y = {m_ols:.2f}x)")
    for xi, yi in zip(x, y):
        axes[0].plot([xi, xi], [yi, m_ols * xi], color=RED, ls="--", lw=0.9, alpha=0.65)
    axes[0].set_title("OLS: Tối thiểu hóa sai số ĐỨNG", fontsize=11, fontweight="bold")
    axes[0].set_xlabel("Độ dài từ (chuẩn hóa $L_\\infty$)")
    axes[0].set_ylabel("Số từ định nghĩa (chuẩn hóa $L_\\infty$)")

    axes[1].scatter(x, y, color=BLUE, s=42, zorder=4)
    axes[1].plot(xs, m_pca * xs, color=GREEN, lw=2.0, label=f"PCA $v_1$ (y = {m_pca:.2f}x)")
    for xi, yi in zip(x, y):
        proj = (xi * v1[0] + yi * v1[1]) * v1
        axes[1].plot([xi, proj[0]], [yi, proj[1]], color=GREEN, ls="--", lw=0.9, alpha=0.65)
    axes[1].quiver(0, 0, v1[0] * 0.65, v1[1] * 0.65, angles="xy", scale_units="xy", scale=1, color="black", lw=1.8, zorder=5)
    axes[1].text(v1[0] * 0.7, v1[1] * 0.7 - 0.12, "$v_1$", fontsize=11, fontweight="bold")
    axes[1].set_title("PCA: Tối thiểu hóa sai số VUÔNG GÓC", fontsize=11, fontweight="bold")
    axes[1].set_xlabel("Độ dài từ (chuẩn hóa $L_\\infty$)")

    for ax in axes:
        ax.set_xlim(-1.1, 1.1)
        ax.set_ylim(-1.1, 1.1)
        ax.set_aspect("equal")
        ax.grid(True)
        ax.legend(loc="upper right", frameon=True)

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig1_ols_vs_pca.png", dpi=300)
    plt.close(fig)


def plot_svd_ellipsoid() -> None:
    """Ve hinh 2: minh hoa hinh hoc 3D -> 2D xoay truc ellipsoid va chieu xuong (v1, v2)."""
    rng = np.random.default_rng(7)
    pts = rng.normal(size=(260, 3)) @ np.diag([2.4, 1.15, 0.28])
    rot, _ = np.linalg.qr(np.array([[1.0, 0.5, -0.4], [-0.4, 1.0, 0.3], [0.5, -0.2, 1.0]]))
    cloud = pts @ rot.T
    cloud -= cloud.mean(axis=0)
    _, sigmas, vt = np.linalg.svd(cloud, full_matrices=False)
    v_mat = vt.T

    fig = plt.figure(figsize=(10.5, 4.4), dpi=300)
    ax1 = fig.add_subplot(1, 2, 1, projection="3d")
    ax1.scatter(cloud[:, 0], cloud[:, 1], cloud[:, 2], s=14, alpha=0.55, color=BLUE)
    for idx, color in enumerate([RED, GREEN, "#D97706"]):
        vec = v_mat[:, idx] * (sigmas[idx] / np.sqrt(len(cloud)) * 2.3)
        ax1.quiver(0, 0, 0, vec[0], vec[1], vec[2], color=color, lw=2.3, label=f"$v_{idx+1}$")
    ax1.set_title("Đám mây 3D & 3 trục chính trực chuẩn", fontsize=10.5, fontweight="bold")
    ax1.set_xlabel("$p_1$")
    ax1.set_ylabel("$p_2$")
    ax1.set_zlabel("$p_3$")
    ax1.legend(loc="upper left", fontsize=8.5)

    ax2 = fig.add_subplot(1, 2, 2)
    z2 = cloud @ v_mat[:, :2]
    ax2.scatter(z2[:, 0], z2[:, 1], s=18, alpha=0.65, color=BLUE)
    ax2.axhline(0, color=SLATE, lw=0.8)
    ax2.axvline(0, color=SLATE, lw=0.8)
    ax2.set_title("Hình chiếu phẳng 2D lên $(v_1, v_2)$", fontsize=10.5, fontweight="bold")
    ax2.set_xlabel("Tọa độ chính $\\alpha_1 = p \\cdot v_1$")
    ax2.set_ylabel("Tọa độ chính $\\alpha_2 = p \\cdot v_2$")
    ax2.set_aspect("equal")
    ax2.grid(True)

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig2_svd_ellipsoid.png", dpi=300)
    plt.close(fig)


def plot_crime_scree_and_error(sigmas: np.ndarray, rel_errors: np.ndarray) -> None:
    """Ve hinh 3: Scree plot sigma_k kem muc Guttman-Kaiser va sai so R(k)."""
    ks = np.arange(1, len(sigmas) + 1)
    sigma_mean = float(np.mean(sigmas))

    fig, axes = plt.subplots(2, 1, figsize=(7.6, 5.4), dpi=300, sharex=True)
    axes[0].plot(ks, sigmas, "o--", color=BLUE, lw=2.0, ms=7, label="$\\sigma_k$")
    axes[0].axhline(sigma_mean, color=RED, ls=":", lw=1.6, label=f"Guttman-Kaiser $\\bar{{\\sigma}} = {sigma_mean:.2f}$")
    axes[0].set_ylabel("Giá trị kỳ dị $\\sigma_k$", fontweight="bold")
    axes[0].set_title("Phổ giá trị kỳ dị & Sai số tương đối Crime Data (Train n=52)", fontsize=11, fontweight="bold")
    axes[0].grid(True)
    axes[0].legend(loc="upper right")

    axes[1].plot(ks, rel_errors, "s--", color=RED, lw=2.0, ms=6.5, label="$R(k)$")
    axes[1].axhline(0.10, color=GREEN, ls=":", lw=1.4, label="Ngưỡng mất mát 10% ($R(2) = 7.93\\%$)")
    axes[1].set_xlabel("Số thành phần chính giữ lại $k$", fontweight="bold")
    axes[1].set_ylabel("Sai số tương đối $R(k)$", fontweight="bold")
    axes[1].set_xticks(ks)
    axes[1].grid(True)
    axes[1].legend(loc="upper right")

    plt.tight_layout()
    plt.savefig(FIG_DIR / "fig3_crime_scree_rk.png", dpi=300)
    plt.close(fig)


def main() -> None:
    FIG_DIR.mkdir(parents=True, exist_ok=True)
    raw_all = load_crime_data()
    p_train, _, _ = normalize_data(raw_all[0:104:2, :], method="rms")
    _, sigmas, _, rel_errors = fit_pca_svd(p_train)

    plot_ols_vs_pca()
    plot_svd_ellipsoid()
    plot_crime_scree_and_error(sigmas, rel_errors)
    print(f"Generated geometry & scree figures in {FIG_DIR}")


if __name__ == "__main__":
    main()
