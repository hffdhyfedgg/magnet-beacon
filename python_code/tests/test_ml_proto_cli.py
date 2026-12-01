"""Unit- и smoke-тесты для CLI-инструментов и модулей оценки ``ml_proto``."""

from __future__ import annotations

import json
import subprocess
import sys
import warnings
from pathlib import Path
from unittest.mock import patch

import matplotlib

matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np
import pytest

from ml_proto.eval_flight import (
    build_trajectory,
    direction_vector_first_octant,
    evaluate_flight,
    format_flight_summary,
    format_sweep_table,
    load_proto_model,
    make_solenoid,
    resolve_model_path,
    run_direction_sweep,
    run_length_sweep,
    run_radius_sweep,
    wrap_predictor,
)
from ml_proto.features import (
    N_MULTI_FEATURES,
    N_SINGLE_FEATURES,
    apply_ml_correction,
    apply_octant_reflection,
    build_features,
    features_from_ab,
)
from ml_proto.make_dataset import FEATURE_NAMES as DATASET_FEATURE_NAMES
from ml_proto.make_dataset import features_from_ab as dataset_features_from_ab
from ml_proto.make_dataset_multi import generate_for_beacon
from ml_proto.plot_flight import create_flight_figures, plot_sweep_metrics, save_figures
from scripts import eval_flight_proto as cli_flight
from scripts import sweep_proto as cli_sweep

REPO_ROOT = Path(__file__).resolve().parents[1]


class _DummyZeroPredictor:
    """Синтетический предиктор фиксированной размерности для unit-тестов без CatBoost."""

    def __init__(self, n_features: int, scale: float = 0.0) -> None:
        self.n_features_in_ = n_features
        self._scale = scale

    def predict(self, X: np.ndarray) -> np.ndarray:
        assert X.shape[1] == self.n_features_in_
        return np.full((X.shape[0], 3), self._scale, dtype=np.float64)


def test_features_reused_without_duplication() -> None:
    source = make_solenoid()
    traj = build_trajectory("line", n_points=12)
    from mag_nav import Scenario

    res = Scenario(source=source, trajectory=traj, inject_at="none", seed=0).run()
    X1, p1, v1 = features_from_ab(res.a_meas, res.b_meas, source.dipole_constant)
    X2, p2, v2 = dataset_features_from_ab(res.a_meas, res.b_meas, source.dipole_constant)

    assert len(DATASET_FEATURE_NAMES) == N_SINGLE_FEATURES
    assert X1.shape == (12, N_SINGLE_FEATURES)
    assert np.array_equal(v1, v2)
    assert np.allclose(X1[v1], X2[v2])
    assert np.allclose(p1[v1], p2[v2])

    X_multi, _, v_multi = build_features(res.a_meas, res.b_meas, source, multi_beacon=True)
    assert X_multi.shape == (12, N_MULTI_FEATURES)
    assert np.array_equal(v_multi, v1)


def test_make_dataset_multi_reuses_features() -> None:
    X, y, beacon_params = generate_for_beacon(
        n_turns=200,
        current=0.5,
        radius=0.04,
        length=0.08,
        n_points=16,
        sigma=0.0,
        seed=5,
    )
    assert X.ndim == 2 and X.shape[1] == N_MULTI_FEATURES
    assert y.shape == (X.shape[0], 3)
    assert beacon_params.shape == (5,)
    assert np.all(np.isfinite(X)) and np.all(np.isfinite(y))


def test_octant_and_ml_correction_helpers() -> None:
    p_dip = np.array([[0.3, -0.4, 0.0], [0.0, 0.0, 1.0]])
    p_oct = apply_octant_reflection(p_dip)
    assert np.allclose(p_oct, np.array([[0.3, 0.4, 0.0], [0.0, 0.0, 1.0]]))

    delta = np.array([[0.1, 0.0, -0.1], [0.0, 0.2, 0.0]])
    p_ml = apply_ml_correction(p_dip, delta)
    expected = p_dip + np.array([[0.05, 0.0, -0.05], [0.0, 0.2, 0.0]])
    assert np.allclose(p_ml, expected)


def test_resolve_model_path_cases(tmp_path: Path) -> None:
    with pytest.raises(FileNotFoundError):
        resolve_model_path(tmp_path / "does_not_exist.cbm")

    empty_dir = tmp_path / "empty"
    empty_dir.mkdir()
    with pytest.raises(FileNotFoundError):
        resolve_model_path(empty_dir)

    single_dir = tmp_path / "single"
    single_dir.mkdir()
    m1 = single_dir / "model.cbm"
    m1.write_bytes(b"stub")
    assert resolve_model_path(single_dir) == m1
    assert resolve_model_path(m1) == m1

    multi_dir = tmp_path / "multi"
    multi_dir.mkdir()
    m2 = multi_dir / "model_multi.cbm"
    m2.write_bytes(b"stub")
    assert resolve_model_path(multi_dir) == m2


@pytest.mark.parametrize("kind", ["line", "arc", "helix", "radial"])
def test_build_trajectory_variants(kind: str) -> None:
    pts = build_trajectory(kind, n_points=25)  # type: ignore[arg-type]
    assert pts.shape == (25, 3)
    assert np.all(np.isfinite(pts))


@pytest.mark.parametrize("wall", ["xy", "xz", "yz"])
def test_direction_vector_first_octant(wall: str) -> None:
    d_diag = direction_vector_first_octant(np.degrees(np.arcsin(1.0 / np.sqrt(3.0))), wall=wall)  # type: ignore[arg-type]
    assert np.allclose(d_diag, np.full(3, 1.0 / np.sqrt(3.0)), atol=1e-6)
    d_wall = direction_vector_first_octant(5.0, wall=wall)  # type: ignore[arg-type]
    assert np.isclose(np.linalg.norm(d_wall), 1.0)
    assert np.all(d_wall > 0.0)


@pytest.mark.parametrize("n_features,expected_mode", [(18, "single"), (23, "multi")])
def test_evaluate_flight_and_plots_headless(
    tmp_path: Path, n_features: int, expected_mode: str
) -> None:
    loaded = wrap_predictor(_DummyZeroPredictor(n_features=n_features))
    assert loaded.mode == expected_mode

    source = make_solenoid()
    traj = build_trajectory("line", n_points=30)
    res = evaluate_flight(loaded, source, traj, sigma=1e-9, seed=7)

    assert res.valid.sum() > 0
    assert res.ml_stats.n_valid == res.valid.sum()
    assert np.isfinite(res.ml_stats.rms_m)
    assert np.isfinite(res.ml_stats.max_m)
    assert res.ml_stats.max_m >= res.ml_stats.p95_m >= res.ml_stats.median_m >= 0.0
    assert len(res.range_bins) >= 1

    text = format_flight_summary(res)
    assert "RMS (L2)" in text
    assert "Max (L∞)" in text
    assert "Разбивка по дальности" in text

    summary = res.to_summary_dict()
    assert summary["model_mode"] == expected_mode
    assert "metrics" in summary and "range_bins" in summary

    figs = create_flight_figures(res)
    assert set(figs.keys()) == {
        "trajectory_3d_no_ml",
        "trajectory_3d_ml",
        "abs_error_vs_range",
        "rel_error_vs_range",
    }
    assert figs["abs_error_vs_range"].axes[0].get_yscale() == "log"
    assert figs["rel_error_vs_range"].axes[0].get_yscale() == "log"
    ax1, ax2 = figs["trajectory_3d_no_ml"].axes[0], figs["trajectory_3d_ml"].axes[0]
    assert ax1.get_xlim() == ax2.get_xlim()
    assert ax1.get_ylim() == ax2.get_ylim()
    assert ax1.get_zlim() == ax2.get_zlim()

    saved = save_figures(figs, tmp_path / "flight_plots", close=True)
    for path in saved.values():
        assert path.is_file()
        assert path.stat().st_size > 1000


def test_radius_sweep_fix_b0_vs_variable_b0(tmp_path: Path) -> None:
    loaded = wrap_predictor(_DummyZeroPredictor(n_features=N_SINGLE_FEATURES))
    traj = build_trajectory("line", n_points=20)
    radii = [0.02, 0.04, 0.08]

    sw_fixed = run_radius_sweep(
        loaded,
        radii,
        traj,
        base_radius=0.04,
        length=0.08,
        n_turns=200,
        current=0.5,
        fix_b0=True,
        sigma=0.0,
        seed=1,
    )
    b0_fixed = [p.flight.source.dipole_constant for p in sw_fixed.points]
    assert sw_fixed.fix_b0 is True
    assert sw_fixed.ref_b0 is not None
    assert np.allclose(b0_fixed, sw_fixed.ref_b0, rtol=1e-12)
    assert "B0=фикс." in format_sweep_table(sw_fixed)
    assert "B0, Тл·м³" in format_sweep_table(sw_fixed)
    fig_fixed = plot_sweep_metrics(sw_fixed)
    assert "фикс." in fig_fixed._suptitle.get_text()

    sw_var = run_radius_sweep(
        loaded,
        radii,
        traj,
        base_radius=0.04,
        length=0.08,
        n_turns=200,
        current=0.5,
        fix_b0=False,
        sigma=0.0,
        seed=1,
    )
    b0_var = np.array([p.flight.source.dipole_constant for p in sw_var.points])
    expected_ratios = (np.array(radii) / radii[0]) ** 2
    assert sw_var.fix_b0 is False
    assert sw_var.ref_b0 is None
    assert np.allclose(b0_var / b0_var[0], expected_ratios, rtol=1e-12)
    assert "B0=перем." in format_sweep_table(sw_var)
    fig_var = plot_sweep_metrics(sw_var)
    assert "перем." in fig_var._suptitle.get_text()

    save_figures({"fixed": fig_fixed, "var": fig_var}, tmp_path / "b0_plots", close=True)


def test_sweep_cli_fix_b0_and_no_fix_b0_flags(tmp_path: Path) -> None:
    parser = cli_sweep.build_parser()
    assert parser.parse_args(["--model", "m.cbm"]).fix_b0 is True
    assert parser.parse_args(["--model", "m.cbm", "--fix-b0"]).fix_b0 is True
    assert parser.parse_args(["--model", "m.cbm", "--no-fix-b0"]).fix_b0 is False

    loaded = wrap_predictor(_DummyZeroPredictor(n_features=N_SINGLE_FEATURES))
    for flag, expected_fix in (("--fix-b0", True), ("--no-fix-b0", False)):
        json_path = tmp_path / f"sweep_{expected_fix}.json"
        with patch.object(cli_sweep, "load_proto_model", return_value=loaded):
            rc = cli_sweep.main(
                [
                    "--model",
                    "dummy.cbm",
                    "--sweep",
                    "radius",
                    "--n-steps",
                    "3",
                    "--n-points",
                    "15",
                    "--sigma",
                    "0.0",
                    flag,
                    "--no-plots",
                    "--json-out",
                    str(json_path),
                ]
            )
        assert rc == 0
        payload = json.loads(json_path.read_text(encoding="utf-8"))
        assert payload["fix_b0"] is expected_fix
        pts = payload["sweeps"]["radius"]["points"]
        b0s = np.array([pt["b0_T_m3"] for pt in pts])
        if expected_fix:
            assert np.allclose(b0s, b0s[0], rtol=1e-12)
        else:
            assert b0s[-1] > b0s[0] * 10.0


def test_sigma_zero_flight_and_sweep_no_runtime_warnings(tmp_path: Path) -> None:
    loaded = wrap_predictor(_DummyZeroPredictor(n_features=N_SINGLE_FEATURES))
    with warnings.catch_warnings():
        warnings.simplefilter("error", RuntimeWarning)

        out_flight = tmp_path / "flight_s0"
        json_flight = tmp_path / "flight_s0.json"
        with patch.object(cli_flight, "load_proto_model", return_value=loaded):
            rc1 = cli_flight.main(
                [
                    "--model",
                    "dummy.cbm",
                    "--trajectory",
                    "line",
                    "--n-points",
                    "25",
                    "--sigma",
                    "0.0",
                    "--out-dir",
                    str(out_flight),
                    "--json-out",
                    str(json_flight),
                ]
            )
        assert rc1 == 0
        assert len(list(out_flight.glob("*.png"))) == 4
        d1 = json.loads(json_flight.read_text(encoding="utf-8"))
        assert d1["sigma_T"] == 0.0
        assert np.isfinite(d1["metrics"]["improvement_rms_vs_baseline"])

        out_sweep = tmp_path / "sweep_s0"
        json_sweep = tmp_path / "sweep_s0.json"
        with patch.object(cli_sweep, "load_proto_model", return_value=loaded):
            rc2 = cli_sweep.main(
                [
                    "--model",
                    "dummy.cbm",
                    "--sweep",
                    "all",
                    "--n-steps",
                    "3",
                    "--n-points",
                    "20",
                    "--sigma",
                    "0.0",
                    "--fix-b0",
                    "--out-dir",
                    str(out_sweep),
                    "--json-out",
                    str(json_sweep),
                ]
            )
        assert rc2 == 0
        assert len(list(out_sweep.glob("*.png"))) == 3
        d2 = json.loads(json_sweep.read_text(encoding="utf-8"))
        assert d2["sigma_T"] == 0.0
        assert d2["fix_b0"] is True
    plt.close("all")


def test_sweeps_and_plots_headless(tmp_path: Path) -> None:
    single_loaded = wrap_predictor(_DummyZeroPredictor(n_features=N_SINGLE_FEATURES))
    multi_loaded = wrap_predictor(_DummyZeroPredictor(n_features=N_MULTI_FEATURES))
    traj = build_trajectory("line", n_points=20)
    source = make_solenoid()

    sw_r = run_radius_sweep(single_loaded, [0.03, 0.05], traj, sigma=0.0, seed=1)
    assert sw_r.warning is not None
    assert len(sw_r.points) == 2

    sw_l = run_length_sweep(multi_loaded, [0.06, 0.12], traj, sigma=0.0, seed=2)
    assert sw_l.warning is None
    assert len(sw_l.points) == 2

    sw_d = run_direction_sweep(single_loaded, [35.0, 10.0], source, wall="xz", n_points=20, sigma=0.0, seed=3)
    assert sw_d.warning is None
    assert len(sw_d.points) == 2

    for sw in (sw_r, sw_l, sw_d):
        tbl = format_sweep_table(sw)
        assert "L2 без ML" in tbl
        assert "L∞ с ML" in tbl
        fig = plot_sweep_metrics(sw)
        out = save_figures({f"sweep_{sw.sweep_name}": fig}, tmp_path / "sweeps", close=True)
        assert next(iter(out.values())).stat().st_size > 1000
    plt.close("all")


def test_cli_missing_model_exits_cleanly(tmp_path: Path) -> None:
    missing = tmp_path / "missing.cbm"
    for script in ("scripts/eval_flight_proto.py", "scripts/sweep_proto.py"):
        proc = subprocess.run(
            [sys.executable, str(REPO_ROOT / script), "--model", str(missing), "--no-plots"],
            capture_output=True,
            text=True,
            check=False,
        )
        assert proc.returncode != 0
        assert "Модель не найдена" in proc.stderr


def _train_tiny_catboost(path: Path, n_features: int) -> Path:
    catboost = pytest.importorskip("catboost")
    rng = np.random.default_rng(0)
    X = rng.normal(size=(64, n_features))
    y = rng.normal(scale=0.01, size=(64, 3))
    model = catboost.CatBoostRegressor(
        loss_function="MultiRMSE",
        iterations=8,
        depth=3,
        learning_rate=0.1,
        random_seed=0,
        verbose=False,
        allow_writing_files=False,
    )
    model.fit(X, y)
    path.parent.mkdir(parents=True, exist_ok=True)
    model.save_model(str(path))
    return path


def test_catboost_single_and_multi_cli_end_to_end(tmp_path: Path) -> None:
    single_cbm = _train_tiny_catboost(tmp_path / "single" / "model.cbm", N_SINGLE_FEATURES)
    multi_cbm = _train_tiny_catboost(tmp_path / "multi" / "model_multi.cbm", N_MULTI_FEATURES)

    loaded_single = load_proto_model(single_cbm.parent)
    assert loaded_single.mode == "single"
    assert loaded_single.n_features == N_SINGLE_FEATURES

    loaded_multi = load_proto_model(multi_cbm.parent)
    assert loaded_multi.mode == "multi"
    assert loaded_multi.n_features == N_MULTI_FEATURES

    # CLI 1: eval_flight_proto.py
    flight_out = tmp_path / "flight_out"
    flight_json = tmp_path / "flight.json"
    p1 = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts/eval_flight_proto.py"),
            "--model",
            str(single_cbm.parent),
            "--trajectory",
            "line",
            "--n-points",
            "25",
            "--sigma",
            "1e-9",
            "--out-dir",
            str(flight_out),
            "--json-out",
            str(flight_json),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert p1.returncode == 0, p1.stderr
    assert "ОЦЕНКА ПОЛЁТА" in p1.stdout
    assert flight_json.is_file()
    data1 = json.loads(flight_json.read_text(encoding="utf-8"))
    assert data1["model_mode"] == "single"
    for name in (
        "trajectory_3d_no_ml.png",
        "trajectory_3d_ml.png",
        "abs_error_vs_range.png",
        "rel_error_vs_range.png",
    ):
        assert (flight_out / name).is_file()

    # CLI 2: sweep_proto.py (multi-beacon, --fix-b0)
    sweep_out = tmp_path / "sweep_out"
    sweep_json = tmp_path / "sweep.json"
    p2 = subprocess.run(
        [
            sys.executable,
            str(REPO_ROOT / "scripts/sweep_proto.py"),
            "--model",
            str(multi_cbm),
            "--sweep",
            "all",
            "--n-steps",
            "3",
            "--n-points",
            "20",
            "--sigma",
            "0.0",
            "--fix-b0",
            "--out-dir",
            str(sweep_out),
            "--json-out",
            str(sweep_json),
        ],
        capture_output=True,
        text=True,
        check=False,
    )
    assert p2.returncode == 0, p2.stderr
    assert "СВИП:" in p2.stdout
    assert sweep_json.is_file()
    data2 = json.loads(sweep_json.read_text(encoding="utf-8"))
    assert data2["fix_b0"] is True
    assert set(data2["sweeps"].keys()) == {"radius", "length", "direction"}
    for name in ("sweep_radius.png", "sweep_length.png", "sweep_direction.png"):
        assert (sweep_out / name).is_file()
