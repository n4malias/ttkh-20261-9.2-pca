"""Verify that all numbers in report-draft.md reproduce exactly from results.json."""

from __future__ import annotations

import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
RESULTS_PATH = BASE_DIR / "outputs" / "results.json"
DRAFT_PATH = BASE_DIR.parent / "drafts" / "report-draft.md"


def check_token(draft_text: str, token: str, label: str, failures: list[str]) -> None:
    """Kiem tra mot chuoi so lieu co xuat hien trong bao cao hay khong."""
    if token not in draft_text:
        failures.append(f"[MISMATCH] {label}: expected '{token}' not found")


def main() -> None:
    data = json.loads(RESULTS_PATH.read_text(encoding="utf-8"))
    draft = DRAFT_PATH.read_text(encoding="utf-8")
    failures: list[str] = []

    # 1. Kiem tra he so goc OLS cua Word Length
    wl = data["word_length"]
    check_token(draft, f"{wl['ols_slope_w_on_l']:.2f}", "WordLength OLS W|L", failures)
    check_token(draft, f"{wl['ols_slope_from_l_on_w']:.2f}", "WordLength OLS L|W", failures)

    # 2. Kiem tra thong ke mo ta 8 bien Crime Data (tap Train n=52)
    cr = data["crime_data"]
    for row in cr["summary_stats"]:
        feat = row["feature"]
        check_token(draft, f"{row['mean']:,.2f}".replace(",", "{,}"), f"Mean {feat}", failures)
        check_token(draft, f"{row['rms_scale']:,.2f}".replace(",", "{,}"), f"RMS {feat}", failures)
        check_token(draft, f"{int(row['min']):,}".replace(",", "{,}"), f"Min {feat}", failures)
        check_token(draft, f"{int(row['max']):,}".replace(",", "{,}"), f"Max {feat}", failures)

    # 3. Kiem tra pho gia tri ky di sigma_j va sai so R(k)
    sigmas = cr["sigmas"]
    total_e = sum(s ** 2 for s in sigmas)
    check_token(draft, f"{cr['sigma_mean_gk']:.4f}", "Guttman-Kaiser mean sigma", failures)
    for idx, s in enumerate(sigmas):
        check_token(draft, f"{s:.4f}", f"sigma_{idx+1}", failures)
        contrib = (s ** 2) / total_e * 100.0
        check_token(draft, f"{contrib:.2f}\\%", f"contrib_{idx+1}", failures)
        rk = cr["rel_errors"][idx] * 100.0
        kept = (1.0 - cr["rel_errors"][idx]) * 100.0
        check_token(draft, f"{kept:.2f}\\%", f"kept_{idx+1}", failures)
        check_token(draft, f"{rk:.2f}\\%", f"R({idx+1})", failures)

    # 4. Kiem tra thi nghiem 1-D tu Murder
    for feat, m in cr["exp_1d_from_murder"].items():
        check_token(draft, f"{m['slope_ai']:.3f}", f"1D slope {feat}", failures)
        check_token(draft, f"{m['mspe']:.4f}", f"1D MSPE {feat}", failures)
        check_token(draft, f"{m['mad']:.4f}", f"1D MAD {feat}", failures)
        check_token(draft, f"{m['r2']:.3f}", f"1D R2 {feat}", failures)

    # 5. Kiem tra thi nghiem 7-D (Vehicle Theft va Murder)
    for feat, payload in cr["exp_7d"].items():
        m = payload["metrics"]
        check_token(draft, f"{m['mspe']:.4f}", f"7D MSPE {feat}", failures)
        check_token(draft, f"{m['rmse']:.4f}", f"7D RMSE {feat}", failures)
        check_token(draft, f"{m['mad']:.4f}", f"7D MAD {feat}", failures)
        check_token(draft, f"{m['r2']:.3f}", f"7D R2 {feat}", failures)

    if failures:
        for msg in failures:
            print(msg)
        raise SystemExit(1)
    print("[OK] All numbers in report-draft.md match results.json (100% reproducible).")


if __name__ == "__main__":
    main()
