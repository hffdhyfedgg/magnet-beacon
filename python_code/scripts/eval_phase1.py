#!/usr/bin/env python3
"""Фаза 1 (Задача 5): полная приёмка калибратора CrossedSolenoids против Dipole, Causal EKF и Oracle LM.

Сравнивает 4 системы на отложенных маяках (сплиты ``by_beacon`` и ``by_geometry_extrap``):
1. Pure Dipole (``solve_position``)
2. Causal Constant-Velocity EKF поверх ``r_dip(t)`` (настроенный на val-сплите)
3. ML Calibrator + LM Decoder (offline ``calibrate`` и каузальный online ``CalibratorState.update``)
4. Oracle LM (точные R, L)

Проверяет все 5 обязательных критериев приёмки Фазы 1, выводит читаемый отчёт
в консоль и сохраняет ``phase1_report.md`` и ``phase1_report.json``.
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import NDArray

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from mag_nav.ml.calibrator import (
    CalibratorState,
    calibrate,
    correct,
    load_calibrator_checkpoint,
)
from mag_nav.ml.ekf_baseline import CVEKFConfig, run_causal_cv_ekf, tune_cv_ekf_on_val
from mag_nav.ml.trajectory_dataset import (
    NoiseAugmentConfig,
    SplitType,
    TrajectoryCache,
    TrajectoryRecord,
    augment_trajectory,
    split_beacons,
)
from mag_nav.navigation.parametric_decoder import crossed_solenoids_ab, solve_position_parametric
from mag_nav.navigation.position import solve_position

RHO_BINS: list[tuple[float, float]] = [
    (1.05, 1.5),
    (1.5, 2.0),
    (2.0, 3.0),
    (3.0, 5.0),
    (5.0, 15.0),
]
RHO_BIN_LABELS: list[str] = [
    "[1.05, 1.5)",
    "[1.5, 2.0)",
    "[2.0, 3.0)",
    "[3.0, 5.0)",
    "[5.0, 15.0]",
]
EPS: float = 1e-30


def _bin_stats(err: NDArray[np.float64], valid: NDArray[np.bool_]) -> dict[str, float]:
    mask = np.asarray(valid, dtype=bool) & np.isfinite(err)
    e = err[mask]
    n_tot = int(err.size)
    if e.size == 0:
        return {"n": 0, "n_total": n_tot, "valid_rate": 0.0, "rms_mm": float("nan"), "p95_mm": float("nan")}
    return {
        "n": int(e.size),
        "n_total": n_tot,
        "valid_rate": float(e.size / max(n_tot, 1)),
        "rms_mm": float(np.sqrt(np.mean(e**2)) * 1e3),
        "p95_mm": float(np.percentile(e, 95) * 1e3),
    }


def _evaluate_split_noise_mode(
    model: Any,
    test_records: list[TrajectoryRecord],
    ekf_cfg: CVEKFConfig,
    noise_cfg: NoiseAugmentConfig,
    *,
    seed: int,
    n_quad: int = 48,
) -> dict[str, Any]:
    """Прогнать все 4 системы на test-траекториях и сгруппировать по бинам rho."""
    rng = np.random.default_rng(seed)
    methods = ("dipole", "ekf", "ml_offline", "ml_online", "oracle_lm")
    errs: dict[str, list[NDArray[np.float64]]] = {m: [] for m in methods}
    vals: dict[str, list[NDArray[np.bool_]]] = {m: [] for m in methods}
    rhos_all: list[NDArray[np.float64]] = []
    regimes_all: list[NDArray[np.str_]] = []
    beacon_s_all: list[NDArray[np.float64]] = []
    confs_by_regime: dict[str, list[float]] = {}

    for rec in test_records:
        a_m, b_m, b0_used, _ = augment_trajectory(rec.a_true, rec.b_true, rec.b0_true, rng, noise_cfg)
        t_len = rec.r_true.shape[0]
        rho_t = np.linalg.norm(rec.r_true, axis=-1) / rec.s
        rhos_all.append(rho_t)
        regimes_all.append(np.full(t_len, rec.regime))
        beacon_s_all.append(np.full(t_len, rec.s))

        # 1. Pure Dipole
        dip = solve_position(a_m, b_m, b0_used, quadrant_policy="relaxed")
        dip_ok = dip.valid & np.all(np.isfinite(dip.points), axis=-1) & np.all(dip.points >= -1e-9, axis=-1)
        dip_e = np.where(dip_ok, np.linalg.norm(dip.points - rec.r_true, axis=-1), np.nan)
        errs["dipole"].append(dip_e)
        vals["dipole"].append(dip_ok)

        # 2. Causal CV-EKF
        ekf_pos = run_causal_cv_ekf(dip.points, dip_ok, ekf_cfg)
        ekf_ok = np.all(np.isfinite(ekf_pos), axis=-1)
        ekf_e = np.where(ekf_ok, np.linalg.norm(ekf_pos - rec.r_true, axis=-1), np.nan)
        errs["ekf"].append(ekf_e)
        vals["ekf"].append(ekf_ok)

        # 3a. ML Offline
        cal_off = calibrate(model, a_m, b_m, b0_used, init_window=16)
        confs_by_regime.setdefault(rec.regime, []).append(cal_off.conf)
        sol_off = correct(a_m, b_m, cal_off, b0_used, n_quad=n_quad)
        off_e = np.where(sol_off.valid, np.linalg.norm(sol_off.position - rec.r_true, axis=-1), np.nan)
        errs["ml_offline"].append(off_e)
        vals["ml_offline"].append(sol_off.valid)

        # 3b. ML Causal Online
        state = CalibratorState(model, b0_used, init_window=16)
        on_pos = np.full((t_len, 3), np.nan, dtype=np.float64)
        on_val = np.zeros(t_len, dtype=np.bool_)
        prev_pos = None
        for t in range(t_len):
            cal_t = state.update(a_m[t], b_m[t])
            sol_t = correct(a_m[t], b_m[t], cal_t, b0_used, r_init=prev_pos, n_quad=n_quad)
            on_pos[t] = sol_t.position
            on_val[t] = bool(sol_t.valid)
            if bool(sol_t.valid):
                prev_pos = sol_t.position
        on_e = np.where(on_val, np.linalg.norm(on_pos - rec.r_true, axis=-1), np.nan)
        errs["ml_online"].append(on_e)
        vals["ml_online"].append(on_val)

        # 4. Oracle LM
        sol_or = solve_position_parametric(
            a_m, b_m, b0_used, rec.radius, rec.length, n_quad=n_quad, apply_safeguard=True
        )
        or_e = np.where(sol_or.valid, np.linalg.norm(sol_or.position - rec.r_true, axis=-1), np.nan)
        errs["oracle_lm"].append(or_e)
        vals["oracle_lm"].append(sol_or.valid)

    rho_cat = np.concatenate(rhos_all)
    reg_cat = np.concatenate(regimes_all)
    s_cat = np.concatenate(beacon_s_all)
    e_cat = {m: np.concatenate(errs[m]) for m in methods}
    v_cat = {m: np.concatenate(vals[m]) for m in methods}

    by_bin: dict[str, Any] = {}
    for (lo, hi), lbl in zip(RHO_BINS, RHO_BIN_LABELS, strict=True):
        m_bin = (rho_cat >= lo) & (rho_cat <= hi if hi == 15.0 else rho_cat < hi)
        by_bin[lbl] = {m: _bin_stats(e_cat[m][m_bin], v_cat[m][m_bin]) for m in methods}

    # Агрегат [1.05, 3.0)
    m_near = (rho_cat >= 1.05) & (rho_cat < 3.0)
    near_105_30 = {m: _bin_stats(e_cat[m][m_near], v_cat[m][m_near]) for m in methods}

    # Тест «не вреди» на far_only и near_axis траекториях маяков с большим s (верхняя половина s)
    s_med = float(np.median(s_cat))
    do_no_harm: dict[str, Any] = {}
    for reg in ("far_only", "near_axis"):
        m_reg = (reg_cat == reg) & (s_cat >= s_med)
        if not np.any(m_reg):
            m_reg = reg_cat == reg
        st_d = _bin_stats(e_cat["dipole"][m_reg], v_cat["dipole"][m_reg])
        st_off = _bin_stats(e_cat["ml_offline"][m_reg], v_cat["ml_offline"][m_reg])
        st_on = _bin_stats(e_cat["ml_online"][m_reg], v_cat["ml_online"][m_reg])
        do_no_harm[reg] = {
            "dipole": st_d,
            "ml_offline": st_off,
            "ml_online": st_on,
            "ratio_offline_vs_dip": st_off["rms_mm"] / max(st_d["rms_mm"], EPS),
            "ratio_online_vs_dip": st_on["rms_mm"] / max(st_d["rms_mm"], EPS),
            "mean_conf": float(np.mean(confs_by_regime.get(reg, [0.0]))),
        }

    return {
        "by_bin": by_bin,
        "near_1p05_3p0": near_105_30,
        "do_no_harm": do_no_harm,
        "mean_conf_by_regime": {k: float(np.mean(v)) for k, v in confs_by_regime.items()},
    }


def _test_pipeline_scale_covariance(
    model: Any,
    test_records: list[TrajectoryRecord],
) -> dict[str, Any]:
    """Критерий 4: масштабная ковариантность всего пайплайна (Encoder + LM) для lam in {0.1, 10.0}."""
    rich_recs = [r for r in test_records if r.regime == "rich"][:4] or test_records[:4]
    max_diff = 0.0
    per_lam: dict[str, float] = {}
    for lam in (0.1, 10.0):
        lam_max = 0.0
        for rec in rich_recs:
            a0, b0_vec = rec.a_true, rec.b_true
            b0 = rec.b0_true
            dip0 = solve_position(a0, b0_vec, b0, quadrant_policy="relaxed")
            cal0 = calibrate(model, a0, b0_vec, b0, init_window=16)
            sol0 = correct(a0, b0_vec, cal0, b0, max_iter=10)

            b0_s = (lam**3) * b0
            a_s, b_s = crossed_solenoids_ab(lam * rec.r_true, b0_s, lam * rec.radius, lam * rec.length)
            dip_s = solve_position(a_s, b_s, b0_s, quadrant_policy="relaxed")
            cal_s = calibrate(model, a_s, b_s, b0_s, init_window=16)
            sol_s = correct(a_s, b_s, cal_s, b0_s, max_iter=10)

            ok = dip0.valid & dip_s.valid & sol0.valid & sol_s.valid
            if np.any(ok):
                u0 = (sol0.position[ok] - dip0.points[ok]) / np.linalg.norm(dip0.points[ok], axis=-1, keepdims=True)
                us = (sol_s.position[ok] - dip_s.points[ok]) / np.linalg.norm(dip_s.points[ok], axis=-1, keepdims=True)
                d = float(np.max(np.abs(us - u0)))
                lam_max = max(lam_max, d)
                max_diff = max(max_diff, d)
        per_lam[str(lam)] = lam_max
    return {
        "max_u_corr_diff": max_diff,
        "per_lam": per_lam,
        "passed": bool(max_diff < 1e-5),
    }


def _test_b0_robustness(
    model: Any,
    test_records: list[TrajectoryRecord],
) -> dict[str, Any]:
    """Критерий 5: робастность к ошибке B0 (±1%), отношение ошибки к теоретическому |delta_B0/(3*B0)| <= 1.05."""
    rich_recs = [r for r in test_records if r.regime == "rich"][:6] or test_records[:6]
    ratios: list[float] = []
    for eps in (-0.01, 0.01):
        theo = abs((1.0 + eps) ** (1.0 / 3.0) - 1.0)
        for rec in rich_recs:
            b0_true = rec.b0_true
            b0_pert = b0_true * (1.0 + eps)
            cal_t = calibrate(model, rec.a_true, rec.b_true, b0_true, init_window=16)
            sol_t = correct(rec.a_true, rec.b_true, cal_t, b0_true)
            cal_p = calibrate(model, rec.a_true, rec.b_true, b0_pert, init_window=16)
            sol_p = correct(rec.a_true, rec.b_true, cal_p, b0_pert)
            ok = sol_t.valid & sol_p.valid
            if np.any(ok):
                rel_shift = np.linalg.norm(sol_p.position[ok] - sol_t.position[ok], axis=-1) / np.maximum(
                    np.linalg.norm(sol_t.position[ok], axis=-1), EPS
                )
                ratios.append(float(np.mean(rel_shift) / theo))
    max_ratio = float(max(ratios)) if ratios else float("nan")
    mean_ratio = float(np.mean(ratios)) if ratios else float("nan")
    return {
        "mean_ratio_to_theoretical": mean_ratio,
        "max_ratio_to_theoretical": max_ratio,
        "passed": bool(np.isfinite(max_ratio) and max_ratio <= 1.05),
    }


def run_eval_phase1(
    cache_dir: Path,
    models_dir: Path,
    *,
    seed: int = 20260401,
    n_quad: int = 48,
) -> dict[str, Any]:
    t0 = time.perf_counter()
    cache = TrajectoryCache.load(cache_dir)

    splits_out: dict[str, Any] = {}
    all_criteria: dict[str, bool] = {}

    for sm in ("by_beacon", "by_geometry_extrap"):
        ckpt_path = models_dir / f"calibrator_{sm}.pt"
        if not ckpt_path.exists():
            raise FileNotFoundError(
                f"Не найден чекпоинт {ckpt_path}. Сначала запустите scripts/train_calibrator.py"
            )
        model, meta = load_calibrator_checkpoint(ckpt_path, device="cpu")
        splits = split_beacons(cache.beacons, sm, seed=seed)  # type: ignore[arg-type]
        val_records = cache.subset(splits["val"])
        test_records = cache.subset(splits["test"])

        # Настройка каузального EKF на val-сплите при sigma = 1 нТл
        rng_val = np.random.default_rng(seed + 303)
        val_ekf_items = []
        for rec in val_records:
            a_m, b_m, b0_u, _ = augment_trajectory(
                rec.a_true, rec.b_true, rec.b0_true, rng_val, NoiseAugmentConfig.eval_noisy_1nT()
            )
            dip = solve_position(a_m, b_m, b0_u, quadrant_policy="relaxed")
            dip_ok = dip.valid & np.all(np.isfinite(dip.points), axis=-1) & np.all(dip.points >= -1e-9, axis=-1)
            val_ekf_items.append((dip.points, dip_ok, rec.r_true))
        ekf_cfg = tune_cv_ekf_on_val(val_ekf_items)

        res_clean = _evaluate_split_noise_mode(
            model, test_records, ekf_cfg, NoiseAugmentConfig.eval_noiseless(), seed=seed + 11, n_quad=n_quad
        )
        res_noisy = _evaluate_split_noise_mode(
            model, test_records, ekf_cfg, NoiseAugmentConfig.eval_noisy_1nT(), seed=seed + 22, n_quad=n_quad
        )
        cov_test = _test_pipeline_scale_covariance(model, test_records)
        b0_test = _test_b0_robustness(model, test_records)

        # Проверка 5 критериев для данного сплита
        c1_gain_off = res_clean["near_1p05_3p0"]["dipole"]["rms_mm"] / max(
            res_clean["near_1p05_3p0"]["ml_offline"]["rms_mm"], EPS
        )
        c1_gain_on = res_clean["near_1p05_3p0"]["dipole"]["rms_mm"] / max(
            res_clean["near_1p05_3p0"]["ml_online"]["rms_mm"], EPS
        )
        c1_far_ratio = res_clean["by_bin"]["[5.0, 15.0]"]["ml_offline"]["rms_mm"] / max(
            res_clean["by_bin"]["[5.0, 15.0]"]["dipole"]["rms_mm"], EPS
        )
        crit1 = bool(
            c1_gain_off >= 3.0
            and res_clean["near_1p05_3p0"]["ml_offline"]["valid_rate"] >= 0.98
            and c1_far_ratio <= 1.05
        )

        # Критерий 2: шум 1 нТл
        n_near_ml = res_noisy["near_1p05_3p0"]["ml_offline"]["rms_mm"]
        n_near_dip = res_noisy["near_1p05_3p0"]["dipole"]["rms_mm"]
        n_near_ekf = res_noisy["near_1p05_3p0"]["ekf"]["rms_mm"]
        n_mid_ml = res_noisy["by_bin"]["[3.0, 5.0)"]["ml_offline"]["rms_mm"]
        n_mid_dip = res_noisy["by_bin"]["[3.0, 5.0)"]["dipole"]["rms_mm"]
        n_mid_ekf = res_noisy["by_bin"]["[3.0, 5.0)"]["ekf"]["rms_mm"]
        n_far_ratio = res_noisy["by_bin"]["[5.0, 15.0]"]["ml_offline"]["rms_mm"] / max(
            res_noisy["by_bin"]["[5.0, 15.0]"]["dipole"]["rms_mm"], EPS
        )
        crit2 = bool(
            n_near_ml < n_near_dip
            and n_near_ml < n_near_ekf
            and n_mid_ml < n_mid_dip
            and n_mid_ml < n_mid_ekf
            and n_far_ratio <= 1.05
        )

        # Критерий 3: «не вреди» на far_only и near_axis
        dnh_far = res_clean["do_no_harm"]["far_only"]["ratio_offline_vs_dip"]
        dnh_axis = res_clean["do_no_harm"]["near_axis"]["ratio_offline_vs_dip"]
        crit3 = bool(dnh_far <= 1.02 and dnh_axis <= 1.02)

        crit4 = bool(cov_test["passed"])
        crit5 = bool(b0_test["passed"])

        split_passed = crit1 and crit2 and crit3 and crit4 and crit5
        all_criteria[sm] = split_passed

        splits_out[sm] = {
            "n_test_beacons": len(splits["test"]),
            "n_test_trajectories": len(test_records),
            "ekf_config": {"q_accel": ekf_cfg.q_accel, "r_meas": ekf_cfg.r_meas},
            "noiseless": res_clean,
            "noisy_1nT": res_noisy,
            "scale_covariance": cov_test,
            "b0_robustness": b0_test,
            "acceptance": {
                "passed_all": split_passed,
                "c1_noiseless_near_gain_offline": float(c1_gain_off),
                "c1_noiseless_near_gain_online": float(c1_gain_on),
                "c1_noiseless_far_ratio": float(c1_far_ratio),
                "c1_passed": crit1,
                "c2_noisy_far_ratio": float(n_far_ratio),
                "c2_passed": crit2,
                "c3_far_only_ratio": float(dnh_far),
                "c3_near_axis_ratio": float(dnh_axis),
                "c3_passed": crit3,
                "c4_scale_cov_passed": crit4,
                "c5_b0_robust_passed": crit5,
            },
        }

    return {
        "meta": {
            "seed": seed,
            "elapsed_seconds": float(time.perf_counter() - t0),
            "overall_decision": "PASS" if all(all_criteria.values()) else "FAIL",
        },
        "splits": splits_out,
    }


def render_markdown_report(data: dict[str, Any]) -> str:
    lines: list[str] = []
    m = data["meta"]
    lines.append("# Отчёт Фазы 1 — Приёмка калибратора CrossedSolenoids (Вариант B, 2P)")
    lines.append("")
    lines.append(
        f"- **Итоговый вердикт приёмки Фазы 1:** **{m['overall_decision']}** | "
        f"**Seed:** `{m['seed']}` | **Время оценки:** `{m['elapsed_seconds']:.1f} с`"
    )
    lines.append("")

    for sm, sp in data["splits"].items():
        acc = sp["acceptance"]
        lines.append(f"## Сплит `{sm}` (отложенных маяков: {sp['n_test_beacons']}, траекторий: {sp['n_test_trajectories']})")
        lines.append("")
        lines.append("| Критерий приёмки | Результат | Статус |")
        lines.append("|---|---|---|")
        lines.append(
            f"| 1. Бесшумный `[1.05, 3.0)` выигрыш offline / online & `[5,15]` ratio | "
            f"`{acc['c1_noiseless_near_gain_offline']:.2f}x` / `{acc['c1_noiseless_near_gain_online']:.2f}x`, far `{acc['c1_noiseless_far_ratio']:.3f}` | "
            f"**{'PASS' if acc['c1_passed'] else 'FAIL'}** |"
        )
        lines.append(
            f"| 2. Шум `1 нТл`: превосходство над Dipole и EKF в `[1.05,3)` и `[3,5)`, far ratio | "
            f"far `{acc['c2_noisy_far_ratio']:.3f}` | **{'PASS' if acc['c2_passed'] else 'FAIL'}** |"
        )
        lines.append(
            f"| 3. «Не вреди» (`far_only` / `near_axis` <= 1.02) | "
            f"`{acc['c3_far_only_ratio']:.4f}` / `{acc['c3_near_axis_ratio']:.4f}` | **{'PASS' if acc['c3_passed'] else 'FAIL'}** |"
        )
        lines.append(
            f"| 4. Масштабная ковариантность (`lam in {{0.1, 10}}`, `< 1e-5`) | "
            f"`max diff = {sp['scale_covariance']['max_u_corr_diff']:.2e}` | **{'PASS' if acc['c4_scale_cov_passed'] else 'FAIL'}** |"
        )
        lines.append(
            f"| 5. Робастность к `B0 ±1%` (`ratio <= 1.05`) | "
            f"`max ratio = {sp['b0_robustness']['max_ratio_to_theoretical']:.4f}` | **{'PASS' if acc['c5_b0_robust_passed'] else 'FAIL'}** |"
        )
        lines.append("")

        for mode_label, mode_key in (("Бесшумный режим (`sigma = 0`)", "noiseless"), ("Шумный режим (`sigma = 1 нТл`)", "noisy_1nT")):
            lines.append(f"### {mode_label} — RMS (мм) по бинам `rho`")
            lines.append("")
            lines.append("| Бин `rho` | Dipole | Causal EKF | ML Offline + LM | ML Online + LM | Oracle LM |")
            lines.append("|---|---|---|---|---|---|")
            bb = sp[mode_key]["by_bin"]
            for lbl in RHO_BIN_LABELS:
                row = [f"{bb[lbl][k]['rms_mm']:.2f}" for k in ("dipole", "ekf", "ml_offline", "ml_online", "oracle_lm")]
                lines.append(f"| `{lbl}` | " + " | ".join(row) + " |")
            n_agg = sp[mode_key]["near_1p05_3p0"]
            row_n = [f"{n_agg[k]['rms_mm']:.2f}" for k in ("dipole", "ekf", "ml_offline", "ml_online", "oracle_lm")]
            lines.append("| **`[1.05, 3.0)`** | " + " | ".join(row_n) + " |")
            lines.append("")

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20260401)
    parser.add_argument("--cache-dir", type=Path, default=REPO_ROOT / "artifacts_phase1" / "cache")
    parser.add_argument("--models-dir", type=Path, default=REPO_ROOT / "artifacts_phase1" / "models")
    parser.add_argument("--out-dir", type=Path, default=REPO_ROOT / "reports" / "phase1")
    parser.add_argument("--n-quad", type=int, default=48)
    args = parser.parse_args()

    try:
        import torch  # noqa: F401
    except ImportError as exc:
        raise SystemExit(
            "PyTorch не установлен. Установите CPU-версию (`uv pip install torch` или `uv sync --extra ml`) и повторите запуск."
        ) from exc

    result = run_eval_phase1(args.cache_dir, args.models_dir, seed=args.seed, n_quad=args.n_quad)
    args.out_dir.mkdir(parents=True, exist_ok=True)
    json_path = args.out_dir / "phase1_report.json"
    md_path = args.out_dir / "phase1_report.md"

    json_path.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    md_text = render_markdown_report(result)
    md_path.write_text(md_text, encoding="utf-8")

    print(md_text)
    print(f"\nSaved JSON: {json_path.resolve()}")
    print(f"Saved Markdown: {md_path.resolve()}")


if __name__ == "__main__":
    main()
