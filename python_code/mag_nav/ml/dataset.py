"""Получение обучающих записей из существующего API симулятора."""
from __future__ import annotations

from dataclasses import dataclass
from dataclasses import fields, is_dataclass
from enum import Enum
from typing import Any

import numpy as np
import pandas as pd
from numpy.typing import NDArray

from ..convention import safe_norm
from ..navigation.orientation import RotationMatrix
from ..noise.gaussian import GaussianNoise
from ..signal.ab_params import ab_invariants
from ..sim.scenario import Scenario
from ..sim.trajectory import line, random_first_octant
from ..source.base import MagneticSource
from .config import MLConfig
from .source_factory import make_source

GEOMETRY_FEATURES = ["dip_x", "dip_y", "dip_z", "dip_r", "dip_inv_r", "dip_inv_r2"]
INVARIANT_FEATURES = ["S_aa", "S_bb", "S_ab", "log_S_aa", "log_S_bb"]
RAW_AB_FEATURES = ["a_x", "b_x", "a_y", "b_y", "a_z", "b_z"]
TRUE_COLUMNS = ["true_x", "true_y", "true_z"]
DIP_COLUMNS = ["dip_x", "dip_y", "dip_z"]
DELTA_COLUMNS = ["delta_x", "delta_y", "delta_z"]


def source_descriptor(source: MagneticSource) -> tuple[list[str], NDArray[np.float64]]:
    """Представить параметры источника числовым вектором для условных признаков.

    Схема извлекается из числовых полей конкретного класса. Поэтому для нового
    класса источника работает без изменений ML-кода; в одном эксперименте все
    beacon-группы должны использовать совместимую схему параметров.
    """
    names: list[str] = ["source_dipole_constant"]
    values: list[float] = [float(source.dipole_constant)]
    if is_dataclass(source):
        candidates = [(f.name, getattr(source, f.name)) for f in fields(source)]
    else:
        candidates = sorted(vars(source).items()) if hasattr(source, "__dict__") else []
    for field_name, value in candidates:
        if isinstance(value, Enum) or isinstance(value, (str, bytes, type(None))):
            continue
        if isinstance(value, (bool, int, float, np.number)):
            names.append(f"source_{field_name}")
            values.append(float(value))
        elif isinstance(value, (np.ndarray, list, tuple)):
            array = np.asarray(value)
            if array.dtype.kind not in "iuf" or array.size == 0:
                continue
            for idx, item in enumerate(array.reshape(-1)):
                names.append(f"source_{field_name}_{idx}")
                values.append(float(item))
    return names, np.asarray(values, dtype=np.float64)


def _frame_alignment(rng: np.random.Generator) -> RotationMatrix:
    """Случайная фиксированная ориентация приёмника на одну траекторию."""
    angles = rng.uniform(-np.pi, np.pi, size=3)
    return RotationMatrix.from_euler(*angles)


def generate_dataset(
    *,
    config: MLConfig | None = None,
    n_trajectories: int = 30,
    n_points_per_trajectory: int = 64,
    n_beacons: int = 8,
    r_min: float = 0.12,
    r_max: float = 0.9,
    relative_noise_sigma: float = 0.003,
    n_harmonic: int = 32,
) -> pd.DataFrame:
    """Симулировать траектории и вернуть по одной строке на кадр.

    В режиме ``by_trajectory`` создаётся один фиксированный маяк. В режиме
    ``by_beacon`` создаются независимые конфигурации источника; все траектории
    одного маяка получают одинаковый ``beacon_id``.
    """
    cfg = config or MLConfig()
    if n_trajectories < 3:
        raise ValueError("Для группового сплита нужно не менее 3 траекторий")
    if n_points_per_trajectory < 2:
        raise ValueError("n_points_per_trajectory должен быть >= 2")
    if cfg.split_mode == "by_beacon" and n_beacons < 3:
        raise ValueError("split_mode='by_beacon' требует как минимум 3 маяка")
    if r_min <= 0 or r_max <= r_min:
        raise ValueError("Требуется 0 < r_min < r_max")
    if relative_noise_sigma < 0:
        raise ValueError("relative_noise_sigma не может быть отрицательным")

    seed_sequence = np.random.SeedSequence(cfg.random_seed)
    child_seeds = seed_sequence.spawn(max(1, n_beacons * n_trajectories))
    child_idx = 0
    beacon_count = n_beacons if cfg.split_mode == "by_beacon" else 1
    records: list[dict[str, Any]] = []
    descriptor_schema: list[str] | None = None

    for beacon_idx in range(beacon_count):
        source = make_source(beacon_idx, cfg.random_seed)
        desc_names, desc_values = source_descriptor(source)
        if descriptor_schema is None:
            descriptor_schema = desc_names
        elif desc_names != descriptor_schema:
            raise ValueError(
                "SOURCE_FACTORY создал несовместимые схемы параметров маяка. "
                "Все источники в одном запуске должны иметь одинаковый набор числовых полей."
            )

        # Повторяем конфигурацию источника между траекториями этого маяка.
        for trajectory_idx in range(n_trajectories):
            rng = np.random.default_rng(child_seeds[child_idx])
            child_idx += 1
            endpoints_rel = random_first_octant(
                2, r_min, r_max, rng=rng, origin=np.zeros(3, dtype=np.float64)
            )
            rel_trajectory = line(
                endpoints_rel[0], endpoints_rel[1], n_points_per_trajectory
            )
            world_trajectory = rel_trajectory + np.asarray(source.origin, dtype=np.float64).reshape(3)
            rotation = _frame_alignment(rng)
            noise = (
                GaussianNoise(sigma=relative_noise_sigma, relative=True)
                if relative_noise_sigma > 0
                else None
            )
            sample_seed = int(rng.integers(0, np.iinfo(np.int32).max))
            sim = Scenario(
                source=source,
                trajectory=world_trajectory,
                noise=noise,
                inject_at="ab" if noise is not None else "none",
                frame_alignment=rotation,
                seed=sample_seed,
                n_harmonic=n_harmonic,
            ).run()

            a = np.asarray(sim.a_meas, dtype=np.float64)
            b = np.asarray(sim.b_meas, dtype=np.float64)
            inv = ab_invariants(a, b)
            p_true = np.asarray(sim.true_positions, dtype=np.float64)
            p_dip = np.asarray(sim.estimated_positions, dtype=np.float64)
            r_true = safe_norm(p_true, axis=-1)
            r_dip = safe_norm(p_dip, axis=-1)
            ab_alternating = np.stack(
                [a[:, 0], b[:, 0], a[:, 1], b[:, 1], a[:, 2], b[:, 2]], axis=-1
            )
            trajectory_id = f"traj-b{beacon_idx:04d}-{trajectory_idx:05d}"
            beacon_id = f"beacon-{beacon_idx:04d}"
            for sample_idx in range(n_points_per_trajectory):
                p_t, p_d = p_true[sample_idx], p_dip[sample_idx]
                delta = p_t - p_d
                row: dict[str, Any] = {
                    "trajectory_id": trajectory_id,
                    "beacon_id": beacon_id,
                    "sample_idx": sample_idx,
                    "source_type": type(source).__name__,
                    "solver_valid": bool(sim.valid[sample_idx]),
                    "solver_reason": int(sim.solution.reasons[sample_idx]),
                    "solver_r": float(sim.solution.r[sample_idx]),
                    "solver_uvw_norm": float(sim.solution.uvw_norm[sample_idx]),
                    "true_x": p_t[0], "true_y": p_t[1], "true_z": p_t[2],
                    "dip_x": p_d[0], "dip_y": p_d[1], "dip_z": p_d[2],
                    "dip_r": r_dip[sample_idx],
                    "dip_inv_r": 1.0 / (r_dip[sample_idx] + cfg.eps),
                    "dip_inv_r2": 1.0 / (r_dip[sample_idx] ** 2 + cfg.eps),
                    "r_true": r_true[sample_idx],
                    "r_dip": r_dip[sample_idx],
                    "delta_x": delta[0], "delta_y": delta[1], "delta_z": delta[2],
                    "S_aa": inv.asq[sample_idx],
                    "S_bb": inv.bsq[sample_idx],
                    "S_ab": inv.ab[sample_idx],
                    "log_S_aa": np.log(max(float(inv.asq[sample_idx]), cfg.eps)),
                    "log_S_bb": np.log(max(float(inv.bsq[sample_idx]), cfg.eps)),
                    "a_x": ab_alternating[sample_idx, 0],
                    "b_x": ab_alternating[sample_idx, 1],
                    "a_y": ab_alternating[sample_idx, 2],
                    "b_y": ab_alternating[sample_idx, 3],
                    "a_z": ab_alternating[sample_idx, 4],
                    "b_z": ab_alternating[sample_idx, 5],
                }
                for name, value in zip(desc_names, desc_values, strict=True):
                    row[name] = float(value)
                records.append(row)

    return pd.DataFrame.from_records(records)


@dataclass
class FeatureExtractor:
    """Сборка векторов X/Y и временных окон строго внутри траектории."""

    config: MLConfig

    @property
    def frame_feature_columns(self) -> list[str]:
        columns = GEOMETRY_FEATURES.copy()
        if self.config.use_invariants:
            columns.extend(INVARIANT_FEATURES)
        if self.config.use_raw_ab:
            columns.extend(RAW_AB_FEATURES)
        return columns

    def transform(
        self,
        raw_frame: pd.DataFrame,
        eligible_frame: pd.DataFrame,
    ) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64], pd.DataFrame, list[str]]:
        """Вернуть ``X, Y, sample_weight, aligned_rows, feature_names``.

        ``raw_frame`` нужен для построения истории без склеивания временных
        разрывов, созданных фильтрами. ``eligible_frame`` содержит только
        точки, разрешённые для использования в качестве target.
        """
        frame_cols = self.frame_feature_columns
        absent = sorted(set(frame_cols) - set(raw_frame.columns))
        if absent:
            raise ValueError(f"В датасете отсутствуют признаки: {absent}")
        if self.config.include_beacon_params:
            beacon_cols = sorted(
                [
                    c for c in raw_frame.columns
                    if c.startswith("source_") and pd.api.types.is_numeric_dtype(raw_frame[c])
                ],
                key=lambda s: (s.split("_")[-1].isdigit(), s),
            )
        else:
            beacon_cols = []

        x_rows: list[NDArray[np.float64]] = []
        y_rows: list[NDArray[np.float64]] = []
        weight_rows: list[float] = []
        metadata_rows: list[pd.Series] = []
        feature_names = [f"t{offset}_{name}" for offset in range(self.config.window_size) for name in frame_cols]
        feature_names.extend(beacon_cols)

        eligible_keys = set(
            zip(eligible_frame["trajectory_id"].astype(str), eligible_frame["sample_idx"].astype(int))
        )
        for trajectory_id, sequence in raw_frame.groupby("trajectory_id", sort=False):
            sequence = sequence.sort_values("sample_idx", kind="stable").reset_index(drop=True)
            indices = sequence["sample_idx"].astype(int).to_numpy()
            by_idx = {int(idx): sequence.iloc[pos] for pos, idx in enumerate(indices)}
            sequence_features = sequence[frame_cols].to_numpy(dtype=np.float64)
            finite_rows = np.all(np.isfinite(sequence_features), axis=1)
            valid_rows = sequence.get("solver_valid", pd.Series(True, index=sequence.index)).to_numpy(bool)
            acceptable_first = np.flatnonzero(finite_rows & valid_rows)
            if acceptable_first.size == 0:
                acceptable_first = np.flatnonzero(finite_rows)
            if acceptable_first.size == 0:
                continue
            first_valid_idx = int(indices[acceptable_first[0]])
            for pos, row in sequence.iterrows():
                sample_idx = int(row["sample_idx"])
                if (str(trajectory_id), sample_idx) not in eligible_keys:
                    continue
                if self.config.padding == "drop" and sample_idx < self.config.window_size - 1:
                    continue
                frame_window: list[float] = []
                for offset in range(self.config.window_size):
                    wanted = sample_idx - offset
                    if wanted < int(indices[0]):
                        if self.config.padding == "drop":
                            raise RuntimeError("padding='drop' не должен собирать неполное окно")
                        wanted = first_valid_idx
                    hist_row = by_idx.get(wanted)
                    if hist_row is None or not np.all(np.isfinite(hist_row[frame_cols].to_numpy(dtype=float))):
                        # Не подставляем NaN в модель: используем ближайший предыдущий
                        # кадр с конечной геометрией либо первый конечный кадр траектории.
                        previous = [int(idx) for idx in indices if idx <= wanted]
                        hist_row = None
                        for prev_idx in reversed(previous):
                            candidate = by_idx[prev_idx]
                            if np.all(np.isfinite(candidate[frame_cols].to_numpy(dtype=float))):
                                hist_row = candidate
                                break
                        if hist_row is None:
                            hist_row = by_idx[first_valid_idx]
                    frame_window.extend(hist_row[frame_cols].to_numpy(dtype=np.float64).tolist())
                if beacon_cols:
                    frame_window.extend(row[beacon_cols].to_numpy(dtype=np.float64).tolist())
                x_rows.append(np.asarray(frame_window, dtype=np.float64))
                p_true = row[TRUE_COLUMNS].to_numpy(dtype=np.float64)
                p_dip = row[DIP_COLUMNS].to_numpy(dtype=np.float64)
                delta = p_true - p_dip
                if self.config.target_mode == "relative":
                    delta = delta / max(float(row["r_dip"]), self.config.eps)
                y_rows.append(delta)
                radius = max(float(row["r_dip"]), self.config.eps)
                weight_rows.append(radius ** (-self.config.sample_weight_alpha))
                metadata_rows.append(row)

        if not x_rows:
            raise ValueError("После фильтрации и построения окон не осталось обучающих примеров")
        X = np.asarray(x_rows, dtype=np.float64)
        Y = np.asarray(y_rows, dtype=np.float64)
        weights = np.asarray(weight_rows, dtype=np.float64)
        aligned = pd.DataFrame(metadata_rows).reset_index(drop=True)
        return X, Y, weights, aligned, feature_names
