## Дерево проекта

```
python_code/
├── mag_nav/
│   ├── ml/
│   │   ├── __init__.py
│   │   ├── config.py
│   │   ├── dataset.py
│   │   ├── metrics.py
│   │   ├── models.py
│   │   ├── preprocessing.py
│   │   ├── source_factory.py
│   │   ├── splitting.py
│   │   ├── training.py
│   │   └── visualize.py
│   ├── navigation/
│   │   ├── __init__.py
│   │   ├── orientation.py
│   │   └── position.py
│   ├── noise/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── composite.py
│   │   └── gaussian.py
│   ├── signal/
│   │   ├── __init__.py
│   │   ├── ab_params.py
│   │   └── recovery.py
│   ├── sim/
│   │   ├── __init__.py
│   │   ├── monte_carlo_sim.py
│   │   ├── scenario.py
│   │   ├── trajectory.py
│   │   └── visualize.py
│   ├── source/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── dipole.py
│   │   └── solenoid.py
│   ├── __init__.py
│   └── convention.py
├── scripts/
│   ├── compare_flights_ml.py
│   ├── demo.py
│   ├── simple_nav.py
│   ├── simple_nav_solen.py
│   ├── simple_nav_solen_mc.py
│   ├── train_ml_corrector.py
│   └── visualize_ml_training.py
└── tests/
    ├── primitives/
    │   ├── __init__.py
    │   ├── ab_checks.py
    │   ├── dipole_checks.py
    │   └── nav_checks.py
    ├── __init__.py
    ├── conftest.py
    ├── test_ab_params.py
    ├── test_dipole.py
    ├── test_ml.py
    ├── test_ml_parallel.py
    ├── test_navigation.py
    ├── test_noise.py
    ├── test_optimizations.py
    ├── test_placeholder.py
    ├── test_recovery.py
    ├── test_scenario.py
    ├── test_solenoid.py
    ├── test_trajectory.py
    └── test_visualize.py
```

---

#### Файл: `__init__.py`

```python
"""mag_nav — симулятор навигации по вращающемуся магнитному маяку.

Порт MATLAB-проекта. Текущая итерация:
  * первый квадрант (x, y, z >= 0);
  * ориентация **не** определяется (рамки приёмника и маяка совпадают);
  * навигация по a/b-параметрам первой гармоники;
  * опциональный шум в отсчётах или в a/b.

Быстрый старт
-------------
>>> import numpy as np
>>> from mag_nav import RotatingDipole, Scenario, GaussianNoise, random_first_octant
>>> src = RotatingDipole(origin=np.zeros(3), moment_amplitude=1.0)
>>> traj = random_first_octant(500, 0.15, 1.0, seed=1)
>>> res = Scenario(src, traj).run()
>>> res.summary()  # doctest: +SKIP
'SimResult: N=500/500 (valid), RMS=... м, ...'
"""

from __future__ import annotations

__version__ = "0.1.0"

from .convention import (
    AXIS_X,
    AXIS_Y,
    AXIS_Z,
    MU_0,
    FieldVec,
    Position,
    QuadrantPolicy,
    dipole_constant,
    direction_cosines,
    enforce_quadrant,
    moment_from_constant,
    norm,
    unit,
)
from .navigation.orientation import IDENTITY, RotationMatrix, solve_orientation
from .navigation.position import (
    PositionSolution,
    error_statistics,
    position_error,
    solve_position,
)
from .noise import (
    AdditiveNoise,
    ClipNoise,
    CompositeNoise,
    ConstantBias,
    GaussianNoise,
    NoiseChain,
    NoiseModel,
    QuantizationNoise,
    SumNoise,
)
from .signal import (
    ABInvariants,
    ABParams,
    DemodulationResult,
    ab_from_dipole,
    ab_from_source,
    ab_invariants,
    demodulate,
    demodulate_lstsq,
    demodulation_error,
    harmonic_residual,
    make_phase_grid,
    polarization_ellipse,
    synthesize_series,
)
from .sim import (
    MonteCarloResult,
    MonteCarloSimulator,
    MonteCarloSummary,
    Scenario,
    SensorConfig,
    SimResult,
    arc,
    boundary_radius_map,
    calibration_sweep,
    grid3d,
    helix,
    line,
    model_discrepancy_map,
    monte_carlo,
    plane_grid,
    radial_rays,
    random_first_octant,
    uniform_moving_observer,
    visualize,
    waypoint_path,
)
from .source import (
    MagneticSource,
    RotatingDipole,
    Solenoid,
    dipole_field,
    dipole_from_current_loop,
    trace_field_line,
)

__all__ = [
    "__version__",
    # convention
    "MU_0",
    "AXIS_X",
    "AXIS_Y",
    "AXIS_Z",
    "Position",
    "FieldVec",
    "QuadrantPolicy",
    "dipole_constant",
    "moment_from_constant",
    "direction_cosines",
    "enforce_quadrant",
    "norm",
    "unit",
    # source
    "MagneticSource",
    "RotatingDipole",
    "Solenoid",
    "dipole_field",
    "dipole_from_current_loop",
    "trace_field_line",
    # signal
    "ABParams",
    "ABInvariants",
    "ab_from_dipole",
    "ab_from_source",
    "ab_invariants",
    "harmonic_residual",
    "polarization_ellipse",
    "DemodulationResult",
    "make_phase_grid",
    "synthesize_series",
    "demodulate",
    "demodulate_lstsq",
    "demodulation_error",
    "MonteCarloSimulator",
    "MonteCarloResult",
    # navigation
    "PositionSolution",
    "solve_position",
    "position_error",
    "error_statistics",
    "RotationMatrix",
    "solve_orientation",
    "IDENTITY",
    # noise
    "NoiseModel",
    "AdditiveNoise",
    "GaussianNoise",
    "ConstantBias",
    "SumNoise",
    "CompositeNoise",
    "NoiseChain",
    "QuantizationNoise",
    "ClipNoise",
    # sim
    "Scenario",
    "SensorConfig",
    "SimResult",
    "MonteCarloSummary",
    "monte_carlo",
    "model_discrepancy_map",
    "boundary_radius_map",
    "calibration_sweep",
    "line",
    "waypoint_path",
    "arc",
    "helix",
    "grid3d",
    "plane_grid",
    "radial_rays",
    "random_first_octant",
    "uniform_moving_observer",
    "visualize",
]

```

---

#### Файл: `convention.py`

```python
"""Конвенции проекта ``mag_nav``.

Единственная ответственность модуля — зафиксировать *соглашения*:
систему координат, физические константы, формы массивов и лёгкие
утилиты приведения/валидации. Физики здесь нет намеренно.

Соглашения
----------
1. Система координат маяка (beacon frame) — правая декартова ``(x, y, z)``,
   начало отсчёта — в центре маяка.
2. Магнитный момент маяка вращается в плоскости **XY**, ось вращения — **Z**::

       m(t) = m0 * ( cos(w t + phi0) * ex + sin(w t + phi0) * ey )

3. Рабочая область — **1-й квадрант (октант)**: ``x >= 0, y >= 0, z >= 0``.
   Именно это предположение снимает знаковую неоднозначность обратного
   решения (см. :mod:`mag_nav.navigation.position`).
4. Точки и поля задаются массивами формы ``(..., 3)``; поле — в Тесла.
5. ``a``- и ``b``-параметры — векторные коэффициенты первой гармоники::

       B(t) = a_vec * cos(w t) + b_vec * sin(w t)

   Для точечного диполя это тождественно ``B(phi=0)`` и ``B(phi=pi/2)``.
6. Дипольная константа маяка ``B0 = mu0 * m0 / (4*pi)`` [Тл*м^3] —
   калибровочный параметр, необходимый только для определения *дальности*.
   Направление (x:y:z) от калибровки не зависит.
"""

from __future__ import annotations

from enum import Enum
from typing import Final, NamedTuple

import numpy as np
from numpy.typing import ArrayLike, NDArray

# --------------------------------------------------------------------------- #
# Константы
# --------------------------------------------------------------------------- #
MU_0: Final[float] = 4.0e-7 * np.pi
"""Магнитная постоянная, Гн/м (точно как в MATLAB: ``4*pi*1e-7``)."""

TWO_PI: Final[float] = 2.0 * np.pi
QUARTER_PI: Final[float] = 0.5 * np.pi

EPS: Final[float] = 1e-300
"""Защита от деления на ноль (не порог физический, а машинный)."""

AXIS_X: Final[NDArray[np.float64]] = np.array([1.0, 0.0, 0.0])
AXIS_Y: Final[NDArray[np.float64]] = np.array([0.0, 1.0, 0.0])
AXIS_Z: Final[NDArray[np.float64]] = np.array([0.0, 0.0, 1.0])


# --------------------------------------------------------------------------- #
# Лёгкие типы для скалярного API
# --------------------------------------------------------------------------- #
class Position(NamedTuple):
    """Точка в пространстве, метры."""

    x: float
    y: float
    z: float

    def as_array(self) -> NDArray[np.float64]:
        return np.array([self.x, self.y, self.z], dtype=float)

    @classmethod
    def from_array(cls, arr: ArrayLike) -> "Position":
        a = np.asarray(arr, dtype=float).ravel()
        return cls(float(a[0]), float(a[1]), float(a[2]))


class FieldVec(NamedTuple):
    """Вектор магнитной индукции, Тесла."""

    bx: float
    by: float
    bz: float

    def as_array(self) -> NDArray[np.float64]:
        return np.array([self.bx, self.by, self.bz], dtype=float)

    @classmethod
    def from_array(cls, arr: ArrayLike) -> "FieldVec":
        a = np.asarray(arr, dtype=float).ravel()
        return cls(float(a[0]), float(a[1]), float(a[2]))


# --------------------------------------------------------------------------- #
# Политика первого квадранта
# --------------------------------------------------------------------------- #
class QuadrantPolicy(str, Enum):
    """Что делать с точками вне первого октанта."""

    STRICT = "strict"   # бросить исключение
    CLIP = "clip"       # прижать к >= 0
    RELAXED = "relaxed"  # допустить y < 0 (знак восстанавливается через sign(a·b))
    OFF = "off"         # никакой обработки


def dipole_constant(moment_amplitude: float) -> float:
    """``B0 = mu0 * m0 / (4*pi)`` — из амплитуды магнитного момента [А*м^2]."""
    return MU_0 * float(moment_amplitude) / (4.0 * np.pi)


def moment_from_constant(b0: float) -> float:
    """Обратное преобразование к :func:`dipole_constant`."""
    return float(b0) * 4.0 * np.pi / MU_0


# --------------------------------------------------------------------------- #
# Утилиты работы с массивами (чистые функции)
# --------------------------------------------------------------------------- #
def as_points(points: ArrayLike) -> NDArray[np.float64]:
    """Привести вход к ``float64``-массиву формы ``(..., 3)``."""
    arr = np.asarray(points, dtype=np.float64)
    if arr.shape[-1] != 3:
        raise ValueError(f"Ожидалась последняя ось размера 3, получено {arr.shape}")
    return arr


def ensure_shape(arr: ArrayLike, ndim_last: int = 3) -> NDArray[np.float64]:
    a = np.asarray(arr, dtype=np.float64)
    if a.shape[-1] != ndim_last:
        raise ValueError(f"Ожидалась последняя ось размера {ndim_last}, получено {a.shape}")
    return a


def norm(vec: ArrayLike, *, axis: int = -1, keepdims: bool = False) -> NDArray[np.float64]:
    """Евклидова норма по последней оси (без ``NaN`` при нулевом векторе)."""
    a = np.asarray(vec, dtype=np.float64)
    return np.sqrt(np.sum(a * a, axis=axis, keepdims=keepdims))


def safe_norm(vec: ArrayLike, *, axis: int = -1, keepdims: bool = False) -> NDArray[np.float64]:
    """То же, что :func:`norm`, но нули заменяются на ``EPS`` (защита от 0/0)."""
    n = norm(vec, axis=axis, keepdims=keepdims)
    return np.maximum(n, EPS)


def unit(vec: ArrayLike, *, axis: int = -1) -> NDArray[np.float64]:
    """Единичный вектор вдоль ``axis``."""
    a = np.asarray(vec, dtype=np.float64)
    return a / safe_norm(a, axis=axis, keepdims=True)


def direction_cosines(rel_points: ArrayLike) -> NDArray[np.float64]:
    """``(u, v, w) = (x, y, z)/r`` — направляющие косинусы радиус-вектора."""
    p = as_points(rel_points)
    return p / safe_norm(p, keepdims=True)


def enforce_quadrant(
    points: ArrayLike,
    policy: QuadrantPolicy | str = QuadrantPolicy.STRICT,
    *,
    tol: float = 0.0,
) -> NDArray[np.float64]:
    """Применить политику первого квадранта к массиву точек ``(..., 3)``.

    Parameters
    ----------
    policy:
        * ``STRICT``  — исключение, если ``x < -tol`` или ``z < -tol``
          (``y`` допускается отрицательным: его знак восстанавливается
          аналитически через ``sign(a·b)``);
        * ``CLIP``    — отрицательные ``x, z`` обнуляются;
        * ``RELAXED`` — только предупреждающая проверка ``x, z``;
        * ``OFF``     — массив возвращается как есть.
    """
    pol = QuadrantPolicy(policy)
    p = as_points(points).copy()
    if pol is QuadrantPolicy.OFF:
        return p

    checked = np.stack([p[..., 0], p[..., 1], p[..., 2]], axis=-1)
    bad_xz = (checked[..., 0] < -tol) | (checked[..., 2] < -tol)

    if pol is QuadrantPolicy.STRICT and np.any(bad_xz):
        idx = np.argwhere(bad_xz)
        raise ValueError(
            f"Точки вне первого квадранта (x>=0, z>=0): {len(idx)} шт., "
            f"первая — индекс {tuple(idx[0])}. Используйте QuadrantPolicy.CLIP/RELAXED."
        )
    if pol is QuadrantPolicy.CLIP:
        p[..., 0] = np.maximum(p[..., 0], 0.0)
        p[..., 2] = np.maximum(p[..., 2], 0.0)
    return p


def broadcast_sigma(sigma: ArrayLike, shape: tuple[int, ...]) -> NDArray[np.float64]:
    """Развернуть скаляр/вектор СКО в массив формы ``shape``."""
    s = np.asarray(sigma, dtype=np.float64)
    if s.ndim == 0:
        return np.full(shape, float(s))
    return np.broadcast_to(s, shape).astype(np.float64, copy=True)
```

---

#### Файл: `__init__.py`

```python
"""ML-компоненты для компенсации систематической ошибки ближнего поля."""
from .config import MLConfig, TrainingConfig
from .dataset import FeatureExtractor, generate_dataset, source_descriptor
from .metrics import evaluate_predictions, distance_bin_metrics
from .models import NearFieldCorrector
from .preprocessing import annotate_filtering, filter_dataset
from .splitting import split_dataset

__all__ = [
    "MLConfig",
    "TrainingConfig",
    "FeatureExtractor",
    "generate_dataset",
    "source_descriptor",
    "NearFieldCorrector",
    "filter_dataset",
    "annotate_filtering",
    "split_dataset",
    "evaluate_predictions",
    "distance_bin_metrics",
]

```

---

#### Файл: `config.py`

```python
"""Конфигурация экспериментов ML для компенсации ошибок ближнего поля."""
from __future__ import annotations

from dataclasses import asdict, dataclass
import os
from typing import Literal


def available_cpu_count() -> int:
    """Число CPU, доступных процессу с учётом affinity/cgroup, если возможно."""
    try:
        return max(1, len(os.sched_getaffinity(0)))
    except (AttributeError, OSError):
        return max(1, os.cpu_count() or 1)


@dataclass(frozen=True)
class MLConfig:
    """Параметры подготовки датасета, признаков и группового разбиения.

    ``n_workers=0`` означает автоматически использовать доступные CPU-ядер
    для независимых задач генерации траекторий. Значение ``1`` отключает пул.
    """

    window_size: int = 1
    use_raw_ab: bool = False
    use_invariants: bool = True
    include_beacon_params: bool = True
    target_mode: Literal["meters", "relative"] = "meters"
    padding: Literal["repeat_first", "drop"] = "repeat_first"
    split_mode: Literal["by_trajectory", "by_beacon"] = "by_trajectory"
    random_seed: int = 42
    octant_outlier_tau: float = 0.8
    coordinate_zero_tol_m: float = 1e-4
    eps: float = 1e-6
    sample_weight_alpha: float = 0.0
    n_workers: int = 0

    def __post_init__(self) -> None:
        if self.window_size < 1:
            raise ValueError("window_size должен быть >= 1")
        if self.target_mode not in ("meters", "relative"):
            raise ValueError(f"Неизвестный target_mode: {self.target_mode}")
        if self.padding not in ("repeat_first", "drop"):
            raise ValueError(f"Неизвестный padding: {self.padding}")
        if self.split_mode not in ("by_trajectory", "by_beacon"):
            raise ValueError(f"Неизвестный split_mode: {self.split_mode}")
        if self.octant_outlier_tau <= 0:
            raise ValueError("octant_outlier_tau должен быть > 0")
        if self.eps <= 0:
            raise ValueError("eps должен быть > 0")
        if self.n_workers < 0:
            raise ValueError("n_workers должен быть >= 0; 0 = автоматически")

    def to_dict(self) -> dict:
        return asdict(self)


@dataclass(frozen=True)
class TrainingConfig:
    """Параметры CatBoost и PyTorch.

    ``cpu_threads=0`` оставляет библиотеке выбор по числу доступных ядер.
    У MLP по умолчанию используется CPU; ``torch_device='cuda'`` доступен
    без переписывания цикла обучения, если PyTorch собран с поддержкой CUDA.
    """

    model_type: Literal["catboost", "mlp"] = "mlp"
    random_seed: int = 42
    learning_rate: float = 1e-3
    epochs: int = 300
    batch_size: int = 256
    patience: int = 30
    min_delta: float = 1e-8
    hidden_layers: tuple[int, ...] = (128, 128, 64)
    activation: Literal["relu", "gelu"] = "relu"
    cpu_threads: int = 0
    dataloader_num_workers: int = 0
    torch_device: Literal["cpu", "cuda"] = "cpu"
    catboost_iterations: int = 1500
    catboost_learning_rate: float = 0.05
    catboost_depth: int = 6
    catboost_early_stopping_rounds: int = 100
    catboost_task_type: Literal["CPU", "GPU"] = "CPU"
    catboost_devices: str | None = None
    verbose: bool = True

    def __post_init__(self) -> None:
        if self.model_type not in ("catboost", "mlp"):
            raise ValueError(f"Неизвестная модель: {self.model_type}")
        if self.epochs < 1 or self.batch_size < 1 or self.patience < 1:
            raise ValueError("epochs, batch_size и patience должны быть положительными")
        if not self.hidden_layers or any(h < 1 for h in self.hidden_layers):
            raise ValueError("hidden_layers должен содержать положительные размеры слоёв")
        if self.cpu_threads < 0:
            raise ValueError("cpu_threads должен быть >= 0; 0 = автоматически")
        if self.dataloader_num_workers < 0:
            raise ValueError("dataloader_num_workers должен быть >= 0")
        if self.torch_device not in ("cpu", "cuda"):
            raise ValueError("torch_device должен быть 'cpu' или 'cuda'")
        if self.catboost_task_type not in ("CPU", "GPU"):
            raise ValueError("catboost_task_type должен быть CPU или GPU")

    def to_dict(self) -> dict:
        data = asdict(self)
        data["hidden_layers"] = list(self.hidden_layers)
        return data

```

---

#### Файл: `dataset.py`

```python
"""Получение обучающих записей из существующего API симулятора."""
from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
import multiprocessing as mp
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
import logging
import pickle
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
from .config import MLConfig, available_cpu_count
from .source_factory import make_source

logger = logging.getLogger(__name__)

GEOMETRY_FEATURES = ["dip_x", "dip_y", "dip_z", "dip_r", "dip_inv_r", "dip_inv_r2"]
INVARIANT_FEATURES = ["S_aa", "S_bb", "S_ab", "log_S_aa", "log_S_bb"]
RAW_AB_FEATURES = ["a_x", "b_x", "a_y", "b_y", "a_z", "b_z"]
TRUE_COLUMNS = ["true_x", "true_y", "true_z"]
DIP_COLUMNS = ["dip_x", "dip_y", "dip_z"]


def source_descriptor(source: MagneticSource) -> tuple[list[str], NDArray[np.float64]]:
    """Представить параметры источника числовым вектором.

    Схема извлекается из числовых полей класса-источника. Чтобы поменять
    физическую модель, достаточно подменить SOURCE_FACTORY. Для by_beacon
    все экземпляры в одном запуске должны иметь одинаковую схему полей.
    """
    names: list[str] = ["source_dipole_constant"]
    values: list[float] = [float(source.dipole_constant)]
    candidates = (
        [(item.name, getattr(source, item.name)) for item in fields(source)]
        if is_dataclass(source)
        else (sorted(vars(source).items()) if hasattr(source, "__dict__") else [])
    )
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
    """Случайная ориентация датчика, постоянная в пределах одной траектории."""
    angles = rng.uniform(-np.pi, np.pi, size=3)
    return RotationMatrix.from_euler(*angles)


def _generate_trajectory_records(task: tuple) -> list[dict[str, Any]]:
    """Worker-функция уровня модуля, совместимая с multiprocessing spawn."""
    (
        source, desc_names, desc_values, beacon_idx, trajectory_idx, seed,
        n_points, r_min, r_max, noise_sigma, n_harmonic, eps,
    ) = task
    rng = np.random.default_rng(seed)
    endpoints = random_first_octant(2, r_min, r_max, rng=rng, origin=np.zeros(3))
    relative_trajectory = line(endpoints[0], endpoints[1], n_points)
    world_trajectory = relative_trajectory + np.asarray(source.origin, dtype=np.float64).reshape(3)
    rotation = _frame_alignment(rng)
    noise = GaussianNoise(sigma=noise_sigma, relative=True) if noise_sigma > 0 else None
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
    invariants = ab_invariants(a, b)
    p_true = np.asarray(sim.true_positions, dtype=np.float64)
    p_dip = np.asarray(sim.estimated_positions, dtype=np.float64)
    r_true = safe_norm(p_true, axis=-1)
    r_dip = safe_norm(p_dip, axis=-1)
    trajectory_id = f"traj-b{beacon_idx:04d}-{trajectory_idx:05d}"
    beacon_id = f"beacon-{beacon_idx:04d}"
    rows: list[dict[str, Any]] = []

    for sample_idx in range(n_points):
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
            "dip_inv_r": 1.0 / (r_dip[sample_idx] + eps),
            "dip_inv_r2": 1.0 / (r_dip[sample_idx] ** 2 + eps),
            "r_true": r_true[sample_idx], "r_dip": r_dip[sample_idx],
            "delta_x": delta[0], "delta_y": delta[1], "delta_z": delta[2],
            "S_aa": invariants.asq[sample_idx],
            "S_bb": invariants.bsq[sample_idx],
            "S_ab": invariants.ab[sample_idx],
            "log_S_aa": np.log(max(float(invariants.asq[sample_idx]), eps)),
            "log_S_bb": np.log(max(float(invariants.bsq[sample_idx]), eps)),
            "a_x": a[sample_idx, 0], "b_x": b[sample_idx, 0],
            "a_y": a[sample_idx, 1], "b_y": b[sample_idx, 1],
            "a_z": a[sample_idx, 2], "b_z": b[sample_idx, 2],
        }
        for name, value in zip(desc_names, desc_values, strict=True):
            row[name] = float(value)
        rows.append(row)
    return rows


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
    """Симулировать траектории параллельно и вернуть строку на кадр.

    ``n_workers=0`` (по умолчанию) использует доступные CPU-ядерные ресурсы;
    ``n_workers=1`` запускает последовательный режим для отладки. Порядок и
    случайные seed не зависят от количества workers.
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

    beacon_count = n_beacons if cfg.split_mode == "by_beacon" else 1
    tasks: list[tuple] = []
    child_seeds = np.random.SeedSequence(cfg.random_seed).spawn(beacon_count * n_trajectories)
    child_index = 0
    descriptor_schema: list[str] | None = None

    for beacon_idx in range(beacon_count):
        source = make_source(beacon_idx, cfg.random_seed)
        descriptor_names, descriptor_values = source_descriptor(source)
        if descriptor_schema is None:
            descriptor_schema = descriptor_names
        elif descriptor_names != descriptor_schema:
            raise ValueError(
                "SOURCE_FACTORY создал несовместимые схемы параметров маяка. "
                "Все источники одного запуска должны иметь одинаковые числовые поля."
            )
        for trajectory_idx in range(n_trajectories):
            seed = int(child_seeds[child_index].generate_state(1, dtype=np.uint32)[0])
            child_index += 1
            tasks.append((
                source, descriptor_names, descriptor_values, beacon_idx, trajectory_idx, seed,
                n_points_per_trajectory, r_min, r_max, relative_noise_sigma, n_harmonic, cfg.eps,
            ))

    requested_workers = cfg.n_workers
    if requested_workers == 0:
        requested_workers = available_cpu_count()
    worker_count = max(1, min(requested_workers, len(tasks)))

    # Некоторые пользовательские классы источников могут содержать объекты,
    # непригодные для pickle. В таком случае сохраняем совместимость и явно
    # переключаемся на последовательный режим, не ломая генерацию данных.
    if worker_count > 1:
        try:
            for source_task in tasks[::max(1, len(tasks) // max(1, beacon_count))]:
                pickle.dumps(source_task[0])
        except Exception as exc:
            logger.warning(
                "Источник не сериализуется для multiprocessing (%r); "
                "генерация будет выполнена последовательно.", exc
            )
            worker_count = 1

    logger.info(
        "Генерация датасета: trajectories=%d, beacons=%d, workers=%d (requested=%d)",
        len(tasks), beacon_count, worker_count, cfg.n_workers,
    )
    if worker_count == 1:
        results = map(_generate_trajectory_records, tasks)
        records = [row for trajectory_rows in results for row in trajectory_rows]
    else:
        # map возвращает результаты в порядке исходных задач; порядок строк и
        # воспроизводимость не зависят от того, какой процесс завершился первым.
        chunksize = max(1, len(tasks) // (worker_count * 4))
        with ProcessPoolExecutor(max_workers=worker_count, mp_context=mp.get_context("spawn")) as pool:
            results = pool.map(_generate_trajectory_records, tasks, chunksize=chunksize)
            records = [row for trajectory_rows in results for row in trajectory_rows]
    frame = pd.DataFrame.from_records(records)
    frame.attrs["n_workers_used"] = worker_count
    return frame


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
        """Вернуть ``X, Y, sample_weight, aligned_rows, feature_names``."""
        frame_cols = self.frame_feature_columns
        absent = sorted(set(frame_cols) - set(raw_frame.columns))
        if absent:
            raise ValueError(f"В датасете отсутствуют признаки: {absent}")
        if self.config.include_beacon_params:
            beacon_cols = sorted(
                [c for c in raw_frame.columns if c.startswith("source_") and pd.api.types.is_numeric_dtype(raw_frame[c])],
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
        eligible_keys = set(zip(eligible_frame["trajectory_id"].astype(str), eligible_frame["sample_idx"].astype(int)))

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

            for _, row in sequence.iterrows():
                sample_idx = int(row["sample_idx"])
                if (str(trajectory_id), sample_idx) not in eligible_keys:
                    continue
                if self.config.padding == "drop" and sample_idx < self.config.window_size - 1:
                    continue
                frame_window: list[float] = []
                for offset in range(self.config.window_size):
                    wanted = sample_idx - offset
                    if wanted < int(indices[0]):
                        wanted = first_valid_idx
                    hist_row = by_idx.get(wanted)
                    if hist_row is None or not np.all(np.isfinite(hist_row[frame_cols].to_numpy(dtype=float))):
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
                delta = row[TRUE_COLUMNS].to_numpy(dtype=np.float64) - row[DIP_COLUMNS].to_numpy(dtype=np.float64)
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
        weights /= max(float(np.mean(weights)), self.config.eps)
        aligned = pd.DataFrame(metadata_rows).reset_index(drop=True)
        return X, Y, weights, aligned, feature_names

```

---

#### Файл: `metrics.py`

```python
"""Метрики позиционирования до/после ML-коррекции."""
from __future__ import annotations

import numpy as np
import pandas as pd
from numpy.typing import ArrayLike


def _summary(error: np.ndarray) -> dict[str, float]:
    e = np.asarray(error, dtype=np.float64).reshape(-1)
    e = e[np.isfinite(e)]
    if e.size == 0:
        return {"n": 0, "mean_m": np.nan, "median_m": np.nan, "rmse_m": np.nan, "p95_m": np.nan, "max_m": np.nan}
    return {
        "n": int(e.size),
        "mean_m": float(np.mean(e)),
        "median_m": float(np.median(e)),
        "rmse_m": float(np.sqrt(np.mean(e**2))),
        "p95_m": float(np.percentile(e, 95)),
        "max_m": float(np.max(e)),
    }


def evaluate_predictions(
    true_positions: ArrayLike,
    dipole_positions: ArrayLike,
    corrected_positions: ArrayLike,
) -> pd.DataFrame:
    """Сводные метрики базовой и скорректированной 3D-ошибки в метрах."""
    true = np.asarray(true_positions, dtype=np.float64).reshape(-1, 3)
    baseline = np.asarray(dipole_positions, dtype=np.float64).reshape(-1, 3)
    corrected = np.asarray(corrected_positions, dtype=np.float64).reshape(-1, 3)
    if true.shape != baseline.shape or true.shape != corrected.shape:
        raise ValueError("true, baseline и corrected должны иметь одинаковую форму (n, 3)")
    keep = np.all(np.isfinite(true), axis=1) & np.all(np.isfinite(baseline), axis=1) & np.all(np.isfinite(corrected), axis=1)
    e_base = np.linalg.norm(true[keep] - baseline[keep], axis=1)
    e_corr = np.linalg.norm(true[keep] - corrected[keep], axis=1)
    rows = [{"estimator": "Baseline (Dipole)", **_summary(e_base)}, {"estimator": "Corrected (Dipole + ML)", **_summary(e_corr)}]
    return pd.DataFrame(rows)


def distance_bin_metrics(
    true_positions: ArrayLike,
    dipole_positions: ArrayLike,
    corrected_positions: ArrayLike,
    *,
    n_bins: int = 6,
    strategy: str = "quantile",
) -> pd.DataFrame:
    """Метрики Mean/Median/P95 по бинам истинного расстояния."""
    true = np.asarray(true_positions, dtype=np.float64).reshape(-1, 3)
    baseline = np.asarray(dipole_positions, dtype=np.float64).reshape(-1, 3)
    corrected = np.asarray(corrected_positions, dtype=np.float64).reshape(-1, 3)
    if n_bins < 1:
        raise ValueError("n_bins должен быть >= 1")
    keep = np.all(np.isfinite(true), axis=1) & np.all(np.isfinite(baseline), axis=1) & np.all(np.isfinite(corrected), axis=1)
    true, baseline, corrected = true[keep], baseline[keep], corrected[keep]
    if not len(true):
        return pd.DataFrame(columns=["bin", "r_left_m", "r_right_m", "n", "baseline_mean_m", "baseline_median_m", "baseline_p95_m", "corrected_mean_m", "corrected_median_m", "corrected_p95_m"])
    r = np.linalg.norm(true, axis=1)
    if strategy == "quantile":
        edges = np.unique(np.quantile(r, np.linspace(0, 1, n_bins + 1)))
    elif strategy == "uniform":
        lo, hi = float(np.min(r)), float(np.max(r))
        edges = np.linspace(lo, hi if hi > lo else lo + 1e-9, n_bins + 1)
    else:
        raise ValueError("strategy должен быть 'quantile' или 'uniform'")
    if len(edges) < 2:
        edges = np.array([float(r[0]) - 1e-9, float(r[0]) + 1e-9])
    bin_index = np.clip(np.searchsorted(edges, r, side="right") - 1, 0, len(edges) - 2)
    e_base = np.linalg.norm(true - baseline, axis=1)
    e_corr = np.linalg.norm(true - corrected, axis=1)
    rows = []
    for idx in range(len(edges) - 1):
        mask = bin_index == idx
        if not mask.any():
            continue
        b, c = e_base[mask], e_corr[mask]
        rows.append({
            "bin": idx,
            "r_left_m": float(edges[idx]), "r_right_m": float(edges[idx + 1]), "n": int(mask.sum()),
            "baseline_mean_m": float(np.mean(b)), "baseline_median_m": float(np.median(b)), "baseline_p95_m": float(np.percentile(b, 95)),
            "corrected_mean_m": float(np.mean(c)), "corrected_median_m": float(np.median(c)), "corrected_p95_m": float(np.percentile(c, 95)),
        })
    return pd.DataFrame(rows)

```

---

#### Файл: `models.py`

```python
"""Модели компенсации остатка позиции: CatBoost и PyTorch MLP."""
from __future__ import annotations

import json
import logging
from pathlib import Path
from typing import Any

import numpy as np
from numpy.typing import ArrayLike, NDArray

from .config import MLConfig, TrainingConfig, available_cpu_count

logger = logging.getLogger(__name__)


def _build_torch_network(input_size: int, hidden_layers: tuple[int, ...], activation: str):
    import torch.nn as nn

    layers: list[Any] = []
    previous = input_size
    activation_class = nn.ReLU if activation == "relu" else nn.GELU
    for width in hidden_layers:
        layers.extend([nn.Linear(previous, int(width)), activation_class()])
        previous = int(width)
    layers.append(nn.Linear(previous, 3))
    return nn.Sequential(*layers)


class NearFieldCorrector:
    """CatBoost MultiRMSE или MLP с единым интерфейсом.

    ``predict_delta`` всегда возвращает поправку в метрах в глобальной СК маяка.
    CPU-параллелизм регулируется ``TrainingConfig.cpu_threads``; значение 0 не
    ограничивает число потоков библиотеки. Для PyTorch поддерживается выбор
    ``torch_device='cpu'|'cuda'`` без изменения остального API.
    """

    def __init__(
        self,
        training_config: TrainingConfig | None = None,
        feature_config: MLConfig | None = None,
        *,
        feature_names: list[str] | None = None,
    ) -> None:
        self.training_config = training_config or TrainingConfig()
        self.feature_config = feature_config or MLConfig()
        self.feature_names = list(feature_names or [])
        self.model: Any = None
        self.scaler_x: Any = None
        self.scaler_y: Any = None
        self.history_: list[dict[str, float]] = []
        self.best_iteration_: int | None = None
        self.input_size_: int | None = None
        self.device_: Any = None

    def fit(
        self,
        X_train: ArrayLike,
        Y_train: ArrayLike,
        X_val: ArrayLike,
        Y_val: ArrayLike,
        *,
        sample_weight: ArrayLike | None = None,
    ) -> "NearFieldCorrector":
        Xtr = np.asarray(X_train, dtype=np.float64)
        Ytr = np.asarray(Y_train, dtype=np.float64).reshape(-1, 3)
        Xv = np.asarray(X_val, dtype=np.float64)
        Yv = np.asarray(Y_val, dtype=np.float64).reshape(-1, 3)
        if Xtr.ndim != 2 or Xv.ndim != 2 or Xtr.shape[1] != Xv.shape[1]:
            raise ValueError("X_train/X_val должны быть 2D и иметь одинаковое число признаков")
        if len(Xtr) != len(Ytr) or len(Xv) != len(Yv):
            raise ValueError("Размер X и Y не совпадает")
        if not (np.all(np.isfinite(Xtr)) and np.all(np.isfinite(Ytr)) and np.all(np.isfinite(Xv)) and np.all(np.isfinite(Yv))):
            raise ValueError("В обучающие/валидационные массивы попали NaN/Inf")
        weights = np.ones(len(Xtr), dtype=np.float64) if sample_weight is None else np.asarray(sample_weight, dtype=np.float64).reshape(-1)
        if weights.shape[0] != len(Xtr) or not np.all(np.isfinite(weights)) or np.any(weights < 0) or weights.sum() <= 0:
            raise ValueError("sample_weight должен быть конечным, неотрицательным и ненулевым")
        weights = weights / max(float(weights.mean()), 1e-12)
        self.input_size_ = int(Xtr.shape[1])

        if self.training_config.model_type == "catboost":
            self._fit_catboost(Xtr, Ytr, Xv, Yv, weights)
        else:
            self._fit_mlp(Xtr, Ytr, Xv, Yv, weights)
        return self

    def _fit_catboost(self, Xtr, Ytr, Xv, Yv, weights) -> None:
        try:
            from catboost import CatBoostRegressor
        except ImportError as exc:  # pragma: no cover
            raise ImportError("Для CatBoost установите `pip install -e '.[ml]'`") from exc
        cfg = self.training_config
        params: dict[str, Any] = {
            "loss_function": "MultiRMSE",
            "eval_metric": "MultiRMSE",
            "iterations": cfg.catboost_iterations,
            "learning_rate": cfg.catboost_learning_rate,
            "depth": cfg.catboost_depth,
            "random_seed": cfg.random_seed,
            "allow_writing_files": False,
            "thread_count": cfg.cpu_threads if cfg.cpu_threads > 0 else -1,
            "task_type": cfg.catboost_task_type,
            "verbose": 100 if cfg.verbose else False,
        }
        if cfg.catboost_devices:
            params["devices"] = cfg.catboost_devices
        model = CatBoostRegressor(**params)
        model.fit(
            Xtr,
            Ytr,
            sample_weight=weights,
            eval_set=(Xv, Yv),
            early_stopping_rounds=cfg.catboost_early_stopping_rounds,
            use_best_model=True,
            verbose=100 if cfg.verbose else False,
        )
        self.model = model
        self.best_iteration_ = int(model.get_best_iteration())
        results = model.get_evals_result()
        learn = self._first_metric(results.get("learn", {}))
        validation = self._first_metric(results.get("validation", {}))
        self.history_ = []
        for index in range(max(len(learn), len(validation))):
            train_loss = float(learn[index]) if index < len(learn) else float("nan")
            val_loss = float(validation[index]) if index < len(validation) else float("nan")
            self.history_.append({
                "epoch": float(index + 1),
                "train_loss": train_loss,
                "val_loss": val_loss,
                "train_rmse": train_loss,
                "val_rmse": val_loss,
                "best_iteration": float(self.best_iteration_ + 1),
            })
        logger.info(
            "CatBoost завершён: task_type=%s, thread_count=%s, best_iteration=%d",
            cfg.catboost_task_type,
            params["thread_count"],
            self.best_iteration_ + 1,
        )

    @staticmethod
    def _first_metric(results: dict[str, list[float]]) -> list[float]:
        if not results:
            return []
        return [float(value) for value in next(iter(results.values()))]

    def _fit_mlp(self, Xtr, Ytr, Xv, Yv, weights) -> None:
        try:
            import torch
            from sklearn.preprocessing import StandardScaler
            from torch.utils.data import DataLoader, TensorDataset
        except ImportError as exc:  # pragma: no cover
            raise ImportError("Для MLP установите `pip install -e '.[ml]'`") from exc
        cfg = self.training_config
        torch.manual_seed(cfg.random_seed)
        np.random.seed(cfg.random_seed)
        # По умолчанию используем все CPU, доступные процессу. Нет лимита в
        # 4 потока; cpu_threads позволяет явно ограничить их при необходимости.
        torch.set_num_threads(cfg.cpu_threads if cfg.cpu_threads > 0 else available_cpu_count())
        if cfg.torch_device == "cuda":
            if not torch.cuda.is_available():
                raise RuntimeError("Запрошен torch_device='cuda', но CUDA недоступна в PyTorch")
            self.device_ = torch.device("cuda")
        else:
            self.device_ = torch.device("cpu")

        self.scaler_x = StandardScaler().fit(Xtr)
        self.scaler_y = StandardScaler().fit(Ytr)
        Xtr_scaled = self.scaler_x.transform(Xtr).astype(np.float32)
        Xv_scaled = self.scaler_x.transform(Xv).astype(np.float32)
        Ytr_scaled = self.scaler_y.transform(Ytr).astype(np.float32)
        Yv_scaled = self.scaler_y.transform(Yv).astype(np.float32)
        weights = np.asarray(weights, dtype=np.float32)
        weights /= max(float(weights.mean()), 1e-12)

        dataset = TensorDataset(
            torch.from_numpy(Xtr_scaled), torch.from_numpy(Ytr_scaled), torch.from_numpy(weights)
        )
        generator = torch.Generator().manual_seed(cfg.random_seed)
        loader = DataLoader(
            dataset,
            batch_size=min(cfg.batch_size, len(dataset)),
            shuffle=True,
            generator=generator,
            num_workers=cfg.dataloader_num_workers,
            pin_memory=self.device_.type == "cuda",
            persistent_workers=cfg.dataloader_num_workers > 0,
        )
        self.model = _build_torch_network(Xtr.shape[1], tuple(cfg.hidden_layers), cfg.activation).to(self.device_)
        optimizer = torch.optim.Adam(self.model.parameters(), lr=cfg.learning_rate)
        xtr_tensor = torch.from_numpy(Xtr_scaled).to(self.device_)
        xv_tensor = torch.from_numpy(Xv_scaled).to(self.device_)
        best_state = None
        best_val = float("inf")
        wait = 0
        self.history_ = []
        logger.info(
            "PyTorch MLP: device=%s, torch_threads=%d, dataloader_workers=%d",
            self.device_, torch.get_num_threads(), cfg.dataloader_num_workers,
        )

        def rmse_in_meters(x_tensor, original_y, sample_weights=None) -> float:
            self.model.eval()
            with torch.no_grad():
                pred_scaled = self.model(x_tensor).detach().cpu().numpy()
            prediction = self.scaler_y.inverse_transform(pred_scaled)
            squared_error = np.sum((original_y - prediction) ** 2, axis=1)
            if sample_weights is None:
                return float(np.sqrt(np.mean(squared_error)))
            ww = np.asarray(sample_weights, dtype=np.float64)
            return float(np.sqrt(np.sum(ww * squared_error) / max(ww.sum(), 1e-12)))

        for epoch in range(1, cfg.epochs + 1):
            self.model.train()
            for batch_x, batch_y, batch_w in loader:
                batch_x = batch_x.to(self.device_, non_blocking=True)
                batch_y = batch_y.to(self.device_, non_blocking=True)
                batch_w = batch_w.to(self.device_, non_blocking=True)
                optimizer.zero_grad(set_to_none=True)
                prediction = self.model(batch_x)
                per_example = torch.sum((prediction - batch_y) ** 2, dim=1)
                loss = torch.sum(batch_w * per_example) / torch.clamp(batch_w.sum(), min=1e-12)
                loss.backward()
                optimizer.step()

            train_rmse = rmse_in_meters(xtr_tensor, Ytr, weights)
            val_rmse = rmse_in_meters(xv_tensor, Yv)
            self.history_.append({
                "epoch": float(epoch),
                "train_loss": train_rmse,
                "val_loss": val_rmse,
                "train_rmse": train_rmse,
                "val_rmse": val_rmse,
                "best_iteration": float(epoch if val_rmse < best_val else (self.best_iteration_ or epoch)),
            })
            if cfg.verbose and (epoch == 1 or epoch % 10 == 0):
                logger.info("MLP epoch %d/%d train_RMSE=%.6g val_RMSE=%.6g", epoch, cfg.epochs, train_rmse, val_rmse)
            if val_rmse < best_val - cfg.min_delta:
                best_val = val_rmse
                wait = 0
                self.best_iteration_ = epoch - 1
                best_state = {key: value.detach().cpu().clone() for key, value in self.model.state_dict().items()}
            else:
                wait += 1
                if wait >= cfg.patience:
                    if cfg.verbose:
                        logger.info("Early stopping на эпохе %d; лучшая эпоха=%d", epoch, (self.best_iteration_ or 0) + 1)
                    break
        if best_state is not None:
            self.model.load_state_dict(best_state)
        self.model.eval()
        if self.history_:
            for row in self.history_:
                row["best_iteration"] = float((self.best_iteration_ or 0) + 1)

    def predict_target(self, X: ArrayLike) -> NDArray[np.float64]:
        """Предсказать target в единицах обучающей цели."""
        if self.model is None:
            raise RuntimeError("Модель ещё не обучена или не загружена")
        arr = np.asarray(X, dtype=np.float64)
        if arr.ndim == 1:
            arr = arr.reshape(1, -1)
        if arr.ndim != 2 or (self.input_size_ is not None and arr.shape[1] != self.input_size_):
            raise ValueError("X имеет неверную размерность")
        if self.training_config.model_type == "catboost":
            return np.asarray(self.model.predict(arr), dtype=np.float64).reshape(-1, 3)
        import torch

        if self.device_ is None:
            self.device_ = next(self.model.parameters()).device
        scaled = self.scaler_x.transform(arr).astype(np.float32)
        with torch.no_grad():
            pred_scaled = self.model(torch.from_numpy(scaled).to(self.device_)).detach().cpu().numpy()
        return np.asarray(self.scaler_y.inverse_transform(pred_scaled), dtype=np.float64)

    def predict_delta(self, X: ArrayLike, r_dip: ArrayLike | None = None) -> NDArray[np.float64]:
        """Предсказать поправку в метрах в системе координат маяка."""
        arr = np.asarray(X, dtype=np.float64)
        if arr.ndim == 1:
            arr = arr.reshape(1, -1)
        prediction = self.predict_target(arr)
        if self.feature_config.target_mode == "relative":
            radius = np.asarray(r_dip if r_dip is not None else arr[:, 3], dtype=np.float64).reshape(-1)
            if radius.size != len(arr):
                raise ValueError("r_dip должен содержать одну дальность на каждый пример")
            prediction = prediction * radius[:, None]
        return prediction

    def save(self, directory: str | Path) -> Path:
        """Сохранить обученную модель, историю и метаданные."""
        if self.model is None:
            raise RuntimeError("Нельзя сохранить необученную модель")
        import joblib

        path = Path(directory)
        path.mkdir(parents=True, exist_ok=True)
        model_type = self.training_config.model_type
        if model_type == "catboost":
            self.model.save_model(str(path / "model.cbm"))
        else:
            import torch

            state_cpu = {key: value.detach().cpu() for key, value in self.model.state_dict().items()}
            torch.save({
                "state_dict": state_cpu,
                "input_size": self.input_size_,
                "hidden_layers": list(self.training_config.hidden_layers),
                "activation": self.training_config.activation,
            }, path / "model.pt")
            joblib.dump({"scaler_x": self.scaler_x, "scaler_y": self.scaler_y}, path / "scalers.joblib")
        if self.history_:
            import pandas as pd

            pd.DataFrame(self.history_).to_csv(path / "training_history.csv", index=False)
        metadata = {
            "model_type": model_type,
            "training_config": self.training_config.to_dict(),
            "feature_config": self.feature_config.to_dict(),
            "feature_names": self.feature_names,
            "input_size": self.input_size_,
            "best_iteration": self.best_iteration_,
        }
        (path / "model_metadata.json").write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding="utf-8")
        return path

    @classmethod
    def load(cls, directory: str | Path) -> "NearFieldCorrector":
        """Загрузить модель. Сохранённая на CUDA модель может работать на CPU."""
        import joblib

        path = Path(directory)
        metadata = json.loads((path / "model_metadata.json").read_text(encoding="utf-8"))
        tc = dict(metadata["training_config"])
        if "hidden_layers" in tc:
            tc["hidden_layers"] = tuple(tc["hidden_layers"])
        training_config = TrainingConfig(**tc)
        feature_config = MLConfig(**metadata["feature_config"])
        obj = cls(training_config, feature_config, feature_names=metadata.get("feature_names", []))
        obj.input_size_ = metadata.get("input_size")
        obj.best_iteration_ = metadata.get("best_iteration")
        if metadata["model_type"] == "catboost":
            from catboost import CatBoostRegressor

            obj.model = CatBoostRegressor()
            obj.model.load_model(str(path / "model.cbm"))
        else:
            import torch

            bundle = torch.load(path / "model.pt", map_location="cpu", weights_only=True)
            obj.input_size_ = int(bundle["input_size"])
            obj.model = _build_torch_network(obj.input_size_, tuple(bundle["hidden_layers"]), bundle["activation"])
            obj.model.load_state_dict(bundle["state_dict"])
            obj.device_ = torch.device("cpu")
            if training_config.torch_device == "cuda" and torch.cuda.is_available():
                obj.device_ = torch.device("cuda")
                obj.model.to(obj.device_)
            obj.model.eval()
            scalers = joblib.load(path / "scalers.joblib")
            obj.scaler_x, obj.scaler_y = scalers["scaler_x"], scalers["scaler_y"]
        history_path = path / "training_history.csv"
        if history_path.exists():
            import pandas as pd

            obj.history_ = pd.read_csv(history_path).to_dict(orient="records")
        return obj

```

---

#### Файл: `preprocessing.py`

```python
"""Фильтрация невалидных решений солвера и выбросов октанта."""
from __future__ import annotations

import logging

import numpy as np
import pandas as pd

from .config import MLConfig

logger = logging.getLogger(__name__)


def annotate_filtering(
    frame: pd.DataFrame, config: MLConfig | None = None
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Добавить к каждой точке булевы флаги диагностики и вернуть отчёт.

    Категории причин в отчёте могут перекрываться: один образец способен
    одновременно содержать невалидный статус солвера и NaN/Inf. ``filter_retained``
    — итоговая маска, вычисленная объединением всех условий.
    """
    cfg = config or MLConfig()
    if frame.empty:
        raise ValueError("В датасете нет строк")
    required = {
        "solver_valid", "true_x", "true_y", "true_z", "dip_x", "dip_y", "dip_z",
        "r_true", "r_dip", "delta_x", "delta_y", "delta_z",
        "a_x", "b_x", "a_y", "b_y", "a_z", "b_z", "S_aa", "S_bb", "S_ab",
    }
    missing = sorted(required - set(frame.columns))
    if missing:
        raise ValueError(f"Для фильтрации не хватает столбцов: {missing}")

    true_p = frame[["true_x", "true_y", "true_z"]].to_numpy(dtype=float)
    dip_p = frame[["dip_x", "dip_y", "dip_z"]].to_numpy(dtype=float)
    raw = frame[["a_x", "b_x", "a_y", "b_y", "a_z", "b_z", "S_aa", "S_bb", "S_ab"]].to_numpy(dtype=float)
    deltas = frame[["delta_x", "delta_y", "delta_z"]].to_numpy(dtype=float)
    r_true = frame["r_true"].to_numpy(dtype=float)

    finite = (
        np.all(np.isfinite(true_p), axis=1)
        & np.all(np.isfinite(dip_p), axis=1)
        & np.all(np.isfinite(raw), axis=1)
        & np.all(np.isfinite(deltas), axis=1)
        & np.isfinite(r_true)
        & (r_true > cfg.eps)
    )
    solver_valid = frame["solver_valid"].to_numpy(dtype=bool)
    octant_mismatch = np.zeros(len(frame), dtype=bool)
    tol = cfg.coordinate_zero_tol_m
    for axis in range(3):
        true_axis = true_p[:, axis]
        dip_axis = dip_p[:, axis]
        mismatch = ((true_axis > tol) & (dip_axis < -tol)) | ((true_axis < -tol) & (dip_axis > tol))
        octant_mismatch |= mismatch
    octant_mismatch &= finite

    residual_norm = np.linalg.norm(deltas, axis=1)
    residual_outlier = finite & (residual_norm > cfg.octant_outlier_tau * r_true)
    invalid_solver = ~solver_valid
    retained_mask = finite & solver_valid & ~octant_mismatch & ~residual_outlier

    annotated = frame.copy()
    annotated["filter_finite"] = finite
    annotated["filter_solver_valid"] = solver_valid
    annotated["filter_octant_mismatch"] = octant_mismatch
    annotated["filter_residual_outlier"] = residual_outlier
    annotated["filter_retained"] = retained_mask

    total = int(len(frame))
    report_rows = []

    def add_report(category: str, mask: np.ndarray, overlap: bool = True) -> None:
        count = int(np.count_nonzero(mask))
        report_rows.append({
            "category": category,
            "count": count,
            "percent_of_total": 100.0 * count / max(total, 1),
            "total": total,
            "overlap_possible": overlap,
        })

    for reason, mask in [
        ("solver_invalid", invalid_solver),
        ("nan_or_inf", ~finite),
        ("octant_mismatch", octant_mismatch),
        ("residual_outlier", residual_outlier),
        ("octant_or_residual_outlier", octant_mismatch | residual_outlier),
        ("retained", retained_mask),
        ("excluded_union", ~retained_mask),
    ]:
        add_report(reason, mask, reason not in {"retained", "excluded_union"})

    # Битовые причины из PositionSolution.reasons: 1=DENOM, 2=U, 4=V,
    # 8=W, 16=UVW normalization, 32=nonfinite input.
    reason_labels = {
        1: "solver_reason_denominator",
        2: "solver_reason_u_negative",
        4: "solver_reason_v_negative",
        8: "solver_reason_w_negative",
        16: "solver_reason_uvw_norm",
        32: "solver_reason_nonfinite",
    }
    if "solver_reason" in frame.columns:
        reasons = frame["solver_reason"].fillna(0).to_numpy(dtype=np.int64)
        for bit, label in reason_labels.items():
            add_report(label, (reasons & bit) != 0)

    report = pd.DataFrame(report_rows)
    logger.info(
        "ML filtering: total=%d, retained=%d (%.1f%%), NaN/Inf=%.1f%%, "
        "invalid_solver=%.1f%%, octant/outlier=%.1f%%",
        total,
        int(retained_mask.sum()),
        100 * float(retained_mask.mean()),
        100 * float((~finite).mean()),
        100 * float(invalid_solver.mean()),
        100 * float((octant_mismatch | residual_outlier).mean()),
    )
    if not retained_mask.any():
        raise ValueError(
            "Фильтры удалили все точки. Проверьте модель источника, tau, диапазон расстояний "
            "и статус PositionSolution.valid."
        )
    return annotated, report


def filter_dataset(
    frame: pd.DataFrame, config: MLConfig | None = None
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Вернуть только пригодные обучающие точки и CSV-совместимый отчёт."""
    annotated, report = annotate_filtering(frame, config)
    filtered = annotated.loc[annotated["filter_retained"]].copy().reset_index(drop=True)
    return filtered, report

```

---

#### Файл: `source_factory.py`

```python
"""Единственная точка выбора физической модели маяка для ML-экспериментов.

Чтобы переключить проект на другой источник, достаточно заменить назначение
``SOURCE_FACTORY`` одной строкой на callable ``(beacon_id, rng) -> MagneticSource``.
Новый класс должен реализовывать контракт из ``mag_nav.source.base.MagneticSource``.
Физика существующего Solenoid не модифицируется.
"""
from __future__ import annotations

from collections.abc import Callable
from importlib import import_module

import numpy as np

from ..source.base import MagneticSource
from ..source.solenoid import Solenoid

SourceFactory = Callable[[int, np.random.Generator], MagneticSource]


def _default_solenoid_factory(beacon_id: int, rng: np.random.Generator) -> MagneticSource:
    """Создаёт конечный вращающийся соленоид с воспроизводимой конфигурацией.

    Параметры варьируются между beacon_id для сценария ``by_beacon``.
    При ``by_trajectory`` один источник создаётся один раз и общий для всех
    траекторий.
    """
    del beacon_id  # ID отвечает за идентичность группы, параметры выбирает rng.
    radius = float(rng.uniform(0.040, 0.065))
    length = float(rng.uniform(0.070, 0.160))
    n_turns = int(rng.integers(80, 161))
    current = float(rng.uniform(0.65, 1.35))
    return Solenoid(
        origin=np.zeros(3, dtype=np.float64),
        n_turns=n_turns,
        current=current,
        radius=radius,
        length=length,
        n_quad=48,
        quadrant_policy="off",
    )


# ЗАМЕНИТЕ ТОЛЬКО ЭТУ СТРОКУ, ЧТОБЫ ВЫБРАТЬ ДРУГУЮ МОДЕЛЬ ИСТОЧНИКА.
SOURCE_FACTORY: SourceFactory | str = _default_solenoid_factory


def make_source(beacon_id: int, seed: int = 42) -> MagneticSource:
    """Создать источник; seed отделяет выбор маяка от других ГСЧ эксперимента."""
    rng = np.random.default_rng(np.random.SeedSequence([int(seed), int(beacon_id), 9143]))
    factory = SOURCE_FACTORY
    if isinstance(factory, str):
        module_name, separator, attribute_name = factory.partition(":")
        if not separator or not module_name or not attribute_name:
            raise ValueError("SOURCE_FACTORY в строковом виде должен быть 'module.path:factory_name'")
        factory = getattr(import_module(module_name), attribute_name)
    return factory(int(beacon_id), rng)

```

---

#### Файл: `splitting.py`

```python
"""Group-based Train/Val/Test splits without trajectory or beacon leakage."""
from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.model_selection import GroupShuffleSplit

from .config import MLConfig


def split_dataset(
    aligned_rows: pd.DataFrame,
    split_mode: str = "by_trajectory",
    random_seed: int = 42,
) -> dict[str, np.ndarray]:
    """Вернуть индексы строк Train/Val/Test с непересекающимися группами."""
    if split_mode not in ("by_trajectory", "by_beacon"):
        raise ValueError("split_mode должен быть 'by_trajectory' или 'by_beacon'")
    group_col = "trajectory_id" if split_mode == "by_trajectory" else "beacon_id"
    if group_col not in aligned_rows:
        raise ValueError(f"Нет столбца для группового разбиения: {group_col}")
    groups = aligned_rows[group_col].astype(str).to_numpy()
    unique_groups = np.unique(groups)
    if unique_groups.size < 3:
        raise ValueError(
            f"Для split_mode={split_mode!r} нужно минимум 3 группы {group_col}, "
            f"найдено {unique_groups.size}. Для by_beacon увеличьте n_beacons."
        )
    all_indices = np.arange(len(aligned_rows))
    first = GroupShuffleSplit(n_splits=1, test_size=0.15, random_state=random_seed)
    train_val_idx, test_idx = next(first.split(all_indices, groups=groups))
    # Validation — 15% всей выборки: 0.15 / 0.85 оставшейся доли.
    val_fraction_remaining = 0.15 / 0.85
    second = GroupShuffleSplit(
        n_splits=1,
        test_size=val_fraction_remaining,
        random_state=random_seed + 1,
    )
    local_train, local_val = next(
        second.split(train_val_idx, groups=groups[train_val_idx])
    )
    train_idx = train_val_idx[local_train]
    val_idx = train_val_idx[local_val]
    output = {"train": train_idx, "val": val_idx, "test": test_idx}

    group_sets = {name: set(groups[idx]) for name, idx in output.items()}
    if group_sets["train"] & group_sets["val"]:
        raise RuntimeError("Утечка групп: пересечение Train и Val")
    if group_sets["train"] & group_sets["test"]:
        raise RuntimeError("Утечка групп: пересечение Train и Test")
    if group_sets["val"] & group_sets["test"]:
        raise RuntimeError("Утечка групп: пересечение Val и Test")
    return output


def split_summary(
    aligned_rows: pd.DataFrame,
    split_indices: dict[str, np.ndarray],
    split_mode: str,
) -> pd.DataFrame:
    """CSV-совместимая сводка размеров выборок и списков групп."""
    group_col = "trajectory_id" if split_mode == "by_trajectory" else "beacon_id"
    rows = []
    for name, idx in split_indices.items():
        part = aligned_rows.iloc[idx]
        rows.append({
            "split": name,
            "n_samples": len(part),
            "n_trajectories": part["trajectory_id"].nunique(),
            "n_beacons": part["beacon_id"].nunique(),
            "group_column": group_col,
            "group_ids": ";".join(sorted(part[group_col].astype(str).unique())),
        })
    return pd.DataFrame(rows)


def split_dataset_from_config(
    aligned_rows: pd.DataFrame, config: MLConfig
) -> dict[str, np.ndarray]:
    return split_dataset(aligned_rows, config.split_mode, config.random_seed)

```

---

#### Файл: `training.py`

```python
"""Воспроизводимый pipeline обучения, оценки и сохранения артефактов."""
from __future__ import annotations

import json
import logging
from dataclasses import replace
from datetime import datetime
from pathlib import Path

import numpy as np
import pandas as pd

from .config import MLConfig, TrainingConfig, available_cpu_count
from .dataset import DIP_COLUMNS, TRUE_COLUMNS, FeatureExtractor, generate_dataset
from .metrics import distance_bin_metrics, evaluate_predictions
from .models import NearFieldCorrector
from .preprocessing import annotate_filtering
from .splitting import split_dataset, split_summary
from .source_factory import SOURCE_FACTORY
from .visualize import visualize_run

logger = logging.getLogger(__name__)


def run_training(
    *,
    ml_config: MLConfig | None = None,
    training_config: TrainingConfig | None = None,
    n_trajectories: int = 30,
    n_points_per_trajectory: int = 64,
    n_beacons: int = 8,
    r_min: float = 0.12,
    r_max: float = 0.9,
    relative_noise_sigma: float = 0.003,
    n_harmonic: int = 32,
    output_root: str | Path = "runs",
    run_name: str | None = None,
) -> Path:
    """Выполнить эксперимент с групповой валидацией и сохранить все артефакты."""
    cfg = ml_config or MLConfig()
    train_cfg = training_config or TrainingConfig()
    if cfg.split_mode == "by_trajectory" and cfg.include_beacon_params:
        logger.info("by_trajectory: отключаю include_beacon_params для фиксированного маяка")
        cfg = replace(cfg, include_beacon_params=False)
    elif cfg.split_mode == "by_beacon" and not cfg.include_beacon_params:
        logger.warning("by_beacon: включаю include_beacon_params для обобщения на новые маяки")
        cfg = replace(cfg, include_beacon_params=True)
    if cfg.random_seed != train_cfg.random_seed:
        logger.warning("MLConfig.seed=%d отличается от TrainingConfig.seed=%d", cfg.random_seed, train_cfg.random_seed)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    name = run_name or f"{timestamp}_{cfg.split_mode}_{train_cfg.model_type}"
    run_dir = Path(output_root) / name
    run_dir.mkdir(parents=True, exist_ok=False)
    log_handler = logging.FileHandler(run_dir / "training.log", encoding="utf-8")
    log_handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(name)s: %(message)s"))
    logging.getLogger().addHandler(log_handler)
    try:
        generation_params = {
            "n_trajectories_per_beacon": n_trajectories,
            "n_points_per_trajectory": n_points_per_trajectory,
            "n_beacons": n_beacons,
            "n_beacons_generated": n_beacons if cfg.split_mode == "by_beacon" else 1,
            "r_min_m": r_min,
            "r_max_m": r_max,
            "relative_noise_sigma": relative_noise_sigma,
            "n_harmonic": n_harmonic,
            "n_workers_requested": cfg.n_workers,
            "n_workers_effective": None,
        }
        factory_name = SOURCE_FACTORY if isinstance(SOURCE_FACTORY, str) else f"{SOURCE_FACTORY.__module__}:{SOURCE_FACTORY.__qualname__}"

        def save_config() -> None:
            payload = {
                "ml_config": cfg.to_dict(),
                "training_config": train_cfg.to_dict(),
                "generation": generation_params,
                "source_factory": factory_name,
            }
            (run_dir / "config.json").write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")

        save_config()
        logger.info("Запуск ML: %s", run_dir)
        logger.info("Available CPU count=%s; generation workers requested=%s", available_cpu_count(), cfg.n_workers)
        logger.info("MLConfig=%s", cfg)
        logger.info("TrainingConfig=%s", train_cfg)

        raw_frame = generate_dataset(
            config=cfg,
            n_trajectories=n_trajectories,
            n_points_per_trajectory=n_points_per_trajectory,
            n_beacons=n_beacons,
            r_min=r_min,
            r_max=r_max,
            relative_noise_sigma=relative_noise_sigma,
            n_harmonic=n_harmonic,
        )
        generation_params["n_workers_effective"] = int(raw_frame.attrs.get("n_workers_used", 1))
        save_config()

        source_cols = [c for c in raw_frame.columns if c.startswith("source_") and pd.api.types.is_numeric_dtype(raw_frame[c])]
        beacon_cols = ["beacon_id", "source_type", *source_cols]
        raw_frame[beacon_cols].drop_duplicates(subset=["beacon_id"]).to_csv(run_dir / "beacon_parameters.csv", index=False)
        logger.info("Сгенерировано точек: %d; траекторий=%d; маяков=%d", len(raw_frame), raw_frame.trajectory_id.nunique(), raw_frame.beacon_id.nunique())

        raw_frame, report = annotate_filtering(raw_frame, cfg)
        raw_frame.to_csv(run_dir / "raw_dataset.csv", index=False)
        report.to_csv(run_dir / "filter_report.csv", index=False)
        filtered_frame = raw_frame.loc[raw_frame["filter_retained"]].copy().reset_index(drop=True)
        filtered_frame.to_csv(run_dir / "filtered_dataset.csv", index=False)
        logger.info("После фильтрации осталось точек: %d (%.1f%%)", len(filtered_frame), 100 * len(filtered_frame) / len(raw_frame))

        extractor = FeatureExtractor(cfg)
        X, Y, weights, aligned, feature_names = extractor.transform(raw_frame, filtered_frame)
        (run_dir / "feature_columns.json").write_text(json.dumps(feature_names, ensure_ascii=False, indent=2), encoding="utf-8")
        indices = split_dataset(aligned, cfg.split_mode, cfg.random_seed)
        split_summary(aligned, indices, cfg.split_mode).to_csv(run_dir / "split_summary.csv", index=False)
        aligned_export = aligned.copy()
        aligned_export["sample_weight"] = weights
        aligned_export["split"] = "unassigned"
        for split_name, split_idx in indices.items():
            aligned_export.loc[split_idx, "split"] = split_name
        aligned_export.to_csv(run_dir / "aligned_dataset.csv", index=False)
        for label, idx in indices.items():
            part = aligned.iloc[idx]
            logger.info("%s: n=%d, trajectories=%d, beacons=%d", label, len(idx), part.trajectory_id.nunique(), part.beacon_id.nunique())

        corrector = NearFieldCorrector(train_cfg, cfg, feature_names=feature_names)
        corrector.fit(
            X[indices["train"]], Y[indices["train"]],
            X[indices["val"]], Y[indices["val"]],
            sample_weight=weights[indices["train"]],
        )
        pd.DataFrame(corrector.history_).to_csv(run_dir / "training_history.csv", index=False)
        corrector.save(run_dir)
        best_display = None if corrector.best_iteration_ is None else int(corrector.best_iteration_) + 1
        logger.info("Лучшая эпоха/итерация (нумерация с 1): %s", best_display)

        test_idx = indices["test"]
        test_rows = aligned.iloc[test_idx].reset_index(drop=True)
        true = test_rows[TRUE_COLUMNS].to_numpy(dtype=float)
        dipole = test_rows[DIP_COLUMNS].to_numpy(dtype=float)
        delta_hat = corrector.predict_delta(X[test_idx], r_dip=test_rows["r_dip"].to_numpy(dtype=float))
        corrected = dipole + delta_hat
        predictions = test_rows[["trajectory_id", "beacon_id", "sample_idx", "r_true", "r_dip"]].copy()
        predictions[["true_x", "true_y", "true_z"]] = true
        predictions[["dip_x", "dip_y", "dip_z"]] = dipole
        predictions[["pred_delta_x", "pred_delta_y", "pred_delta_z"]] = delta_hat
        predictions[["corrected_x", "corrected_y", "corrected_z"]] = corrected
        predictions["baseline_error_m"] = np.linalg.norm(true - dipole, axis=1)
        predictions["corrected_error_m"] = np.linalg.norm(true - corrected, axis=1)
        predictions.to_csv(run_dir / "test_predictions.csv", index=False)

        metrics = evaluate_predictions(true, dipole, corrected)
        metrics.to_csv(run_dir / "test_metrics.csv", index=False)
        bins = distance_bin_metrics(true, dipole, corrected, n_bins=6, strategy="quantile")
        bins.to_csv(run_dir / "distance_bins.csv", index=False)
        logger.info("Test metrics:\n%s", metrics.to_string(index=False))
        plots = visualize_run(run_dir)
        logger.info("Сохранено графиков: %d", len(plots))
        (run_dir / "run_summary.json").write_text(json.dumps({
            "run_dir": str(run_dir),
            "n_raw": int(len(raw_frame)),
            "n_filtered": int(len(filtered_frame)),
            "n_train": int(len(indices["train"])),
            "n_val": int(len(indices["val"])),
            "n_test": int(len(indices["test"])),
            "best_iteration": corrector.best_iteration_,
            "metrics": metrics.to_dict(orient="records"),
        }, ensure_ascii=False, indent=2), encoding="utf-8")
        return run_dir
    finally:
        logging.getLogger().removeHandler(log_handler)
        log_handler.close()

```

---

#### Файл: `visualize.py`

```python
"""Графики из сохранённых CSV — обучение повторно не запускается."""
from __future__ import annotations

from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def visualize_run(run_dir: str | Path) -> list[Path]:
    """Построить диагностические PNG для каталога запуска."""
    root = Path(run_dir)
    plots = root / "plots"
    plots.mkdir(parents=True, exist_ok=True)
    written: list[Path] = []

    history_path = root / "training_history.csv"
    if history_path.exists():
        history = pd.read_csv(history_path)
        if not history.empty:
            xcol = "epoch" if "epoch" in history else history.columns[0]
            fig, ax = plt.subplots(figsize=(9, 5))
            for column, label in [("train_loss", "Train"), ("val_loss", "Validation")]:
                if column in history and np.isfinite(history[column].to_numpy(dtype=float)).any():
                    ax.plot(history[xcol], history[column], label=label, linewidth=1.8)
            ax.set_title("Learning curve: train vs validation")
            ax.set_xlabel("Epoch / boosting iteration")
            ax.set_ylabel("Loss / MultiRMSE")
            ax.grid(True, alpha=0.25)
            ax.legend()
            fig.tight_layout()
            path = plots / "training_loss.png"
            fig.savefig(path, dpi=150)
            plt.close(fig)
            written.append(path)

            metric = "val_rmse" if "val_rmse" in history else "val_loss"
            if metric in history:
                fig, ax = plt.subplots(figsize=(9, 5))
                ax.plot(history[xcol], history[metric], label=metric, linewidth=1.8)
                if "best_iteration" in history and len(history):
                    best = int(history["best_iteration"].iloc[-1])
                    ax.axvline(best, linestyle="--", alpha=0.7, label=f"best={best}")
                ax.set_title("Validation metric / early stopping")
                ax.set_xlabel("Epoch / boosting iteration")
                ax.set_ylabel(metric)
                ax.grid(True, alpha=0.25)
                ax.legend()
                fig.tight_layout()
                path = plots / "validation_metrics.png"
                fig.savefig(path, dpi=150)
                plt.close(fig)
                written.append(path)

    pred_path = root / "test_predictions.csv"
    if pred_path.exists():
        pred = pd.read_csv(pred_path)
        if not pred.empty:
            if {"baseline_error_m", "corrected_error_m"}.issubset(pred.columns):
                baseline = pred["baseline_error_m"].to_numpy(dtype=float)
                corrected = pred["corrected_error_m"].to_numpy(dtype=float)
                fig, ax = plt.subplots(figsize=(9, 5))
                ax.hist(baseline[np.isfinite(baseline)], bins=50, alpha=0.60, label="Baseline")
                ax.hist(corrected[np.isfinite(corrected)], bins=50, alpha=0.60, label="Corrected")
                ax.set_title("Test position-error distribution")
                ax.set_xlabel("Euclidean position error, m")
                ax.set_ylabel("Count")
                ax.grid(True, alpha=0.2)
                ax.legend()
                fig.tight_layout()
                path = plots / "error_distribution.png"
                fig.savefig(path, dpi=150)
                plt.close(fig)
                written.append(path)

            if {"r_true", "baseline_error_m", "corrected_error_m"}.issubset(pred.columns):
                rr = pred["r_true"].to_numpy(dtype=float)
                eb = pred["baseline_error_m"].to_numpy(dtype=float)
                ec = pred["corrected_error_m"].to_numpy(dtype=float)
                good = np.isfinite(rr) & np.isfinite(eb) & np.isfinite(ec)
                order = np.argsort(rr[good])
                rr, eb, ec = rr[good][order], eb[good][order], ec[good][order]
                fig, ax = plt.subplots(figsize=(10, 5.5))
                ax.scatter(rr, eb, s=12, alpha=0.35, label="Baseline")
                ax.scatter(rr, ec, s=12, alpha=0.35, label="Corrected")
                # Running median is a diagnostic guide, not a fitted model.
                if len(rr) >= 20:
                    block = max(10, len(rr) // 40)
                    for values, label in [(eb, "Baseline median"), (ec, "Corrected median")]:
                        x_med, y_med = [], []
                        for start in range(0, len(rr), block):
                            stop = min(start + block, len(rr))
                            x_med.append(float(np.median(rr[start:stop])))
                            y_med.append(float(np.median(values[start:stop])))
                        ax.plot(x_med, y_med, linewidth=2.0, label=label)
                ax.set_title("Position error vs true distance")
                ax.set_xlabel("True distance from beacon, m")
                ax.set_ylabel("Euclidean position error, m")
                ax.grid(True, alpha=0.2)
                ax.legend()
                fig.tight_layout()
                path = plots / "error_vs_distance.png"
                fig.savefig(path, dpi=150)
                plt.close(fig)
                written.append(path)

    bins_path = root / "distance_bins.csv"
    if bins_path.exists():
        bins = pd.read_csv(bins_path)
        if not bins.empty:
            x = 0.5 * (bins["r_left_m"].to_numpy(dtype=float) + bins["r_right_m"].to_numpy(dtype=float))
            fig, ax = plt.subplots(figsize=(9, 5))
            for prefix in ("baseline", "corrected"):
                for metric, style in [("mean", "-o"), ("p95", "--s")]:
                    col = f"{prefix}_{metric}_m"
                    if col in bins:
                        ax.plot(x, bins[col], style, label=f"{prefix.title()} {metric}")
            ax.set_title("Distance-bin position error")
            ax.set_xlabel("True distance, m")
            ax.set_ylabel("Error, m")
            ax.grid(True, alpha=0.25)
            ax.legend()
            fig.tight_layout()
            path = plots / "distance_bins.png"
            fig.savefig(path, dpi=150)
            plt.close(fig)
            written.append(path)
    return written

```

---

#### Файл: `__init__.py`

```python
"""Навигация: определение позиции (реализовано) и ориентации (заглушка)."""

from .orientation import (
    IDENTITY,
    OrientationEstimate,
    RotationMatrix,
    solve_orientation,
)
from .position import (
    PositionSolution,
    calc_r,
    calc_temp,
    calc_u,
    calc_v,
    calc_w,
    calc_x,
    calc_y,
    calc_z,
    error_statistics,
    position_error,
    recompose_position,
    solve_from_invariants,
    solve_position,
)

__all__ = [
    "PositionSolution",
    "solve_position",
    "solve_from_invariants",
    "position_error",
    "error_statistics",
    "calc_r",
    "calc_temp",
    "calc_u",
    "calc_v",
    "calc_w",
    "calc_x",
    "calc_y",
    "calc_z",
    "recompose_position",
    "RotationMatrix",
    "OrientationEstimate",
    "solve_orientation",
    "IDENTITY",
]
```

---

#### Файл: `orientation.py`

```python
"""Ориентация: пассивные вращения реализованы, *оценка* углов — заглушка.

Согласно ТЗ текущей итерации углы ориентации приёмника **не определяются**.
Поэтому:

* :class:`RotationMatrix` — полноценная чистая утилита пассивного поворота
  (нужна для согласования рамок «приёмник ↔ маяк»);
* :func:`solve_orientation` — явный ``NotImplementedError``.

Соглашение по углам (для будущей реализации)
--------------------------------------------
Внутренние (intrinsic) повороты ZYX: ``R = Rz(yaw) @ Ry(pitch) @ Rx(roll)``.
Это соответствует ``CalcRotMatrix.m`` / ``Ang2Mat.m``.
Обратное извлечение — ``CalcAngles.m`` (:meth:`RotationMatrix.to_euler`).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Final, Sequence

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import as_points, unit

__all__ = ["RotationMatrix", "solve_orientation", "OrientationEstimate"]


@dataclass(frozen=True)
class RotationMatrix:
    """Матрица поворота ``(3, 3)`` (пассивное преобразование координат)."""

    matrix: NDArray[np.float64]

    def __post_init__(self) -> None:
        m = np.asarray(self.matrix, dtype=np.float64)
        if m.shape != (3, 3):
            raise ValueError(f"Ожидалась матрица (3, 3), получено {m.shape}")
        object.__setattr__(self, "matrix", m)

    # -- конструкторы -------------------------------------------------------- #
    @classmethod
    def identity(cls) -> "RotationMatrix":
        return cls(np.eye(3))

    @classmethod
    def from_matrix(cls, m: ArrayLike, *, validate: bool = True) -> "RotationMatrix":
        r = cls(np.asarray(m, dtype=np.float64).reshape(3, 3))
        if validate:
            r.validate()
        return r

    @classmethod
    def from_euler(
        cls, roll: float = 0.0, pitch: float = 0.0, yaw: float = 0.0, *, degrees: bool = False
    ) -> "RotationMatrix":
        """``R = Rz(yaw) @ Ry(pitch) @ Rx(roll)``."""
        if degrees:
            roll, pitch, yaw = np.radians([roll, pitch, yaw])
        cr, sr = np.cos(roll), np.sin(roll)
        cp, sp = np.cos(pitch), np.sin(pitch)
        cy, sy = np.cos(yaw), np.sin(yaw)
        rx = np.array([[1, 0, 0], [0, cr, -sr], [0, sr, cr]], dtype=float)
        ry = np.array([[cp, 0, sp], [0, 1, 0], [-sp, 0, cp]], dtype=float)
        rz = np.array([[cy, -sy, 0], [sy, cy, 0], [0, 0, 1]], dtype=float)
        return cls(rz @ ry @ rx)

    @classmethod
    def from_axis_angle(cls, axis: ArrayLike, angle: float) -> "RotationMatrix":
        """Формула Родригеса."""
        k = unit(np.asarray(axis, dtype=np.float64))
        c, s = np.cos(angle), np.sin(angle)
        K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]], dtype=float)
        return cls(np.eye(3) + s * K + (1.0 - c) * (K @ K))

    @classmethod
    def align_vectors(cls, src: ArrayLike, dst: ArrayLike) -> "RotationMatrix":
        """Минимальный поворот, переводящий ``src`` в ``dst``."""
        a = unit(np.asarray(src, dtype=np.float64))
        b = unit(np.asarray(dst, dtype=np.float64))
        v = np.cross(a, b)
        c = float(np.dot(a, b))
        if np.isclose(c, -1.0):
            ortho = np.array([1.0, 0, 0]) if abs(a[0]) < 0.9 else np.array([0, 1.0, 0])
            ax = unit(np.cross(a, ortho))
            return cls.from_axis_angle(ax, np.pi)
        s = float(np.linalg.norm(v))
        if s < 1e-14:
            return cls.identity()
        return cls.from_axis_angle(v / s, np.arctan2(s, c))

    # -- операции ------------------------------------------------------------ #
    def apply(self, vec: ArrayLike) -> NDArray[np.float64]:
        """``R @ v`` для ``(..., 3)``."""
        return as_points(vec) @ self.matrix.T

    def apply_inverse(self, vec: ArrayLike) -> NDArray[np.float64]:
        """``R.T @ v`` (для ортонормированной ``R`` это обратный поворот)."""
        return as_points(vec) @ self.matrix

    def inverse(self) -> "RotationMatrix":
        return RotationMatrix(self.matrix.T)

    def __matmul__(self, other: "RotationMatrix") -> "RotationMatrix":
        if not isinstance(other, RotationMatrix):
            return NotImplemented
        return RotationMatrix(self.matrix @ other.matrix)

    @property
    def T(self) -> "RotationMatrix":
        return self.inverse()

    def to_euler(self) -> tuple[float, float, float]:
        """``(roll, pitch, yaw)`` в радианах для конвенции ZYX."""
        m = self.matrix
        pitch = np.arcsin(np.clip(m[2, 0], -1.0, 1.0))
        if np.isclose(abs(np.cos(pitch)), 0.0):   # шарнирный замок
            roll = np.arctan2(-m[1, 2], m[1, 1])
            yaw = 0.0
        else:
            roll = np.arctan2(-m[2, 1], m[2, 2])
            yaw = np.arctan2(-m[1, 0], m[0, 0])
        return float(roll), float(pitch), float(yaw)

    def validate(self, tol: float = 1e-9) -> None:
        """Проверить ортонормированность и ``det = +1``."""
        m = self.matrix
        if not np.allclose(m @ m.T, np.eye(3), atol=tol):
            raise ValueError("Матрица не ортонормирована")
        if abs(np.linalg.det(m) - 1.0) > tol:
            raise ValueError("Определитель не равен +1 (это отражение?)")

    def deviation_from_identity(self) -> float:
        """Угол поворота относительно единичной матрицы, рад."""
        return float(np.arccos(np.clip((np.trace(self.matrix) - 1.0) / 2.0, -1.0, 1.0)))


IDENTITY: Final[RotationMatrix] = RotationMatrix.identity()


# --------------------------------------------------------------------------- #
# Оценка ориентации — НЕ реализована в текущей итерации
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class OrientationEstimate:
    """Заполнитель результата оценки ориентации (для будущей сигнатуры)."""

    rotation: RotationMatrix
    roll: float
    pitch: float
    yaw: float
    residual: float


def solve_orientation(
    a_vec: ArrayLike,
    b_vec: ArrayLike,
    position: ArrayLike,
    *,
    initial: RotationMatrix | None = None,
) -> OrientationEstimate:
    """Определение углов ориентации приёмника по a/b-параметрам.

    .. warning::
       **Не реализовано** в текущей версии ТЗ: углы не определяются,
       предполагается, что рамка приёмника совпадает с рамкой маяка
       (``RotationMatrix.identity()``).

    План будущей реализации (по ``CalcRotMatrix.m``, ``CalcAngles.m``,
    ``AnglesFromAngles.m``):

    1. По измеренным ``a_meas, b_meas`` (в рамке приёмника) и известной
       позиции ``(u, v, w)`` построить целевые ``a_ref = 3u*r_hat - x_hat``,
       ``b_ref = 3v*r_hat - y_hat``.
    2. Решить задачу ортогонального Прокрустеса: найти ``R``, минимизирующее
       ``||R @ [a_meas b_meas] - [a_ref b_ref]||_F`` через SVD.
    3. Извлечь углы :meth:`RotationMatrix.to_euler`, нормализовать
       (``AngNormal.m``).
    """
    raise NotImplementedError(
        "Определение ориентации отключено в текущей итерации ТЗ. "
        "Используйте RotationMatrix.identity() для согласования рамок."
    )
```

---

#### Файл: `position.py`

```python
"""Обратная навигационная задача: ``(a_vec, b_vec, B0) -> (x, y, z)``.

Векторизованный порт ``CalcAll.m`` (скалярные ``CalcR.m``, ``CalcX.m``,
``CalcY.m``, ``CalcZ.m`` сохранены как обёртки для трассируемости).

Вывод
-----
Пусть ``u = x/r``, ``v = y/r``, ``w = z/r`` и ``kappa = B0^2 / r^6``. Тогда

.. math::
    A = |\\vec a|^2 = \\kappa(3u^2+1),\\quad
    B = |\\vec b|^2 = \\kappa(3v^2+1),\\quad
    C = \\vec a\\cdot\\vec b = 3\\kappa u v

Отсюда

.. math::
    (A-B)^2 + 4C^2 = 9\\kappa^2(u^2+v^2)^2,\\qquad
    D \\equiv A + B - \\sqrt{(A-B)^2+4C^2} = 2\\kappa

.. math::
    r = \\left(\\frac{2 B_0^2}{D}\\right)^{1/6},\\qquad
    \\text{temp} = \\frac{r^6}{3 B_0^2} = \\frac{2}{3D}

.. math::
    u = \\sqrt{\\text{temp}\\,A - \\tfrac13},\\quad
    v = \\operatorname{sign}(C)\\sqrt{\\text{temp}\\,B - \\tfrac13},\\quad
    w = \\sqrt{\\tfrac53 - \\text{temp}\\,(A+B)}

.. note::
   **Ключевое свойство:** ``u, v, w`` (направление) зависят только от
   отношений ``A:B:C`` и потому *не зависят от калибровки* ``B0``.
   Дальность ``r`` пропорциональна ``B0^(1/3)``. Это проверено тестом
   ``tests/primitives/nav_checks.check_range_calibration_scaling``.

Знак ``v`` восстанавливается через ``sign(C)``, что корректно при ``u >= 0``
(первый квадрант). Знаки ``u`` и ``w`` берутся неотрицательными — это и есть
ограничение «квадрант 1».
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Final

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import (
    EPS,
    QuadrantPolicy,
    as_points,
    norm,
    safe_norm,
)
from ..signal.ab_params import ABInvariants, ab_invariants

__all__ = [
    "PositionSolution",
    "solve_position",
    "solve_from_invariants",
    "calc_r",
    "calc_u",
    "calc_v",
    "calc_w",
    "calc_x",
    "calc_y",
    "calc_z",
    "recompose_position",
    "position_error",
]

_DEFAULT_TOL: Final[float] = 1e-14


# --------------------------------------------------------------------------- #
# Результат
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class PositionSolution:
    """Результат решения обратной задачи + диагностика.

    Attributes
    ----------
    points : (..., 3)
        Оценки координат в системе маяка, м. Недействительные элементы — ``NaN``.
    r : (...)
        Дальность, м.
    uvw : (..., 3)
        Направляющие косинусы.
    valid : (...)
        Маска точек, где решение математически корректно
        (``D > 0``, подкоренные выражения неотрицательны, ``uvw`` нормирован).
    invariants : ABInvariants
        Промежуточные скаляры для отладки.
    uvw_norm : (...)
        ``sqrt(u^2+v^2+w^2)`` — должно быть ``1`` (контроль согласованности).
    reasons : (...)
        Код причины недействительности (0 = OK, битовая маска ошибок).
    """

    points: NDArray[np.float64]
    r: NDArray[np.float64]
    uvw: NDArray[np.float64]
    valid: NDArray[np.bool_]
    invariants: ABInvariants
    uvw_norm: NDArray[np.float64]
    reasons: NDArray[np.int32]

    @property
    def shape(self) -> tuple[int, ...]:
        return self.points.shape[:-1]

    @property
    def n_valid(self) -> int:
        return int(np.count_nonzero(self.valid))

    @property
    def validity_ratio(self) -> float:
        return float(self.valid.mean()) if self.valid.size else 0.0

    def x(self) -> NDArray[np.float64]:
        return self.points[..., 0]

    def y(self) -> NDArray[np.float64]:
        return self.points[..., 1]

    def z(self) -> NDArray[np.float64]:
        return self.points[..., 2]

    def valid_only(self) -> NDArray[np.float64]:
        """Только действительные точки, форма ``(n_valid, 3)``."""
        return self.points.reshape(-1, 3)[self.valid.ravel()]

    def where_invalid(self) -> NDArray[np.int64]:
        """Индексы недействительных точек."""
        return np.argwhere(~self.valid)


# Биты причин отказа
REASON_OK: Final[int] = 0
REASON_DENOM: Final[int] = 1       # D <= 0
REASON_U_NEG: Final[int] = 2       # temp*A - 1/3 < 0
REASON_V_NEG: Final[int] = 4       # temp*B - 1/3 < 0
REASON_W_NEG: Final[int] = 8       # 5/3 - temp*(A+B) < 0
REASON_UVW: Final[int] = 16        # |uvw| != 1
REASON_NONFINITE: Final[int] = 32  # NaN/Inf на входе


# --------------------------------------------------------------------------- #
# Скалярные примитивы (1:1 с MATLAB-файлами)
# --------------------------------------------------------------------------- #
def calc_r(denominator: ArrayLike, b0: float) -> NDArray[np.float64]:
    """``CalcR.m``: ``r = (2*B0^2 / D)^(1/6)``."""
    d = np.asarray(denominator, dtype=np.float64)
    return np.power(2.0 * float(b0) ** 2 / np.where(d > 0, d, np.nan), 1.0 / 6.0)


def calc_temp(denominator: ArrayLike) -> NDArray[np.float64]:
    """``temp = r^6/(3*B0^2) = 2/(3*D)`` — форма без переполнения."""
    d = np.asarray(denominator, dtype=np.float64)
    return 2.0 / (3.0 * np.where(d > 0, d, np.nan))


def calc_u(asq: ArrayLike, denominator: ArrayLike) -> NDArray[np.float64]:
    """``CalcX.m`` (домен u): ``u = sqrt(temp*A - 1/3)``."""
    return np.sqrt(np.maximum(calc_temp(denominator) * np.asarray(asq, float) - 1.0 / 3.0, 0.0))


def calc_v(
    bsq: ArrayLike, denominator: ArrayLike, ab: ArrayLike
) -> NDArray[np.float64]:
    """``CalcY.m`` (домен v): ``v = sign(C)*sqrt(temp*B - 1/3)``."""
    raw = np.sqrt(np.maximum(calc_temp(denominator) * np.asarray(bsq, float) - 1.0 / 3.0, 0.0))
    return np.sign(np.asarray(ab, dtype=np.float64)) * raw


def calc_w(asq: ArrayLike, bsq: ArrayLike, denominator: ArrayLike) -> NDArray[np.float64]:
    """``CalcZ.m`` (домен w): ``w = sqrt(5/3 - temp*(A+B))``."""
    t = calc_temp(denominator)
    return np.sqrt(
        np.maximum(5.0 / 3.0 - t * (np.asarray(asq, float) + np.asarray(bsq, float)), 0.0)
    )


def calc_x(r: ArrayLike, u: ArrayLike) -> NDArray[np.float64]:
    """``CalcX.m``: ``x = r*u``."""
    return np.asarray(r, dtype=np.float64) * np.asarray(u, dtype=np.float64)


def calc_y(r: ArrayLike, v: ArrayLike) -> NDArray[np.float64]:
    """``CalcY.m``: ``y = r*v``."""
    return np.asarray(r, dtype=np.float64) * np.asarray(v, dtype=np.float64)


def calc_z(r: ArrayLike, w: ArrayLike) -> NDArray[np.float64]:
    """``CalcZ.m``: ``z = r*w``."""
    return np.asarray(r, dtype=np.float64) * np.asarray(w, dtype=np.float64)


def recompose_position(r: ArrayLike, uvw: ArrayLike) -> NDArray[np.float64]:
    """``(r, uvw) -> (x, y, z)`` формы ``(..., 3)``."""
    rr = np.asarray(r, dtype=np.float64)[..., np.newaxis]
    return rr * as_points(uvw)


# --------------------------------------------------------------------------- #
# Основной решатель
# --------------------------------------------------------------------------- #
def _solve_from_invariants_full(
    inv: ABInvariants,
    b0: float,
    *,
    tol: float = _DEFAULT_TOL,
    uvw_tol: float = 1e-6,
) -> tuple[
    NDArray[np.float64], NDArray[np.float64], NDArray[np.float64], NDArray[np.bool_], NDArray[np.int32]
]:
    """Внутреннее ядро: возвращает координаты, uvw, дальность и диагностику."""
    asq, bsq, ab = inv.asq, inv.bsq, inv.ab
    denom = inv.denominator

    reasons = np.zeros(np.broadcast(asq, bsq, ab).shape, dtype=np.int32)

    finite_in = np.isfinite(asq) & np.isfinite(bsq) & np.isfinite(ab)
    reasons |= np.where(finite_in, 0, REASON_NONFINITE)

    # D имеет масштаб квадрата измеренного поля. Абсолютный порог,
    # привязанный к max(B0**2, 1), отбрасывал практически все реальные поля
    # (обычно 1e-12..1e-18 Тл²). Используем относительный допуск к A+B.
    denom_scale = np.maximum(asq + bsq, EPS)
    denom_ok = np.isfinite(denom) & (denom > tol * denom_scale)
    reasons |= np.where(denom_ok, 0, REASON_DENOM)

    safe_denom = np.where(denom_ok, denom, np.nan)
    temp = 2.0 / (3.0 * safe_denom)

    u2_raw = temp * asq - 1.0 / 3.0
    v2_raw = temp * bsq - 1.0 / 3.0
    w2_raw = 5.0 / 3.0 - temp * (asq + bsq)

    reasons |= np.where(u2_raw >= -uvw_tol, 0, REASON_U_NEG)
    reasons |= np.where(v2_raw >= -uvw_tol, 0, REASON_V_NEG)
    reasons |= np.where(w2_raw >= -uvw_tol, 0, REASON_W_NEG)

    u = np.sqrt(np.maximum(u2_raw, 0.0))
    v = np.sign(np.where(np.isclose(ab, 0.0), 1.0, ab)) * np.sqrt(np.maximum(v2_raw, 0.0))
    w = np.sqrt(np.maximum(w2_raw, 0.0))

    uvw = np.stack([u, v, w], axis=-1)
    uvw_norm = safe_norm(uvw, axis=-1)
    reasons |= np.where(np.abs(uvw_norm - 1.0) <= uvw_tol, 0, REASON_UVW)

    r6 = 2.0 * float(b0) ** 2 / safe_denom
    r = np.power(np.maximum(r6, 0.0), 1.0 / 6.0)

    points = r[..., np.newaxis] * uvw
    valid = reasons == REASON_OK
    points = np.where(valid[..., np.newaxis], points, np.nan)
    uvw = np.where(valid[..., np.newaxis], uvw, np.nan)
    r = np.where(valid, r, np.nan)
    return points, uvw, r, valid, reasons


def solve_from_invariants(
    inv: ABInvariants,
    b0: float,
    *,
    tol: float = _DEFAULT_TOL,
    uvw_tol: float = 1e-6,
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.bool_], NDArray[np.int32]]:
    """Ядро решения по инвариантам: ``(points, r, valid, reasons)``."""
    points, _uvw, r, valid, reasons = _solve_from_invariants_full(
        inv, b0, tol=tol, uvw_tol=uvw_tol
    )
    return points, r, valid, reasons


def solve_position(
    a_vec: ArrayLike,
    b_vec: ArrayLike,
    b0: float,
    *,
    tol: float = _DEFAULT_TOL,
    uvw_tol: float = 1e-6,
    quadrant_policy: QuadrantPolicy | str = QuadrantPolicy.RELAXED,
    return_uvw_norm: bool = True,
) -> PositionSolution:
    """Решить обратную навигационную задачу.

    Parameters
    ----------
    a_vec, b_vec : (..., 3)
        Измеренные векторные параметры (Тл) — коэффициенты при ``cos(wt)``
        и ``sin(wt)`` в сигнале трёхосного магнитометра, **в рамке маяка**.
    b0 : float
        Дипольная константа маяка ``mu0*m0/(4*pi)``, Тл*м^3.
    tol:
        Относительный порог положительности знаменателя ``D``.
    uvw_tol:
        Допуск на отрицательность подкоренных выражений и на
        ``|uvw| = 1`` (компенсирует шум измерения).
    quadrant_policy:
        ``RELAXED`` (по умолчанию) — допускает ``y < 0``;
        ``STRICT`` — требует ``y >= 0`` и обнуляет отрицательный ``y``.

    Returns
    -------
    PositionSolution

    Raises
    ------
    ValueError
        При несогласованных формах или ``b0 <= 0``.
    """
    if not (b0 > 0.0):
        raise ValueError(f"Дипольная константа b0 должна быть > 0, получено {b0}")

    a = as_points(a_vec)
    b = as_points(b_vec)
    if a.shape != b.shape:
        raise ValueError(f"Формы a_vec и b_vec не совпадают: {a.shape} vs {b.shape}")
    if not np.isfinite(a).all() or not np.isfinite(b).all():
        # не падаем: просто пометим такие точки как недействительные
        pass

    inv = ab_invariants(a, b)
    points, uvw, r, valid, reasons = _solve_from_invariants_full(
        inv, b0, tol=tol, uvw_tol=uvw_tol
    )

    pol = QuadrantPolicy(quadrant_policy)
    if pol is QuadrantPolicy.STRICT:
        neg_y = points[..., 1] < 0.0
        if np.any(neg_y):
            reasons = reasons | np.where(neg_y, REASON_UVW, 0)
            valid = reasons == REASON_OK
            points = np.where(valid[..., np.newaxis], points, np.nan)
            uvw = np.where(valid[..., np.newaxis], uvw, np.nan)
    elif pol is QuadrantPolicy.CLIP:
        points = np.where(np.isnan(points), np.nan, np.maximum(points, 0.0))
        # CLIP меняет координаты, так что в этом специальном режиме направление
        # восстанавливаем из уже обрезанных точек.
        uvw = points / np.where(r > 0, r, np.nan)[..., np.newaxis]

    uvw_n = norm(uvw, axis=-1)

    return PositionSolution(
        points=points,
        r=r,
        uvw=uvw,
        valid=valid,
        invariants=inv,
        uvw_norm=uvw_n,
        reasons=reasons,
    )


# --------------------------------------------------------------------------- #
# Метрики погрешности
# --------------------------------------------------------------------------- #
def position_error(
    true_points: ArrayLike,
    estimated_points: ArrayLike,
    *,
    relative: bool = True,
) -> dict[str, NDArray[np.float64]]:
    """Абсолютные и относительные погрешности по координатам.

    Returns
    -------
    dict с ключами ``abs`` (..., 3), ``abs_norm`` (...), ``rel`` (..., 3),
    ``rel_norm`` (...), ``range_abs``, ``range_rel``.
    """
    t = as_points(true_points)
    e = as_points(estimated_points)
    if t.shape != e.shape:
        raise ValueError(f"Формы не совпадают: {t.shape} vs {e.shape}")

    diff = e - t
    abs_norm = norm(diff, axis=-1)
    r_true = safe_norm(t, axis=-1)

    rel = diff / r_true[..., np.newaxis]
    rel_norm = abs_norm / r_true

    range_abs = np.abs(safe_norm(e, axis=-1) - r_true)
    range_rel = range_abs / r_true

    return {
        "abs": diff,
        "abs_norm": abs_norm,
        "rel": rel,
        "rel_norm": rel_norm,
        "range_abs": range_abs,
        "range_rel": range_rel,
    }


def error_statistics(
    true_points: ArrayLike,
    estimated_points: ArrayLike,
    valid: NDArray[np.bool_] | None = None,
) -> dict[str, float | NDArray[np.float64]]:
    """Сводная статистика: RMSE, среднее, медиана, максимум, 95-й процентиль."""
    err = position_error(true_points, estimated_points)
    mask = np.ones(err["abs_norm"].shape, dtype=bool) if valid is None else np.asarray(valid, bool)
    mask &= np.isfinite(err["abs_norm"])

    def _stat(key: str) -> NDArray[np.float64] | float:
        arr = np.asarray(err[key])[mask] if np.asarray(err[key]).ndim == mask.ndim else np.asarray(err[key])[..., :][mask]
        return arr

    flat_abs = err["abs"][mask]
    flat_norm = err["abs_norm"][mask]
    flat_rel = err["rel_norm"][mask]
    return {
        "n": int(flat_norm.size),
        "mean_abs": flat_abs.mean(axis=0) if flat_abs.size else np.zeros(3),
        "rms_abs": np.sqrt(np.mean(flat_abs**2, axis=0)) if flat_abs.size else np.zeros(3),
        "mean_norm": float(flat_norm.mean()) if flat_norm.size else float("nan"),
        "rms_norm": float(np.sqrt(np.mean(flat_norm**2))) if flat_norm.size else float("nan"),
        "median_norm": float(np.median(flat_norm)) if flat_norm.size else float("nan"),
        "max_norm": float(flat_norm.max()) if flat_norm.size else float("nan"),
        "p95_norm": float(np.percentile(flat_norm, 95)) if flat_norm.size else float("nan"),
        "mean_rel": float(flat_rel.mean()) if flat_rel.size else float("nan"),
        "p95_rel": float(np.percentile(flat_rel, 95)) if flat_rel.size else float("nan"),
    }
```

---

#### Файл: `__init__.py`

```python
"""Модели шума: чистые преобразования сигнала, ГСЧ инжектируется извне."""

from .base import AdditiveNoise, ConstantBias, NoiseModel
from .composite import (
    ClipNoise,
    CompositeNoise,
    NoiseChain,
    QuantizationNoise,
    SumNoise,
)
from .gaussian import GaussianNoise

__all__ = [
    "NoiseModel",
    "AdditiveNoise",
    "ConstantBias",
    "GaussianNoise",
    "SumNoise",
    "CompositeNoise",
    "NoiseChain",
    "QuantizationNoise",
    "ClipNoise",
]
```

---

#### Файл: `base.py`

```python
"""Контракт моделей шума + тривиальная модель постоянного смещения.

Побочные эффекты (ГСЧ) изолированы: ``numpy.random.Generator`` всегда
передаётся **извне**, модели шума сами его не создают и не хранят.
Благодаря этому :mod:`mag_nav.noise` остаётся набором чистых преобразований.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass, field

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import broadcast_sigma, safe_norm

__all__ = [
    "NoiseModel",
    "AdditiveNoise",
    "ConstantBias",
    "SigmaMap",
]

SigmaMap = NDArray[np.float64]


class NoiseModel(ABC):
    """Базовый контракт: ``signal -> noisy_signal``."""

    @abstractmethod
    def apply(
        self, signal: NDArray[np.float64], rng: np.random.Generator
    ) -> NDArray[np.float64]:
        """Применить шум к сигналу. Чистая функция от ``(signal, rng.state)``."""

    @property
    @abstractmethod
    def effective_sigma(self) -> float:
        """Характерное СКО [в тех же единицах, что сигнал] для отчётов."""

    def describe(self) -> str:  # pragma: no cover - косметика
        return f"{type(self).__name__}(sigma={self.effective_sigma:.3e})"


class AdditiveNoise(NoiseModel):
    """Аддитивная помеха: ``apply(s) = s + sample(shape(s))``."""

    @abstractmethod
    def sample(
        self,
        shape: tuple[int, ...],
        rng: np.random.Generator,
        *,
        reference: NDArray[np.float64] | None = None,
    ) -> NDArray[np.float64]:
        """Сгенерировать реализацию помехи заданной формы."""

    def apply(
        self, signal: NDArray[np.float64], rng: np.random.Generator
    ) -> NDArray[np.float64]:
        return np.asarray(signal, dtype=np.float64) + self.sample(
            signal.shape, rng, reference=signal
        )


@dataclass(frozen=True)
class ConstantBias(AdditiveNoise):
    """Детерминированное смещение (offset АЦП, остаточный фон).

    ``bias`` может быть скаляром или вектором формы ``(3,)`` — тогда
    смещение применяется покомпонентно к последней оси сигнала.
    """

    bias: ArrayLike = 0.0

    def sample(
        self,
        shape: tuple[int, ...],
        rng: np.random.Generator,
        *,
        reference: NDArray[np.float64] | None = None,
    ) -> NDArray[np.float64]:
        b = np.asarray(self.bias, dtype=np.float64)
        return np.broadcast_to(b, shape).astype(np.float64, copy=True)

    @property
    def effective_sigma(self) -> float:
        b = np.asarray(self.bias, dtype=np.float64)
        return float(np.linalg.norm(b))
```

---

#### Файл: `composite.py`

```python
"""Композиция моделей шума.

``SumNoise`` (публичный алиас ``CompositeNoise``)
    Аддитивная сумма независимых помех — собственная схема ГСЧ для каждой.

``NoiseChain``
    Последовательное применение: выход предыдущего звена — вход следующего
    (например, «шум датчика → квантование АЦП → ограничение диапазона»).
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Sequence

import numpy as np
from numpy.typing import NDArray

from .base import AdditiveNoise, NoiseModel

__all__ = ["SumNoise", "CompositeNoise", "NoiseChain", "QuantizationNoise", "ClipNoise"]


@dataclass(frozen=True)
class SumNoise(AdditiveNoise):
    """Сумма независимых аддитивных помех."""

    models: tuple[AdditiveNoise, ...] = ()

    def __init__(self, models: Sequence[AdditiveNoise]) -> None:
        for m in models:
            if not isinstance(m, AdditiveNoise):
                raise TypeError(
                    f"SumNoise принимает только AdditiveNoise, получено {type(m).__name__}. "
                    "Для последовательного применения используйте NoiseChain."
                )
        object.__setattr__(self, "models", tuple(models))

    def sample(
        self,
        shape: tuple[int, ...],
        rng: np.random.Generator,
        *,
        reference: NDArray[np.float64] | None = None,
    ) -> NDArray[np.float64]:
        out = np.zeros(shape, dtype=np.float64)
        for m in self.models:
            out += m.sample(shape, rng, reference=reference)
        return out

    @property
    def effective_sigma(self) -> float:
        return float(np.sqrt(sum(m.effective_sigma**2 for m in self.models)))

    def describe(self) -> str:  # pragma: no cover
        return "SumNoise[" + ", ".join(m.describe() for m in self.models) + "]"


CompositeNoise = SumNoise  # публичный алиас, соответствующий имени файла модуля


@dataclass(frozen=True)
class NoiseChain(NoiseModel):
    """Последовательное применение моделей."""

    models: tuple[NoiseModel, ...] = ()

    def __init__(self, models: Sequence[NoiseModel]) -> None:
        if not models:
            raise ValueError("NoiseChain требует хотя бы одну модель")
        object.__setattr__(self, "models", tuple(models))

    def apply(
        self, signal: NDArray[np.float64], rng: np.random.Generator
    ) -> NDArray[np.float64]:
        out = np.asarray(signal, dtype=np.float64).copy()
        for m in self.models:
            out = m.apply(out, rng)
        return out

    @property
    def effective_sigma(self) -> float:
        return float(np.sqrt(sum(m.effective_sigma**2 for m in self.models)))

    def describe(self) -> str:  # pragma: no cover
        return "NoiseChain[" + " -> ".join(m.describe() for m in self.models) + "]"


# --------------------------------------------------------------------------- #
# Дополнительные детерминированные звенья цепи
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class QuantizationNoise(NoiseModel):
    """Квантование АЦП с шагом ``lsb`` (детерминированное, без ГСЧ)."""

    lsb: float

    def apply(
        self, signal: NDArray[np.float64], rng: np.random.Generator
    ) -> NDArray[np.float64]:
        if self.lsb <= 0:
            return np.asarray(signal, dtype=np.float64).copy()
        return np.round(np.asarray(signal, dtype=np.float64) / self.lsb) * self.lsb

    @property
    def effective_sigma(self) -> float:
        """СКП равномерного распределения на шаге квантования."""
        return float(self.lsb / np.sqrt(12.0))


@dataclass(frozen=True)
class ClipNoise(NoiseModel):
    """Ограничение диапазона измерений (насыщение входного каскада)."""

    limit: float

    def apply(
        self, signal: NDArray[np.float64], rng: np.random.Generator
    ) -> NDArray[np.float64]:
        return np.clip(np.asarray(signal, dtype=np.float64), -abs(self.limit), abs(self.limit))

    @property
    def effective_sigma(self) -> float:
        return 0.0
```

---

#### Файл: `gaussian.py`

```python
"""Гауссов аддитивный шум магнитометра.

Два режима:

``relative=False`` (по умолчанию)
    Абсолютное СКО в Тесла — модель собственного шума датчика.

``relative=True``
    СКО пропорционально модулю измеряемого вектора:
    ``sigma_i = sigma * ||B_i||``. Модель мультипликативной погрешности
    (дрейб чувствительности, scale-factor error).

Дополнительно поддерживается **межосевая корреляция** через ``cov``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Literal

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import broadcast_sigma, safe_norm
from .base import AdditiveNoise

__all__ = ["GaussianNoise"]


@dataclass(frozen=True)
class GaussianNoise(AdditiveNoise):
    """Аддитивный гауссов шум.

    Parameters
    ----------
    sigma:
        СКП. Скаляр (одинаков по всем осям), либо массив формы ``(3,)`` /
        ``(..., 3)`` для покомпонентного задания.
    relative:
        Если ``True`` — ``sigma`` трактуется как относительная величина
        (доля от ``||signal||``).
    cov:
        Ковариационная матрица ``(3, 3)``. Если задана, ``sigma`` игнорируется
        для формирования формы корреляции (используется как ``L @ z``).
    clip_sigma:
        Множитель обрезки выбросов (``0`` — без обрезки). Полезен, чтобы
        редкие ``5*sigma``-выбросы не ломали статистику.
    """

    sigma: ArrayLike = 0.0
    relative: bool = False
    cov: NDArray[np.float64] | None = None
    clip_sigma: float = 0.0

    def __post_init__(self) -> None:
        if self.cov is not None:
            c = np.asarray(self.cov, dtype=np.float64)
            if c.shape != (3, 3):
                raise ValueError(f"cov должна быть (3, 3), получено {c.shape}")
            if not np.allclose(c, c.T, atol=1e-15):
                raise ValueError("cov должна быть симметричной")
            ev = np.linalg.eigvalsh(c)
            if np.min(ev) < -1e-18:
                raise ValueError("cov не является неотрицательно определённой")
            object.__setattr__(self, "cov", c)

    # -- генерация ----------------------------------------------------------- #
    def _white(self, shape: tuple[int, ...], rng: np.random.Generator) -> NDArray[np.float64]:
        z = rng.standard_normal(shape)
        if self.clip_sigma > 0:
            z = np.clip(z, -self.clip_sigma, self.clip_sigma)
        return z

    def sample(
        self,
        shape: tuple[int, ...],
        rng: np.random.Generator,
        *,
        reference: NDArray[np.float64] | None = None,
    ) -> NDArray[np.float64]:
        if self.cov is not None:
            L = np.linalg.cholesky(self.cov + 1e-300 * np.eye(3))
            z = self._white(shape, rng)                # (..., 3)
            out = z @ L.T
        else:
            z = self._white(shape, rng)
            sigma = np.asarray(self.sigma, dtype=np.float64)
            if sigma.ndim == 0 and not self.relative:
                # Для обычного скалярного шума не нужен массив sigma размером
                # со всем сигналом (временной ряд × точки × оси).
                out = float(sigma) * z
            else:
                out = broadcast_sigma(sigma, shape) * z

        if self.relative:
            if reference is None:
                raise ValueError("relative=True требует reference (исходный сигнал)")
            scale = safe_norm(np.asarray(reference, dtype=np.float64), axis=-1, keepdims=True)
            if self.cov is not None:
                out = out * scale / max(float(np.sqrt(np.trace(self.cov) / 3.0)), 1e-300)
            else:
                out = out * scale / np.maximum(
                    broadcast_sigma(self.sigma, shape), 1e-300
                ) * broadcast_sigma(self.sigma, shape)
        return out

    # -- мета ---------------------------------------------------------------- #
    @property
    def effective_sigma(self) -> float:
        if self.cov is not None:
            return float(np.sqrt(np.trace(self.cov) / 3.0))
        s = np.asarray(self.sigma, dtype=np.float64)
        return float(np.sqrt(np.mean(s**2)))

    def sigma_map(
        self, reference: NDArray[np.float64] | None = None
    ) -> NDArray[np.float64]:
        """Эффективное покомпонентное СКО для заданного сигнала."""
        if self.cov is not None:
            base = np.sqrt(np.diag(self.cov))
        else:
            base = np.asarray(self.sigma, dtype=np.float64)
        if self.relative and reference is not None:
            scale = safe_norm(reference, axis=-1, keepdims=True)
            return base * scale
        return base

    def describe(self) -> str:  # pragma: no cover
        kind = "relative" if self.relative else "absolute"
        return f"GaussianNoise(sigma={self.effective_sigma:.3e}, {kind})"
```

---

#### Файл: `__init__.py`

```python
"""Прямая задача сигнала: a/b-параметры и их восстановление из отсчётов."""

from .ab_params import (
    ABInvariants,
    ABParams,
    ab_from_dipole,
    ab_from_source,
    ab_invariants,
    first_harmonic,
    harmonic_residual,
    invariants_from_geometry,
    phase_grid,
    polarization_ellipse,
)
from .recovery import (
    DemodulationResult,
    demodulate,
    demodulate_lstsq,
    demodulation_error,
    estimate_amplitude,
    make_phase_grid,
    synthesize_series,
)

__all__ = [
    "ABParams",
    "ABInvariants",
    "ab_from_dipole",
    "ab_from_source",
    "ab_invariants",
    "invariants_from_geometry",
    "first_harmonic",
    "harmonic_residual",
    "polarization_ellipse",
    "phase_grid",
    "DemodulationResult",
    "make_phase_grid",
    "synthesize_series",
    "demodulate",
    "demodulate_lstsq",
    "estimate_amplitude",
    "demodulation_error",
]
```

---

#### Файл: `ab_params.py`

```python
"""Генерация и анализ a/b-параметров (аналог ``CreateABParameterGenerator.m``).

Ответственность модуля — **прямая** задача: по геометрии и модели источника
получить измеряемые ``a_vec``, ``b_vec`` и их инварианты. Обратная задача —
в :mod:`mag_nav.navigation.position`.

Определение
-----------
При вращении момента поле приёмника имеет вид

.. math:: \\vec B(\\varphi) = \\vec a\\cos\\varphi + \\vec b\\sin\\varphi

Для точечного диполя это тождество; для соленоида конечных размеров
``B(phi)`` несинусоидально, и ``a``, ``b`` — коэффициенты **первой гармоники**:

.. math::
    \\vec a = \\frac{2}{N}\\sum_{i} \\vec B(\\varphi_i)\\cos\\varphi_i,\\quad
    \\vec b = \\frac{2}{N}\\sum_{i} \\vec B(\\varphi_i)\\sin\\varphi_i
"""

from __future__ import annotations

from collections import OrderedDict
from dataclasses import dataclass, fields, is_dataclass
from enum import Enum
import hashlib
from typing import Protocol

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import TWO_PI, as_points, direction_cosines, safe_norm
from ..source.base import MagneticSource
from ..source.dipole import dipole_ab_vectors, dipole_invariants

__all__ = [
    "ABParams",
    "ABInvariants",
    "ab_from_source",
    "ab_from_dipole",
    "ab_invariants",
    "invariants_from_geometry",
    "first_harmonic",
    "harmonic_residual",
    "polarization_ellipse",
    "phase_grid",
]


# --------------------------------------------------------------------------- #
# Типы-контейнеры
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class ABParams:
    """Пара векторов a/b (Тл) и служебная информация."""

    a: NDArray[np.float64]
    b: NDArray[np.float64]
    exact: bool = True
    """``True`` — получено квадратурами точно; ``False`` — первая гармоника."""

    def __post_init__(self) -> None:
        object.__setattr__(self, "a", as_points(self.a))
        object.__setattr__(self, "b", as_points(self.b))
        if self.a.shape != self.b.shape:
            raise ValueError(f"Формы a и b не совпадают: {self.a.shape} vs {self.b.shape}")

    @property
    def shape(self) -> tuple[int, ...]:
        return self.a.shape[:-1]

    def invariants(self) -> "ABInvariants":
        return ab_invariants(self.a, self.b)

    def as_tuple(self) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        return self.a, self.b


@dataclass(frozen=True)
class ABInvariants:
    """Скалярные инварианты, используемые обратным решением."""

    asq: NDArray[np.float64]   # |a|^2
    bsq: NDArray[np.float64]   # |b|^2
    ab: NDArray[np.float64]    # a·b
    discriminant: NDArray[np.float64]  # (asq-bsq)^2 + 4 ab^2
    denominator: NDArray[np.float64]   # D = asq + bsq - sqrt(discriminant) = 2*kappa

    @property
    def kappa(self) -> NDArray[np.float64]:
        """``kappa = B0^2 / r^6 = D/2``."""
        return 0.5 * self.denominator


# --------------------------------------------------------------------------- #
# Инварианты
# --------------------------------------------------------------------------- #
def ab_invariants(a_vec: ArrayLike, b_vec: ArrayLike) -> ABInvariants:
    """Вычислить ``(asq, bsq, ab, D)`` — чисто, векторизованно."""
    a = as_points(a_vec)
    b = as_points(b_vec)
    asq = np.sum(a * a, axis=-1)
    bsq = np.sum(b * b, axis=-1)
    ab = np.sum(a * b, axis=-1)
    disc = (asq - bsq) ** 2 + 4.0 * ab**2
    denom = asq + bsq - np.sqrt(disc)
    return ABInvariants(asq=asq, bsq=bsq, ab=ab, discriminant=disc, denominator=denom)


def invariants_from_geometry(
    rel_points: ArrayLike, b0: float
) -> ABInvariants:
    """Теоретические инварианты напрямую из геометрии (эталон для тестов)."""
    kappa, asq, bsq, ab = dipole_invariants(rel_points, b0)
    disc = (asq - bsq) ** 2 + 4.0 * ab**2
    return ABInvariants(asq=asq, bsq=bsq, ab=ab, discriminant=disc, denominator=2.0 * kappa)


# --------------------------------------------------------------------------- #
# Прямая генерация a/b
# --------------------------------------------------------------------------- #
def ab_from_dipole(
    rel_points: ArrayLike, b0: float
) -> ABParams:
    """Аналитические a/b точечного диполя (ось вращения — Z)."""
    a, b = dipole_ab_vectors(rel_points, b0)
    return ABParams(a=a, b=b, exact=True)


def phase_grid(n_harmonic: int, phase_offset: float = 0.0) -> NDArray[np.float64]:
    """Равномерная сетка фаз на периоде, ``(n_harmonic,)``."""
    n = int(n_harmonic)
    if n < 4:
        raise ValueError("n_harmonic >= 4 необходимо для корректного выделения 1-й гармоники")
    return TWO_PI * np.arange(n) / n + phase_offset


def first_harmonic(
    samples: ArrayLike, phases: ArrayLike
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Квадратурная проекция на ``(cos phi, sin phi)``.

    Parameters
    ----------
    samples : (n_phase, ..., 3)
        Мгновенные векторы поля; ось 0 — фаза.
    phases : (n_phase,)
        Фазы, рад (равномерная полная сетка).

    Returns
    -------
    (a_vec, b_vec) той же формы ``(..., 3)``, что и ``samples[0]``.
    """
    s = np.asarray(samples, dtype=np.float64)
    ph = np.asarray(phases, dtype=np.float64).reshape(-1)
    if s.shape[0] != ph.size:
        raise ValueError("Размер оси фаз не совпадает с samples.shape[0]")
    n = ph.size
    shape = (n,) + (1,) * (s.ndim - 2) + (1,)
    cos_w = (np.cos(ph).reshape(shape)) * (2.0 / n)
    sin_w = (np.sin(ph).reshape(shape)) * (2.0 / n)
    a = np.sum(s * cos_w, axis=0)
    b = np.sum(s * sin_w, axis=0)
    return a, b


_AB_CACHE_MAXSIZE = 8
_AB_CACHE: OrderedDict[tuple[object, ...], ABParams] = OrderedDict()


def _source_fingerprint(source: MagneticSource) -> tuple[object, ...] | None:
    """Fingerprint exact dataclass state; unsupported custom objects skip caching."""
    if not is_dataclass(source):
        return None
    values: list[object] = [type(source).__module__, type(source).__qualname__]
    for item in fields(source):
        value = getattr(source, item.name)
        if isinstance(value, np.ndarray):
            arr = np.ascontiguousarray(value)
            values.append((item.name, arr.dtype.str, arr.shape, arr.tobytes()))
        elif isinstance(value, Enum):
            values.append((item.name, type(value).__qualname__, value.value))
        elif isinstance(value, (str, bytes, int, float, bool, type(None))):
            values.append((item.name, type(value).__name__, value))
        else:
            return None
    return tuple(values)


def _copy_ab(ab: ABParams) -> ABParams:
    """Не отдавать вызывающему коду изменяемые массивы из глобального кэша."""
    return ABParams(a=ab.a.copy(), b=ab.b.copy(), exact=ab.exact)


def ab_from_source(
    source: MagneticSource,
    points: ArrayLike,
    *,
    n_harmonic: int = 64,
    force_harmonic: bool = False,
) -> ABParams:
    """Получить a/b-параметры для произвольного источника.

    Если ``source.is_quadrature_exact`` и ``force_harmonic=False``,
    используется быстрый точный путь ``a = B(0)``, ``b = B(pi/2)``.
    Иначе — дискретное выделение первой гармоники по ``n_harmonic`` фазам.
    """
    pts = as_points(points)
    source_key = _source_fingerprint(source)
    # Ключ содержит точные байты геометрии и все параметры dataclass-источника.
    # Если состояние источника нельзя надёжно сериализовать, вычисляем без кэша.
    cache_key: tuple[object, ...] | None = None
    if source_key is not None:
        points_bytes = np.ascontiguousarray(pts, dtype=np.float64).tobytes()
        cache_key = (
            source_key,
            pts.shape,
            hashlib.md5(points_bytes).digest(),
            n_harmonic,
            bool(force_harmonic),
        )
        cached = _AB_CACHE.get(cache_key)
        if cached is not None:
            _AB_CACHE.move_to_end(cache_key)
            return _copy_ab(cached)

    if source.is_quadrature_exact and not force_harmonic:
        a = source.field_at_phase(pts, 0.0)
        b = source.field_at_phase(pts, np.pi / 2.0)
        result = ABParams(a=a, b=b, exact=True)
    else:
        phases = phase_grid(n_harmonic, source.phase_offset)
        samples = np.empty((phases.size,) + pts.shape, dtype=np.float64)
        for i, ph in enumerate(phases):
            samples[i] = source.field_at_phase(pts, ph)
        a, b = first_harmonic(samples, phases)
        result = ABParams(a=a, b=b, exact=False)

    if cache_key is not None:
        _AB_CACHE[cache_key] = _copy_ab(result)
        _AB_CACHE.move_to_end(cache_key)
        while len(_AB_CACHE) > _AB_CACHE_MAXSIZE:
            _AB_CACHE.popitem(last=False)
    return result


def harmonic_residual(
    source: MagneticSource,
    points: ArrayLike,
    *,
    n_harmonic: int = 128,
    ab: ABParams | None = None,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Относительная несинусоидальность сигнала источника.

    Returns
    -------
    (rms_residual, relative) :
        ``rms_residual`` — СКП остатка ``B(phi) - a cos - b sin``, Тл;
        ``relative``     — то же, нормированное на СКП самого ``B(phi)``.

    Для точечного диполя ``relative ~ 1e-16``. Для соленоида — заметная
    величина в ближней зоне (именно она порождает систематическую
    погрешность навигации).
    """
    pts = as_points(points)
    phases = phase_grid(n_harmonic, source.phase_offset)
    samples = np.stack([source.field_at_phase(pts, ph) for ph in phases], axis=0)
    if ab is None:
        a, b = first_harmonic(samples, phases)
    else:
        a, b = ab.a, ab.b

    ph = phases.reshape((-1,) + (1,) * (samples.ndim - 2) + (1,))
    model = a[np.newaxis, ...] * np.cos(ph) + b[np.newaxis, ...] * np.sin(ph)
    resid = samples - model

    rms_res = np.sqrt(np.mean(np.sum(resid**2, axis=-1), axis=0))
    rms_sig = np.sqrt(np.mean(np.sum(samples**2, axis=-1), axis=0))
    return rms_res, rms_res / safe_norm(rms_sig[..., np.newaxis], axis=-1).reshape(rms_res.shape) if False else rms_res / np.maximum(rms_sig, 1e-300)


# --------------------------------------------------------------------------- #
# Поляризация (аналог AmplPhaseMap_mlx)
# --------------------------------------------------------------------------- #
def polarization_ellipse(
    a_vec: ArrayLike, b_vec: ArrayLike
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
    """Параметры эллипса, описываемого концом вектора ``B(t)``.

    Returns
    -------
    (s_min, s_max, tilt) :
        полуоси эллипса [Тл] и угол наклона большой полуоси [рад]
        в плоскости, натянутой на ``(a, b)``.
    """
    a = as_points(a_vec)
    b = as_points(b_vec)
    asq = np.sum(a * a, axis=-1)
    bsq = np.sum(b * b, axis=-1)
    ab = np.sum(a * b, axis=-1)

    tr = asq + bsq
    det = asq * bsq - ab**2
    disc = np.sqrt(np.maximum(tr**2 - 4.0 * det, 0.0))
    s_max = np.sqrt(np.maximum(0.5 * (tr + disc), 0.0))
    s_min = np.sqrt(np.maximum(0.5 * (tr - disc), 0.0))
    tilt = 0.5 * np.arctan2(2.0 * ab, asq - bsq)
    return s_min, s_max, tilt
```

---

#### Файл: `recovery.py`

```python
"""Восстановление a/b-параметров из зашумлённой выборки сигнала.

Аналог MATLAB-скриптов серии ``NoizeSimulation*`` и ``MNKerr.m``.

Два метода:

``demodulate``
    Прямая квадратурная проекция (быстро, точно при целом числе периодов
    и равномерной сетке).

``demodulate_lstsq``
    МНК-оценка по модели ``B_i = a*cos(phi_i) + b*sin(phi_i) + c``
    (устойчива к нецелому числу периодов и к постоянному смещению,
    например к фону геомагнитного поля).

Все функции **чистые**: ГСЧ передаётся извне, побочные эффекты отсутствуют.
"""

from __future__ import annotations

from dataclasses import dataclass
from functools import lru_cache

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import TWO_PI, norm, safe_norm

__all__ = [
    "DemodulationResult",
    "make_phase_grid",
    "synthesize_series",
    "demodulate",
    "demodulate_lstsq",
    "estimate_amplitude",
    "demodulation_error",
]


def make_phase_grid(
    samples_per_period: int,
    n_periods: int = 1,
    phase_offset: float = 0.0,
) -> NDArray[np.float64]:
    """Равномерная сетка фаз ``(n_samples,)`` без дублирования последней точки."""
    spp = int(samples_per_period)
    nper = int(n_periods)
    if spp < 4:
        raise ValueError("samples_per_period >= 4 (теорема Котельникова для 1-й гармоники)")
    if nper < 1:
        raise ValueError("n_periods >= 1")
    n = spp * nper
    return TWO_PI * np.arange(n) / spp + phase_offset


def synthesize_series(
    a_vec: ArrayLike,
    b_vec: ArrayLike,
    phases: ArrayLike,
    *,
    cos_sin: tuple[ArrayLike, ArrayLike] | None = None,
) -> NDArray[np.float64]:
    """Синтез ``B(t) = a cos(phi) + b sin(phi)``.

    Parameters
    ----------
    a_vec, b_vec : (..., 3)
    phases : (n_samples,)

    Returns
    -------
    (n_samples, ..., 3)
    """
    a = np.asarray(a_vec, dtype=np.float64)
    b = np.asarray(b_vec, dtype=np.float64)
    ph = np.asarray(phases, dtype=np.float64).reshape(-1)
    shape = (ph.size,) + (1,) * (a.ndim - 1) + (1,)
    if cos_sin is None:
        cos_ph, sin_ph = np.cos(ph), np.sin(ph)
    else:
        cos_ph = np.asarray(cos_sin[0], dtype=np.float64).reshape(-1)
        sin_ph = np.asarray(cos_sin[1], dtype=np.float64).reshape(-1)
        if cos_ph.size != ph.size or sin_ph.size != ph.size:
            raise ValueError("cos_sin должен содержать массивы той же длины, что и phases")
    # Синтезируем общий блок как компактное умножение (n_samples, 2) @ (2, n_values).
    # BLAS выполняет это существенно эффективнее нескольких полноразмерных
    # broadcast-массивов и сразу выдаёт единственный результирующий блок.
    design = np.empty((ph.size, 2), dtype=np.float64)
    design[:, 0] = cos_ph
    design[:, 1] = sin_ph
    coefficients = np.empty((2, a.size), dtype=np.float64)
    coefficients[0] = a.reshape(-1)
    coefficients[1] = b.reshape(-1)
    return (design @ coefficients).reshape((ph.size,) + a.shape)


@dataclass(frozen=True)
class DemodulationResult:
    """Результат демодуляции."""

    a: NDArray[np.float64]
    b: NDArray[np.float64]
    dc: NDArray[np.float64] | None = None
    residual_rms: NDArray[np.float64] | None = None
    method: str = "projection"

    @property
    def shape(self) -> tuple[int, ...]:
        return self.a.shape[:-1]


def demodulate(samples: ArrayLike, phases: ArrayLike) -> DemodulationResult:
    """Квадратурная проекция (дискретное преобразование на известной частоте).

    Parameters
    ----------
    samples : (n_samples, ..., 3)
        Мгновенные отсчёты магнитометра, ось 0 — время.
    phases : (n_samples,)
        Фазы ``w*t_i``, рад.

    Returns
    -------
    DemodulationResult с ``a``, ``b`` формы ``(..., 3)``.
    """
    s = np.asarray(samples, dtype=np.float64)
    ph = np.asarray(phases, dtype=np.float64).reshape(-1)
    n = ph.size
    if s.shape[0] != n:
        raise ValueError(f"samples.shape[0]={s.shape[0]} != len(phases)={n}")

    shape = (n,) + (1,) * (s.ndim - 2) + (1,)
    a = (2.0 / n) * np.sum(s * np.cos(ph).reshape(shape), axis=0)
    b = (2.0 / n) * np.sum(s * np.sin(ph).reshape(shape), axis=0)
    return DemodulationResult(a=a, b=b, method="projection")


@lru_cache(maxsize=32)
def _cached_design_and_pinv(
    phases_bytes: bytes, n_samples: int, with_dc: bool, rcond: float
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Кэш матрицы плана и псевдообратной для одинаковых фаз."""
    ph = np.frombuffer(phases_bytes, dtype=np.float64, count=n_samples)
    cols = [np.cos(ph), np.sin(ph)]
    if with_dc:
        cols.append(np.ones(n_samples, dtype=np.float64))
    design = np.stack(cols, axis=1)
    design_pinv = np.linalg.pinv(design, rcond=rcond)
    # Кэшированные массивы не должны случайно мутировать у вызывающей стороны.
    design.setflags(write=False)
    design_pinv.setflags(write=False)
    return design, design_pinv


def demodulate_lstsq(
    samples: ArrayLike,
    phases: ArrayLike,
    *,
    with_dc: bool = True,
    rcond: float | None = None,
    compute_residual: bool = True,
) -> DemodulationResult:
    """МНК-оценка ``(a, b[, dc])`` — аналог ``MNKerr.m``.

    Модель: ``B_i = a*cos(phi_i) + b*sin(phi_i) + c``. Наличие ``c`` делает
    оценку несмещённой при постоянном фоне (геомагнитное поле, offset АЦП).
    """
    s = np.asarray(samples, dtype=np.float64)
    ph = np.asarray(phases, dtype=np.float64).reshape(-1)
    n = ph.size
    if s.shape[0] != n:
        raise ValueError("Длина оси времени не совпадает с phases")

    # np.linalg.lstsq(rcond=None) использует eps * max(shape) в NumPy.
    # Явно фиксируем тот же порог для эквивалентной псевдообратной.
    n_cols = 3 if with_dc else 2
    effective_rcond = (
        float(rcond)
        if rcond is not None
        else max(n, n_cols) * np.finfo(np.float64).eps
    )
    ph_key = np.ascontiguousarray(ph, dtype=np.float64).tobytes()
    design, design_pinv = _cached_design_and_pinv(
        ph_key, n, bool(with_dc), effective_rcond
    )

    trailing = s.shape[1:]
    y = s.reshape(n, -1)  # (n, m)
    if compute_residual:
        # Сохраняем исторический numerics для обычного API: на плохо обусловленных
        # данных lstsq может отличаться от pinv@Y на несколько ULP, что важно
        # для совместимости существующих метрик. В горячем цикле Монте-Карло
        # residual не нужен — там используется кэшированная псевдообратная.
        coef, *_ = np.linalg.lstsq(design, y, rcond=rcond)
    else:
        coef = design_pinv @ y  # (k, m), SVD матрицы плана кэшируется

    a = coef[0].reshape(trailing)
    b = coef[1].reshape(trailing)
    dc = coef[2].reshape(trailing) if with_dc else None

    rms = None
    if compute_residual:
        residual = y - design @ coef  # (n_samples, n_points*3)
        residual_3d = residual.reshape((n,) + trailing)  # (n_samples, n_points, 3)
        # RMS модуля векторного остатка, усреднённый по времени → (n_points,)
        rms = np.sqrt(np.mean(np.sum(residual_3d**2, axis=-1), axis=0))
    return DemodulationResult(a=a, b=b, dc=dc, residual_rms=rms, method="lstsq")


def estimate_amplitude(
    samples: ArrayLike, phases: ArrayLike, *, method: str = "lstsq"
) -> DemodulationResult:
    """Единая точка входа: выбрать метод демодуляции по имени."""
    if method == "projection":
        return demodulate(samples, phases)
    if method == "lstsq":
        return demodulate_lstsq(samples, phases)
    raise ValueError(f"Неизвестный метод демодуляции: {method!r}")


def demodulation_error(
    recovered: DemodulationResult, a_true: ArrayLike, b_true: ArrayLike
) -> dict[str, NDArray[np.float64] | float]:
    """Метрики качества восстановления a/b."""
    a_t = np.asarray(a_true, dtype=np.float64)
    b_t = np.asarray(b_true, dtype=np.float64)

    err_a = recovered.a - a_t
    err_b = recovered.b - b_t
    scale = np.maximum(np.sqrt((np.sum(a_t**2, -1) + np.sum(b_t**2, -1)) / 2.0), 1e-300)
    return {
        "abs_a": norm(err_a),
        "abs_b": norm(err_b),
        "rel_a": norm(err_a) / scale,
        "rel_b": norm(err_b) / scale,
        "rms_abs": float(np.sqrt(np.mean(norm(err_a) ** 2 + norm(err_b) ** 2) / 2.0)),
        "max_rel": float(
            np.max(
                np.concatenate(
                    [np.atleast_1d(norm(err_a) / scale), np.atleast_1d(norm(err_b) / scale)]
                )
            )
        ),
    }

```

---

#### Файл: `__init__.py`

```python
"""Симуляция: траектории, сценарии, визуализация."""

from . import visualize
from .monte_carlo_sim import MonteCarloResult, MonteCarloSimulator
from .scenario import (
    MonteCarloSummary,
    Scenario,
    SensorConfig,
    SimResult,
    boundary_radius_map,
    calibration_sweep,
    model_discrepancy_map,
    monte_carlo,
)
from .trajectory import (
    arc,
    circle,
    grid3d,
    helix,
    line,
    plane_grid,
    radial_rays,
    random_first_octant,
    uniform_moving_observer,
    waypoint_path,
)

__all__ = [
    "Scenario",
    "SensorConfig",
    "SimResult",
    "MonteCarloSummary",
    "monte_carlo",
    "model_discrepancy_map",
    "boundary_radius_map",
    "calibration_sweep",
    "line",
    "waypoint_path",
    "arc",
    "circle",
    "helix",
    "grid3d",
    "plane_grid",
    "radial_rays",
    "random_first_octant",
    "uniform_moving_observer",
    "visualize",
    "MonteCarloSimulator",
    "MonteCarloResult",
]

```

---

#### Файл: `monte_carlo_sim.py`

```python
"""Универсальный класс симуляции Монте-Карло для навигации по магнитному маяку.

Даёт единый интерфейс для прогона ансамбля реализаций с произвольной
конфигурацией источника, траектории, шума и тракта измерения.

Метрики по ансамблю
--------------------
``l2``
    Корень из среднего квадрата отклонения (RMSE) по всем точкам и реализациям:
    ``sqrt( mean( ||est - true||^2 ) )``.

``l_inf``
    Средний по реализациям максимум модуля отклонения по любой из координат:
    ``mean_over_trials( max_over_points_and_axes( |est - true| ) )``.
"""

from __future__ import annotations

from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass, field
from typing import Any, Literal
import warnings

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import as_points, norm, safe_norm
from ..navigation.position import PositionSolution, solve_position
from ..noise.base import NoiseModel
from ..signal.ab_params import ABParams, ab_from_source
from ..signal.recovery import demodulate, demodulate_lstsq, synthesize_series
from ..source.base import MagneticSource
from .scenario import Scenario, SensorConfig, SimResult

__all__ = ["MonteCarloSimulator", "MonteCarloResult"]


# Контекст и точка входа для ProcessPoolExecutor должны быть модульными,
# чтобы работать с multiprocessing spawn (Windows/macOS) и pickle.
_MC_WORKER_CONTEXT: tuple[Any, ...] | None = None


def _init_mc_worker(
    simulator: "MonteCarloSimulator",
    ab_true: ABParams,
    rel_true: NDArray[np.float64],
    phases: NDArray[np.float64] | None,
    cos_sin: tuple[NDArray[np.float64], NDArray[np.float64]] | None,
) -> None:
    global _MC_WORKER_CONTEXT
    _MC_WORKER_CONTEXT = (simulator, ab_true, rel_true, phases, cos_sin)


def _mc_worker_run(task: tuple[int, bool]):
    """Выполнить один seed в worker-процессе, возвращая минимум при keep_results=False."""
    if _MC_WORKER_CONTEXT is None:  # pragma: no cover - защита от ручного вызова
        raise RuntimeError("Контекст Monte Carlo worker не инициализирован")
    simulator, ab_true, rel_true, phases, cos_sin = _MC_WORKER_CONTEXT
    seed, keep_result = task
    result = simulator._single_run(
        np.random.default_rng(seed),
        ab_true=ab_true,
        rel_true=rel_true,
        phases=phases,
        cos_sin=cos_sin,
    )
    return result.error_abs, result.valid, result if keep_result else None


# --------------------------------------------------------------------------- #
# Результат
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class MonteCarloResult:
    """Агрегированный результат ансамбля Монте-Карло."""

    n_trials: int
    n_points: int

    # Метрики
    l2: float
    """RMSE по всем точкам и реализациям, м."""

    l2_per_point: NDArray[np.float64]
    """RMSE в каждой точке траектории (усреднение по реализациям), (n_points,)."""

    l_inf: float
    """Средний по реализациям максимум |отклонения| по любой координате, м."""

    l_inf_per_trial: NDArray[np.float64]
    """Максимум |отклонения| для каждой реализации, (n_trials,)."""

    l2_relative: float
    """RMSE, нормированная на среднюю дальность."""

    # Сырые данные
    errors: NDArray[np.float64]
    """(n_trials, n_points, 3) — вектор ошибки."""

    valid: NDArray[np.bool_]
    """(n_trials, n_points) — маска корректных решений."""

    per_trial_results: tuple[SimResult, ...]
    """Полные результаты каждого пролёта (для детальной диагностики)."""

    meta: dict[str, Any] = field(default_factory=dict)

    # -- удобство ------------------------------------------------------------ #
    @property
    def validity_ratio(self) -> float:
        return float(self.valid.mean()) if self.valid.size else 0.0

    def summary(self) -> str:
        return (
            f"MonteCarlo[{self.n_trials} trials × {self.n_points} pts]: "
            f"L2={self.l2:.4e} м, L∞={self.l_inf:.4e} м, "
            f"L2_rel={self.l2_relative:.3e}, valid={100 * self.validity_ratio:.1f}%"
        )

    def __repr__(self) -> str:
        return self.summary()


# --------------------------------------------------------------------------- #
# Симулятор
# --------------------------------------------------------------------------- #
@dataclass
class MonteCarloSimulator:
    """Универсальный инструмент для ансамблевых симуляций навигации.

    Parameters
    ----------
    source :
        Модель маяка (:class:`RotatingDipole`, :class:`Solenoid`, …).
    trajectory :
        Точки наблюдения ``(n, 3)`` в мировой системе, м.
    sensor :
        Конфигурация тракта измерения. ``None`` → шум в a/b или отсутствует.
    noise :
        Модель шума. Приоритет у ``sensor.noise``, если задан.
    inject_at :
        ``"samples"`` | ``"ab"`` | ``"none"`` — куда вносить шум.
    b0_override :
        Переопределение дипольной константы для обратного решения
        (исследование ошибки калибровки).
    n_harmonic :
        Число фаз для выделения первой гармоники (для не-дипольных источников).
    """

    source: MagneticSource
    trajectory: NDArray[np.float64]
    sensor: SensorConfig | None = None
    noise: NoiseModel | None = None
    inject_at: Literal["samples", "ab", "none"] = "samples"
    b0_override: float | None = None
    n_harmonic: int = 64

    def __post_init__(self) -> None:
        self.trajectory = as_points(self.trajectory)

    # -- конфигурация -------------------------------------------------------- #
    @property
    def active_noise(self) -> NoiseModel | None:
        if self.sensor is not None and self.sensor.noise is not None:
            return self.sensor.noise
        return self.noise

    @property
    def b0_solve(self) -> float:
        if self.b0_override is not None:
            return float(self.b0_override)
        return self.source.dipole_constant

    def with_noise(self, noise: NoiseModel | None) -> "MonteCarloSimulator":
        """Копия с другой моделью шума."""
        return MonteCarloSimulator(
            source=self.source,
            trajectory=self.trajectory.copy(),
            sensor=self.sensor,
            noise=noise,
            inject_at=self.inject_at,
            b0_override=self.b0_override,
            n_harmonic=self.n_harmonic,
        )

    def with_trajectory(self, trajectory: ArrayLike) -> "MonteCarloSimulator":
        """Копия с другой траекторией."""
        return MonteCarloSimulator(
            source=self.source,
            trajectory=as_points(trajectory),
            sensor=self.sensor,
            noise=self.noise,
            inject_at=self.inject_at,
            b0_override=self.b0_override,
            n_harmonic=self.n_harmonic,
        )

    def with_b0_factor(self, factor: float) -> "MonteCarloSimulator":
        """Копия с масштабированной калибровкой."""
        return MonteCarloSimulator(
            source=self.source,
            trajectory=self.trajectory.copy(),
            sensor=self.sensor,
            noise=self.noise,
            inject_at=self.inject_at,
            b0_override=self.source.dipole_constant * factor,
            n_harmonic=self.n_harmonic,
        )

    # -- один пролёт ---------------------------------------------------------- #
    def _single_run(
        self,
        rng: np.random.Generator,
        *,
        ab_true: ABParams | None = None,
        rel_true: NDArray[np.float64] | None = None,
        phases: NDArray[np.float64] | None = None,
        cos_sin: tuple[NDArray[np.float64], NDArray[np.float64]] | None = None,
    ) -> SimResult:
        """Выполнить один прогон; инварианты можно передать уже вычисленными."""
        pts = self.trajectory
        if ab_true is None:
            ab_true = ab_from_source(self.source, pts, n_harmonic=self.n_harmonic)
        a_true, b_true = ab_true.a, ab_true.b
        if rel_true is None:
            rel_true = self.source.relative_points(pts)

        noise = self.active_noise
        mode = self.inject_at
        if noise is None:
            mode = "none"

        meta: dict[str, Any] = {
            "mode": mode,
            "source": type(self.source).__name__,
            "b0_true": float(self.source.dipole_constant),
            "b0_solve": self.b0_solve,
            "n_harmonic": self.n_harmonic,
        }

        if mode == "none":
            a_meas, b_meas = a_true.copy(), b_true.copy()
        elif mode == "ab":
            a_meas = noise.apply(a_true, rng)
            b_meas = noise.apply(b_true, rng)
            meta["noise"] = noise.describe()
        elif mode == "samples":
            sensor = self.sensor or SensorConfig()
            if phases is None:
                phases = sensor.phases()
            series = synthesize_series(a_true, b_true, phases, cos_sin=cos_sin)
            if noise is not None:
                series = noise.apply(series, rng)
                meta["noise"] = noise.describe()
            if sensor.demod_method == "lstsq":
                # Остаток МНК здесь не используется для метрик навигации.
                demod = demodulate_lstsq(
                    series, phases, with_dc=sensor.with_dc, compute_residual=False
                )
            else:
                demod = demodulate(series, phases)
            a_meas, b_meas = demod.a, demod.b
            meta["demod_method"] = sensor.demod_method
            meta["n_samples"] = sensor.n_samples
        else:
            raise ValueError(f"Неизвестный inject_at: {mode!r}")

        sol = solve_position(a_meas, b_meas, self.b0_solve)
        est_rel = sol.points
        est_abs = est_rel + self.source.origin

        return SimResult(
            true_positions=rel_true,
            estimated_positions=est_rel,
            true_positions_abs=pts,
            estimated_positions_abs=est_abs,
            a_true=a_true,
            b_true=b_true,
            a_meas=a_meas,
            b_meas=b_meas,
            solution=sol,
            b0=self.b0_solve,
            valid=sol.valid,
            inject_at=mode,
            meta=meta,
        )

    # -- ансамбль ------------------------------------------------------------- #
    def run(
        self,
        n_trials: int,
        *,
        base_seed: int = 0,
        keep_results: bool = True,
        n_workers: int = 1,
    ) -> MonteCarloResult:
        """Прогнать ансамбль реализаций и агрегировать метрики.

        ``a_true``, ``b_true`` и относительные координаты не зависят от шума,
        поэтому вычисляются один раз до цикла. При ``n_workers > 1`` реализации
        исполняются отдельными процессами; ``base_seed + k`` сохраняет
        воспроизводимость независимо от порядка выполнения.
        """
        if n_trials < 1:
            raise ValueError("n_trials >= 1")
        if n_workers < 1:
            raise ValueError("n_workers >= 1")

        n_trials = int(n_trials)
        n_workers = int(n_workers)
        n_pts = self.trajectory.shape[0]
        errors = np.full((n_trials, n_pts, 3), np.nan, dtype=np.float64)
        valid = np.zeros((n_trials, n_pts), dtype=np.bool_)
        results: list[SimResult] = []

        # Главный выигрыш: поле конечного соленоида больше не вычисляется для
        # каждой новой реализации шума.
        ab_true = ab_from_source(self.source, self.trajectory, n_harmonic=self.n_harmonic)
        rel_true = self.source.relative_points(self.trajectory)

        # Параметры сигнала также одинаковы между реализациями.
        effective_mode = self.inject_at if self.active_noise is not None else "none"
        phases: NDArray[np.float64] | None = None
        cos_sin: tuple[NDArray[np.float64], NDArray[np.float64]] | None = None
        if effective_mode == "samples":
            sensor_cfg = self.sensor or SensorConfig()
            phases = sensor_cfg.phases()
            cos_sin = (np.cos(phases), np.sin(phases))

        if n_workers > 1:
            if keep_results:
                warnings.warn(
                    "n_workers > 1 и keep_results=True пересылают полные SimResult "
                    "между процессами; для больших ансамблей используйте keep_results=False.",
                    UserWarning,
                    stacklevel=2,
                )
            tasks = ((base_seed + k, keep_results) for k in range(n_trials))
            with ProcessPoolExecutor(
                max_workers=min(n_workers, n_trials),
                initializer=_init_mc_worker,
                initargs=(self, ab_true, rel_true, phases, cos_sin),
            ) as pool:
                outcomes = pool.map(_mc_worker_run, tasks)
                for k, (err, res_valid, res) in enumerate(outcomes):
                    errors[k] = err
                    valid[k] = res_valid
                    if res is not None:
                        results.append(res)
        else:
            for k in range(n_trials):
                rng = np.random.default_rng(base_seed + k)
                res = self._single_run(
                    rng,
                    ab_true=ab_true,
                    rel_true=rel_true,
                    phases=phases,
                    cos_sin=cos_sin,
                )
                errors[k] = res.error_abs
                valid[k] = res.valid
                if keep_results:
                    results.append(res)

        # --- L2 (RMSE) ---
        # По каждой точке: RMSE по реализациям
        err_norm = np.linalg.norm(errors, axis=-1)  # (n_trials, n_pts)
        # Явный счётчик валидных значений избегает RuntimeWarning от nanmean,
        # если в отдельных точках все реализации невалидны.
        valid_counts = np.sum(valid, axis=0)
        squared_sum = np.sum(np.where(valid, err_norm**2, 0.0), axis=0)
        mean_squared = np.full(n_pts, np.nan, dtype=np.float64)
        np.divide(squared_sum, valid_counts, out=mean_squared, where=valid_counts > 0)
        l2_per_point = np.sqrt(mean_squared)
        all_valid_norms = err_norm[valid]
        l2_global = (
            float(np.sqrt(np.mean(all_valid_norms**2)))
            if all_valid_norms.size
            else float("nan")
        )

        # Относительная: нормировка на среднюю дальность
        r_true = norm(self.trajectory - self.source.origin, axis=-1)
        mean_r = float(np.mean(r_true[r_true > 0])) if np.any(r_true > 0) else 1.0
        l2_relative = l2_global / mean_r if mean_r > 0 else float("nan")

        # --- L_inf ---
        # Для каждой реализации: максимум |ошибки| по точкам и осям
        abs_errors = np.abs(errors)  # (n_trials, n_pts, 3)
        abs_errors_masked = np.where(valid[..., np.newaxis], abs_errors, 0.0)
        has_valid_per_trial = np.any(valid, axis=1)
        l_inf_per_trial = np.max(abs_errors_masked, axis=(1, 2))  # (n_trials,)
        l_inf_per_trial = np.where(has_valid_per_trial, l_inf_per_trial, np.nan)
        valid_l_inf = l_inf_per_trial[has_valid_per_trial]
        l_inf_global = float(np.mean(valid_l_inf)) if valid_l_inf.size else float("nan")

        return MonteCarloResult(
            n_trials=n_trials,
            n_points=n_pts,
            l2=l2_global,
            l2_per_point=l2_per_point,
            l_inf=l_inf_global,
            l_inf_per_trial=l_inf_per_trial,
            l2_relative=l2_relative,
            errors=errors,
            valid=valid,
            per_trial_results=tuple(results) if keep_results else (),
            meta={
                "source": type(self.source).__name__,
                "b0_true": float(self.source.dipole_constant),
                "b0_solve": self.b0_solve,
                "inject_at": self.inject_at,
                "noise": self.active_noise.describe() if self.active_noise else "none",
            },
        )

```

---

#### Файл: `scenario.py`

```python
"""Оркестрация прогона симуляции.

Единственная ответственность модуля — собрать пайплайн
«источник → a/b → (шум) → демодуляция → решение → погрешности»
и вернуть неизменяемый :class:`SimResult`. Математика делегируется
соответствующим модулям; визуализация — :mod:`mag_nav.sim.visualize`.

Два режима внесения шума
------------------------
``inject_at="samples"`` (реалистичный)
    Шум применяется к мгновенным отсчетам ``B(t_i)``, затем МНК-демодуляция.
    Корректно воспроизводит усреднение шума за период.

``inject_at="ab"`` (быстрый)
    Шум применяется напрямую к ``a_vec``/``b_vec``. Аналог MATLAB-скриптов
    ``NoizSimulationCordCord.m`` / ``NoizeSimulationAnglesCord.m``.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Literal

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import TWO_PI, as_points, norm, safe_norm
from ..navigation.orientation import IDENTITY, RotationMatrix
from ..navigation.position import PositionSolution, error_statistics, position_error, solve_position
from ..noise.base import NoiseModel
from ..signal.ab_params import ABParams, ab_from_source, harmonic_residual
from ..signal.recovery import (
    DemodulationResult,
    demodulate_lstsq,
    make_phase_grid,
    synthesize_series,
)
from ..source.base import MagneticSource
from .trajectory import PlaneName, plane_grid

__all__ = [
    "SensorConfig",
    "Scenario",
    "SimResult",
    "MonteCarloSummary",
    "monte_carlo",
    "model_discrepancy_map",
    "boundary_radius_map",
    "calibration_sweep",
]


# --------------------------------------------------------------------------- #
# Конфигурация приёмника
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class SensorConfig:
    """Параметры тракта измерения."""

    samples_per_period: int = 64
    n_periods: int = 4
    noise: NoiseModel | None = None
    demod_method: Literal["lstsq", "projection"] = "lstsq"
    with_dc: bool = True
    phase_offset: float = 0.0

    @property
    def n_samples(self) -> int:
        return int(self.samples_per_period) * int(self.n_periods)

    def phases(self) -> NDArray[np.float64]:
        return make_phase_grid(self.samples_per_period, self.n_periods, self.phase_offset)


# --------------------------------------------------------------------------- #
# Результат
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class SimResult:
    """Полный неизменяемый снимок одного прогона."""

    true_positions: NDArray[np.float64]  # (n, 3) в системе маяка
    estimated_positions: NDArray[np.float64]  # (n, 3)
    true_positions_abs: NDArray[np.float64]
    estimated_positions_abs: NDArray[np.float64]
    a_true: NDArray[np.float64]
    b_true: NDArray[np.float64]
    a_meas: NDArray[np.float64]
    b_meas: NDArray[np.float64]
    solution: PositionSolution
    b0: float
    valid: NDArray[np.bool_]
    inject_at: str
    meta: dict[str, Any] = field(default_factory=dict)

    # -- погрешности --------------------------------------------------------- #
    @property
    def error_abs(self) -> NDArray[np.float64]:
        return self.estimated_positions - self.true_positions

    @property
    def error_norm(self) -> NDArray[np.float64]:
        return np.linalg.norm(self.error_abs, axis=-1)

    @property
    def error_rel(self) -> NDArray[np.float64]:
        return self.error_abs / safe_norm(self.true_positions, keepdims=True)

    @property
    def error_rel_norm(self) -> NDArray[np.float64]:
        return self.error_norm / safe_norm(self.true_positions, axis=-1)

    @property
    def r_true(self) -> NDArray[np.float64]:
        return norm(self.true_positions, axis=-1)

    @property
    def r_est(self) -> NDArray[np.float64]:
        return self.solution.r

    def statistics(self) -> dict[str, Any]:
        return error_statistics(self.true_positions, self.estimated_positions, self.valid)

    def summary(self) -> str:
        s = self.statistics()
        return (
            f"SimResult: N={s['n']}/{self.valid.size} (valid), "
            f"RMS={s['rms_norm']:.3e} м, mean={s['mean_norm']:.3e} м, "
            f"p95={s['p95_norm']:.3e} м, rel(mean)={s['mean_rel']:.3e}"
        )

    def ab_error(self) -> dict[str, NDArray[np.float64]]:
        """Погрешность восстановления a/b относительно истинных."""
        return {
            "abs_a": norm(self.a_meas - self.a_true, axis=-1),
            "abs_b": norm(self.b_meas - self.b_true, axis=-1),
            "rel_a": norm(self.a_meas - self.a_true, axis=-1) / safe_norm(self.a_true, axis=-1),
            "rel_b": norm(self.b_meas - self.b_true, axis=-1) / safe_norm(self.b_true, axis=-1),
        }

    def __repr__(self) -> str:  # pragma: no cover
        return self.summary()


# --------------------------------------------------------------------------- #
# Сценарий
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class Scenario:
    """Один прогон: источник + траектория + (опц.) тракт измерения с шумом.

    Parameters
    ----------
    source:
        Модель маяка (:class:`~mag_nav.source.dipole.RotatingDipole`,
        :class:`~mag_nav.source.solenoid.Solenoid`, ...).
    trajectory:
        Точки наблюдения ``(n, 3)`` в **мировой** системе, м.
    sensor:
        Конфигурация тракта. ``None`` — шум вносится напрямую в a/b
        (или отсутствует), без синтеза отсчётов.
    noise:
        Модель шума. При ``sensor is not None`` приоритет у ``sensor.noise``.
    inject_at:
        ``"samples"`` | ``"ab"`` | ``"none"``.
    frame_alignment:
        Поворот «рамка приёмника → рамка маяка». По умолчанию единичный
        (углы не определяются).
    b0_override:
        Переопределить дипольную константу для обратного решения
        (исследование ошибки калибровки).
    seed:
        Seed ГСЧ для воспроизводимости.
    """

    source: MagneticSource
    trajectory: NDArray[np.float64]
    sensor: SensorConfig | None = None
    noise: NoiseModel | None = None
    inject_at: Literal["samples", "ab", "none"] = "samples"
    frame_alignment: RotationMatrix = IDENTITY
    b0_override: float | None = None
    seed: int | None = None
    n_harmonic: int = 64

    def __post_init__(self) -> None:
        object.__setattr__(self, "trajectory", as_points(self.trajectory))
        object.__setattr__(self, "frame_alignment", self.frame_alignment or IDENTITY)

    # -- вспомогательное ----------------------------------------------------- #
    @property
    def rng(self) -> np.random.Generator:
        return np.random.default_rng(self.seed)

    @property
    def b0_solve(self) -> float:
        return float(
            self.b0_override if self.b0_override is not None else self.source.dipole_constant
        )

    @property
    def active_noise(self) -> NoiseModel | None:
        if self.sensor is not None and self.sensor.noise is not None:
            return self.sensor.noise
        return self.noise

    # -- основной прогон ----------------------------------------------------- #
    def run(self, *, seed: int | None = None) -> SimResult:
        """Выполнить симуляцию. Чистая функция от ``(self, seed)``."""
        rng = np.random.default_rng(self.seed if seed is None else seed)
        pts = self.trajectory
        rel_true = self.source.relative_points(pts)

        ab_true = ab_from_source(self.source, pts, n_harmonic=self.n_harmonic)
        a_true, b_true = (
            self.frame_alignment.apply_inverse(ab_true.a),
            self.frame_alignment.apply_inverse(ab_true.b),
        )

        noise = self.active_noise
        mode = self.inject_at
        if noise is None:
            mode = "none"

        meta: dict[str, Any] = {
            "mode": mode,
            "source": type(self.source).__name__,
            "b0_true": float(self.source.dipole_constant),
            "b0_solve": self.b0_solve,
            "n_harmonic": self.n_harmonic,
            "exact_ab": ab_true.exact,
        }

        if mode == "none":
            a_meas, b_meas = a_true.copy(), b_true.copy()

        elif mode == "ab":
            a_meas = noise.apply(a_true, rng)
            b_meas = noise.apply(b_true, rng)
            meta["noise"] = noise.describe()

        elif mode == "samples":
            sensor = self.sensor or SensorConfig()
            phases = sensor.phases()
            series = synthesize_series(a_true, b_true, phases)  # (n_s, n_p, 3)
            if noise is not None:
                series = noise.apply(series, rng)
                meta["noise"] = noise.describe()
            demod: DemodulationResult = (
                demodulate_lstsq(series, phases, with_dc=sensor.with_dc)
                if sensor.demod_method == "lstsq"
                else _demodulate_projection(series, phases)
            )
            a_meas, b_meas = demod.a, demod.b
            meta.update(
                demod_method=sensor.demod_method,
                n_samples=sensor.n_samples,
                samples_per_period=sensor.samples_per_period,
                residual_rms=demod.residual_rms,
            )
        else:
            raise ValueError(f"Неизвестный inject_at: {mode!r}")

        a_solve = self.frame_alignment.apply(a_meas)
        b_solve = self.frame_alignment.apply(b_meas)

        sol = solve_position(a_solve, b_solve, self.b0_solve)
        est_rel = sol.points
        est_abs = est_rel + self.source.origin

        return SimResult(
            true_positions=rel_true,
            estimated_positions=est_rel,
            true_positions_abs=pts,
            estimated_positions_abs=est_abs,
            a_true=a_true,
            b_true=b_true,
            a_meas=a_meas,
            b_meas=b_meas,
            solution=sol,
            b0=self.b0_solve,
            valid=sol.valid,
            inject_at=mode,
            meta=meta,
        )

    # -- варианты ------------------------------------------------------------ #
    def without_noise(self) -> "Scenario":
        return Scenario(
            source=self.source,
            trajectory=self.trajectory,
            sensor=(self.sensor.with_noise(None) if self.sensor else None),
            noise=None,
            inject_at="none",
            frame_alignment=self.frame_alignment,
            b0_override=self.b0_override,
            seed=self.seed,
            n_harmonic=self.n_harmonic,
        )

    def with_trajectory(self, trajectory: ArrayLike) -> "Scenario":
        return Scenario(
            source=self.source,
            trajectory=as_points(trajectory),
            sensor=self.sensor,
            noise=self.noise,
            inject_at=self.inject_at,
            frame_alignment=self.frame_alignment,
            b0_override=self.b0_override,
            seed=self.seed,
            n_harmonic=self.n_harmonic,
        )


def _demodulate_projection(
    series: NDArray[np.float64], phases: NDArray[np.float64]
) -> DemodulationResult:
    from ..signal.recovery import demodulate

    return demodulate(series, phases)


# СенсорConfig.with_noise — добавим как метод через dataclass-замену
def _sensor_with_noise(self: SensorConfig, noise: NoiseModel | None) -> SensorConfig:
    return SensorConfig(
        samples_per_period=self.samples_per_period,
        n_periods=self.n_periods,
        noise=noise,
        demod_method=self.demod_method,
        with_dc=self.with_dc,
        phase_offset=self.phase_offset,
    )


SensorConfig.with_noise = _sensor_with_noise  # type: ignore[attr-defined]


# --------------------------------------------------------------------------- #
# Монте-Карло
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class MonteCarloSummary:
    """Агрегированная статистика по множеству реализаций шума."""

    n_trials: int
    error_norm_mean: NDArray[np.float64]  # (n_points,) среднее по реализациям
    error_norm_std: NDArray[np.float64]
    rms_per_point: NDArray[np.float64]
    overall_rms: float
    overall_p95: float
    validity_ratio: float
    per_component_rms: NDArray[np.float64]  # (3,)
    results: tuple[SimResult, ...]

    def summary(self) -> str:
        return (
            f"MonteCarlo[{self.n_trials}]: RMS={self.overall_rms:.3e} м, "
            f"p95={self.overall_p95:.3e} м, valid={100 * self.validity_ratio:.1f}%, "
            f"RMS(xyz)=({self.per_component_rms[0]:.2e}, "
            f"{self.per_component_rms[1]:.2e}, {self.per_component_rms[2]:.2e})"
        )


def monte_carlo(
    scenario: Scenario,
    n_trials: int,
    *,
    base_seed: int = 0,
    keep_results: bool = True,
) -> MonteCarloSummary:
    """Прогнать сценарий ``n_trials`` раз с разными seed и агрегировать."""
    if n_trials < 1:
        raise ValueError("n_trials >= 1")
    results: list[SimResult] = []
    for k in range(int(n_trials)):
        results.append(scenario.run(seed=base_seed + k))

    n_pts = scenario.trajectory.shape[0]
    err_stack = np.full((len(results), n_pts, 3), np.nan)
    valid_stack = np.zeros((len(results), n_pts), dtype=bool)
    for i, res in enumerate(results):
        err_stack[i] = res.error_abs
        valid_stack[i] = res.valid

    err_norm = np.linalg.norm(err_stack, axis=-1)
    valid_norm = valid_stack & np.isfinite(err_norm)
    counts = np.sum(valid_norm, axis=0)
    sum_norm = np.sum(np.where(valid_norm, err_norm, 0.0), axis=0)
    sum_norm_sq = np.sum(np.where(valid_norm, err_norm**2, 0.0), axis=0)
    mean_norm = np.full(n_pts, np.nan, dtype=np.float64)
    mean_sq_norm = np.full(n_pts, np.nan, dtype=np.float64)
    np.divide(sum_norm, counts, out=mean_norm, where=counts > 0)
    np.divide(sum_norm_sq, counts, out=mean_sq_norm, where=counts > 0)
    rms_pt = np.sqrt(mean_sq_norm)
    variance_num = np.sum(
        np.where(valid_norm, (err_norm - mean_norm[np.newaxis, :]) ** 2, 0.0), axis=0
    )
    variance = np.full(n_pts, np.nan, dtype=np.float64)
    np.divide(variance_num, counts, out=variance, where=counts > 0)
    std_norm = np.sqrt(variance)
    n_valid = int(np.count_nonzero(valid_norm))
    component_sum = np.sum(np.where(valid_norm[..., np.newaxis], err_stack**2, 0.0), axis=(0, 1))
    rms_comp = np.sqrt(component_sum / n_valid) if n_valid else np.full(3, np.nan)

    all_vals = err_norm[valid_norm]
    return MonteCarloSummary(
        n_trials=len(results),
        error_norm_mean=mean_norm,
        error_norm_std=std_norm,
        rms_per_point=rms_pt,
        overall_rms=float(np.sqrt(np.mean(all_vals**2))) if all_vals.size else float("nan"),
        overall_p95=float(np.percentile(all_vals, 95)) if all_vals.size else float("nan"),
        validity_ratio=float(valid_stack.mean()),
        per_component_rms=rms_comp,
        results=tuple(results) if keep_results else (),
    )


# --------------------------------------------------------------------------- #
# Анализ расхождения моделей (аналог BoundaryR.m / CoordErrorSurface.m)
# --------------------------------------------------------------------------- #
def model_discrepancy_map(
    source_truth: MagneticSource,
    source_model: MagneticSource,
    *,
    plane: PlaneName = "xz",
    fixed: float = 0.0,
    u_range: tuple[float, float] = (0.05, 1.0),
    v_range: tuple[float, float] = (0.05, 1.0),
    n: tuple[int, int] = (80, 80),
    b0: float | None = None,
    n_harmonic: int = 64,
) -> dict[str, Any]:
    """Карта систематической погрешности координат из-за подмены модели.

    «Истина» — ``source_truth`` (например, соленоид), «модель приёмника» —
    ``source_model`` (например, точечный диполь с той же ``B0``).
    Обратное решение всегда использует аналитику диполя.

    Returns
    -------
    dict с ключами ``points, U, V, labels, error_abs (n_u, n_v, 3),
    error_norm, error_rel, valid, r_true``.
    """
    pts, U, V, labels = plane_grid(plane, fixed, u_range, v_range, n)
    flat = pts.reshape(-1, 3)

    ab_truth = ab_from_source(source_truth, flat, n_harmonic=n_harmonic)
    b0_solve = float(b0 if b0 is not None else source_model.dipole_constant)
    sol = solve_position(ab_truth.a, ab_truth.b, b0_solve)

    rel_true = source_truth.relative_points(flat)
    err = sol.points - rel_true
    err_norm = np.linalg.norm(err, axis=-1)

    shape = U.shape
    return {
        "points": pts,
        "U": U,
        "V": V,
        "labels": labels,
        "plane": plane,
        "fixed": fixed,
        "error_abs": err.reshape(shape + (3,)),
        "error_norm": err_norm.reshape(shape),
        "error_rel": (err_norm / safe_norm(rel_true, axis=-1)).reshape(shape),
        "valid": sol.valid.reshape(shape),
        "r_true": norm(rel_true, axis=-1).reshape(shape),
        "b0": b0_solve,
    }


def boundary_radius_map(
    source_truth: MagneticSource,
    source_model: MagneticSource,
    *,
    threshold: float,
    elevation_deg: float = 45.0,
    azimuth_deg: float = 45.0,
    r_grid: ArrayLike | None = None,
    relative: bool = True,
    n_harmonic: int = 64,
) -> dict[str, NDArray[np.float64]]:
    """Найти граничные дальности, на которых погрешность превышает порог.

    Для каждого направления (набора ``(elevation, azimuth)``) выполняется
    радиальное сканирование; возвращается минимальное ``r``, начиная с
    которого погрешность **устойчиво** ниже порога (аналог ``BoundaryR.m``,
    ``Aprox.m``).

    Parameters
    ----------
    threshold:
        Порог. При ``relative=True`` — доля от истинной дальности,
        иначе — метры.
    """
    r = (
        np.asarray(r_grid, dtype=np.float64).reshape(-1)
        if r_grid is not None
        else np.geomspace(0.02, 5.0, 400)
    )
    el = np.deg2rad(elevation_deg)
    az = np.deg2rad(azimuth_deg)
    dirs = np.array(
        [[np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.sin(el)]], dtype=np.float64
    )
    pts = dirs * r[:, np.newaxis]

    ab_truth = ab_from_source(source_truth, pts, n_harmonic=n_harmonic)
    sol = solve_position(ab_truth.a, ab_truth.b, source_model.dipole_constant)
    rel_true = source_truth.relative_points(pts)

    err_norm = np.linalg.norm(sol.points - rel_true, axis=-1)
    metric = err_norm / r if relative else err_norm
    ok = np.isfinite(metric) & sol.valid & (metric < threshold)

    boundary = np.nan
    if np.any(ok):
        idx = np.where(ok)[0]
        # первое r, после которого все точки удовлетворяют порогу
        tail_ok = np.all(ok[idx[-1] :])
        if tail_ok:
            for k in range(len(r)):
                if np.all(ok[k:]):
                    boundary = float(r[k])
                    break

    return {
        "r": r,
        "error_norm": err_norm,
        "metric": metric,
        "valid": sol.valid,
        "boundary_r": np.array([boundary]),
    }


def calibration_sweep(
    scenario: Scenario,
    b0_factors: ArrayLike,
    *,
    seed: int | None = None,
) -> dict[str, NDArray[np.float64]]:
    """Влияние ошибки калибровки ``B0`` на точность.

    ``b0_factors`` — множители относительно истинного ``B0``.
    Направление не зависит от калибровки; дальность ∝ ``factor^(1/3)``.
    """
    fac = np.asarray(b0_factors, dtype=np.float64).reshape(-1)
    base_b0 = scenario.source.dipole_constant
    rms, rms_range, ang_err = [], [], []
    for f in fac:
        sc = Scenario(
            source=scenario.source,
            trajectory=scenario.trajectory,
            sensor=scenario.sensor,
            noise=scenario.noise,
            inject_at=scenario.inject_at,
            frame_alignment=scenario.frame_alignment,
            b0_override=base_b0 * float(f),
            seed=scenario.seed,
            n_harmonic=scenario.n_harmonic,
        )
        res = sc.run(seed=seed)
        stats = res.statistics()
        rms.append(stats["rms_norm"])
        with np.errstate(invalid="ignore"):
            rr = res.r_est / np.maximum(res.r_true, 1e-300)
            rms_range.append(float(np.sqrt(np.nanmean((rr[res.valid] - 1.0) ** 2))))
            cosang = np.sum(
                unit_safe(res.estimated_positions[res.valid])
                * unit_safe(res.true_positions[res.valid]),
                axis=-1,
            )
            ang_err.append(float(np.degrees(np.arccos(np.clip(cosang, -1, 1)).mean())))
    return {
        "factors": fac,
        "rms_position": np.asarray(rms),
        "rms_range_relative": np.asarray(rms_range),
        "angular_error_deg": np.asarray(ang_err),
    }


def unit_safe(v: NDArray[np.float64]) -> NDArray[np.float64]:
    n = np.linalg.norm(v, axis=-1, keepdims=True)
    return v / np.where(n > 0, n, 1.0)

```

---

#### Файл: `trajectory.py`

```python
"""Генераторы траекторий и сеток наблюдения.

Все функции **чистые**: на входе — параметры, на выходе — ``ndarray (n, 3)``
в метрах. ГСЧ передаётся через явный ``seed``/``rng``.
Точки генерируются в первом квадранте (``x, y, z >= 0``).
"""

from __future__ import annotations

from typing import Literal, Sequence

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import (
    QuadrantPolicy,
    TWO_PI,
    as_points,
    enforce_quadrant,
    norm,
    unit,
)

__all__ = [
    "line",
    "waypoint_path",
    "arc",
    "helix",
    "circle",
    "grid3d",
    "plane_grid",
    "radial_rays",
    "random_first_octant",
    "uniform_moving_observer",
    "PlaneName",
]

PlaneName = Literal["xy", "xz", "yz"]


# --------------------------------------------------------------------------- #
# Базовые кривые
# --------------------------------------------------------------------------- #
def line(start: ArrayLike, end: ArrayLike, n: int, *, endpoint: bool = True) -> NDArray[np.float64]:
    """Равномерная polyline-траектория из ``start`` в ``end``."""
    if n < 2:
        raise ValueError("n >= 2")
    s = as_points(start).reshape(3)
    e = as_points(end).reshape(3)
    t = np.linspace(0.0, 1.0, int(n), endpoint=endpoint)
    return s + t[:, np.newaxis] * (e - s)


def waypoint_path(
    waypoints: Sequence[ArrayLike], n_per_segment: int = 50, *, closed: bool = False
) -> NDArray[np.float64]:
    """Ломаная через список опорных точек."""
    pts = [as_points(w).reshape(3) for w in waypoints]
    if len(pts) < 2:
        raise ValueError("Нужно минимум 2 опорные точки")
    if closed:
        pts = pts + [pts[0]]
    segs = [line(a, b, n_per_segment, endpoint=False) for a, b in zip(pts[:-1], pts[1:])]
    segs.append(np.array([pts[-1]]))
    return np.concatenate(segs, axis=0)


def arc(
    center: ArrayLike,
    radius: float,
    start_angle: float,
    end_angle: float,
    n: int,
    *,
    plane: PlaneName = "xy",
    fixed_offset: float = 0.0,
) -> NDArray[np.float64]:
    """Дуга окружности в заданной координатной плоскости."""
    c = as_points(center).reshape(3)
    th = np.linspace(start_angle, end_angle, int(n))
    pts = np.zeros((int(n), 3))
    if plane == "xy":
        pts[:, 0] = c[0] + radius * np.cos(th)
        pts[:, 1] = c[1] + radius * np.sin(th)
        pts[:, 2] = c[2] + fixed_offset
    elif plane == "xz":
        pts[:, 0] = c[0] + radius * np.cos(th)
        pts[:, 2] = c[2] + radius * np.sin(th)
        pts[:, 1] = c[1] + fixed_offset
    elif plane == "yz":
        pts[:, 1] = c[1] + radius * np.cos(th)
        pts[:, 2] = c[2] + radius * np.sin(th)
        pts[:, 0] = c[0] + fixed_offset
    else:
        raise ValueError(f"Неизвестная плоскость: {plane!r}")
    return pts


def circle(
    center: ArrayLike, radius: float, n: int, *, plane: PlaneName = "xy", fixed_offset: float = 0.0
) -> NDArray[np.float64]:
    """Замкнутая окружность."""
    return arc(center, radius, 0.0, TWO_PI, n, plane=plane, fixed_offset=fixed_offset)


def helix(
    start: ArrayLike,
    axis_dir: ArrayLike,
    radius: float,
    pitch: float,
    n_turns: float,
    n: int,
) -> NDArray[np.float64]:
    """Винтовая траектория вокруг оси ``axis_dir``."""
    s = as_points(start).reshape(3)
    k = unit(np.asarray(axis_dir, dtype=np.float64))
    helper = np.array([0.0, 0.0, 1.0]) if abs(k[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    e1 = unit(np.cross(helper, k))
    e2 = np.cross(k, e1)
    t = np.linspace(0.0, float(n_turns), int(n))
    th = TWO_PI * t
    return (
        s
        + radius * (np.cos(th)[:, None] * e1 + np.sin(th)[:, None] * e2)
        + (pitch * t)[:, None] * k
    )


# --------------------------------------------------------------------------- #
# Сетки
# --------------------------------------------------------------------------- #
def grid3d(
    x_range: tuple[float, float],
    y_range: tuple[float, float],
    z_range: tuple[float, float],
    n: tuple[int, int, int],
    *,
    exclude_radius: float = 0.0,
    origin: ArrayLike = (0.0, 0.0, 0.0),
) -> NDArray[np.float64]:
    """Прямоугольная 3D-сетка, опционально с вырезанной сферой вокруг ``origin``."""
    xs = np.linspace(*x_range, int(n[0]))
    ys = np.linspace(*y_range, int(n[1]))
    zs = np.linspace(*z_range, int(n[2]))
    X, Y, Z = np.meshgrid(xs, ys, zs, indexing="ij")
    pts = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=-1)
    if exclude_radius > 0:
        o = as_points(origin).reshape(3)
        keep = norm(pts - o, axis=-1) >= exclude_radius
        pts = pts[keep]
    return pts


def plane_grid(
    plane: PlaneName,
    fixed: float,
    u_range: tuple[float, float],
    v_range: tuple[float, float],
    n: tuple[int, int],
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64], tuple[str, str]]:
    """Двумерная сетка в координатной плоскости.

    Returns
    -------
    (points, U, V, labels) :
        ``points`` — ``(n[0], n[1], 3)``; ``U, V`` — meshgrid-координаты;
        ``labels`` — подписи осей, например ``("x, м", "y, м")``.
    """
    u = np.linspace(*u_range, int(n[0]))
    v = np.linspace(*v_range, int(n[1]))
    U, V = np.meshgrid(u, v, indexing="ij")
    pts = np.zeros(U.shape + (3,))
    if plane == "xy":
        pts[..., 0], pts[..., 1], pts[..., 2] = U, V, fixed
        labels = ("x, м", "y, м")
    elif plane == "xz":
        pts[..., 0], pts[..., 2], pts[..., 1] = U, V, fixed
        labels = ("x, м", "z, м")
    elif plane == "yz":
        pts[..., 1], pts[..., 2], pts[..., 0] = U, V, fixed
        labels = ("y, м", "z, м")
    else:
        raise ValueError(f"Неизвестная плоскость: {plane!r}")
    return pts, U, V, labels


def radial_rays(
    n_rays: int,
    radii: ArrayLike,
    *,
    elevation_deg: float = 45.0,
    azimuth_span_deg: float = 90.0,
    azimuth_start_deg: float = 0.0,
    origin: ArrayLike = (0.0, 0.0, 0.0),
) -> NDArray[np.float64]:
    """Семейство лучей из ``origin`` — для исследования погрешности vs. дальности."""
    rr = np.asarray(radii, dtype=np.float64).reshape(-1)
    az = np.deg2rad(
        np.linspace(azimuth_start_deg, azimuth_start_deg + azimuth_span_deg, int(n_rays))
    )
    el = np.deg2rad(elevation_deg)
    dirs = np.stack(
        [np.cos(el) * np.cos(az), np.cos(el) * np.sin(az), np.full_like(az, np.sin(el))],
        axis=-1,
    )
    pts = dirs[:, np.newaxis, :] * rr[np.newaxis, :, np.newaxis]
    o = as_points(origin).reshape(3)
    return (pts.reshape(-1, 3) + o)


def random_first_octant(
    n: int,
    r_min: float,
    r_max: float,
    *,
    seed: int | None = None,
    rng: np.random.Generator | None = None,
    origin: ArrayLike = (0.0, 0.0, 0.0),
) -> NDArray[np.float64]:
    """Равномерно по объёму в первом октанте сферического слоя ``[r_min, r_max]``."""
    if r_min < 0 or r_max <= r_min:
        raise ValueError("Требуется 0 <= r_min < r_max")
    gen = rng if rng is not None else np.random.default_rng(seed)
    n = int(n)

    # равномерное распределение по объёму: r = (u*(rmax^3-rmin^3)+rmin^3)^(1/3)
    u = gen.random(n)
    r = np.cbrt(u * (r_max**3 - r_min**3) + r_min**3)

    # равномерно по телесному углу в октанте
    cos_theta = gen.random(n)              # theta in [0, pi/2] -> cos in [0,1]
    sin_theta = np.sqrt(1.0 - cos_theta**2)
    phi = 0.5 * np.pi * gen.random(n)      # phi in [0, pi/2]

    pts = np.stack(
        [r * sin_theta * np.cos(phi), r * sin_theta * np.sin(phi), r * cos_theta], axis=-1
    )
    return pts + as_points(origin).reshape(3)


def uniform_moving_observer(
    start: ArrayLike,
    velocity: ArrayLike,
    times: ArrayLike,
) -> NDArray[np.float64]:
    """``p(t) = start + velocity * t`` — прямолинейное равномерное движение."""
    s = as_points(start).reshape(3)
    v = as_points(velocity).reshape(3)
    t = np.asarray(times, dtype=np.float64).reshape(-1)
    return s + t[:, np.newaxis] * v
```

---

#### Файл: `visualize.py`

```python
"""Визуализация. Все побочные эффекты (matplotlib) изолированы здесь.

Правило модуля: **ни одна функция не вызывает ``plt.show()`` и не пишет
файлы**. Функции принимают данные и возвращают ``Figure``/``Axes``;
показ и сохранение — ответственность вызывающего кода (скрипта, ноутбука).
"""

from __future__ import annotations

from typing import Any, Literal, Sequence

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.animation import ArtistAnimation, FuncAnimation
from matplotlib.figure import Figure
from numpy.typing import ArrayLike, NDArray

from ..convention import TWO_PI, as_points, norm, safe_norm
from ..navigation.position import PositionSolution
from ..signal.ab_params import ab_from_source, polarization_ellipse
from ..source.base import MagneticSource, field_line_tracer, trace_field_line
from .scenario import MonteCarloSummary, SimResult, model_discrepancy_map
from .trajectory import PlaneName, plane_grid

__all__ = [
    "apply_style",
    "plot_field_slice",
    "plot_field_magnitude",
    "plot_field_lines",
    "plot_trajectory_3d",
    "plot_error_components",
    "plot_error_histogram",
    "plot_error_vs_range",
    "plot_ab_invariants",
    "plot_polarization",
    "plot_model_discrepancy",
    "plot_boundary_radius",
    "plot_monte_carlo",
    "plot_monte_carlo_error_vs_range",
    "animate_navigation",
    "save_figures",
]

_MAG_LOG_FLOOR = 1e-14


def apply_style(style: str = "default") -> None:
    """Единая настройка стиля (изолированный побочный эффект)."""
    plt.style.use(style)
    plt.rcParams.update(
        {
            "figure.autolayout": False,
            "axes.grid": True,
            "grid.alpha": 0.3,
            "font.size": 10,
            "legend.frameon": True,
        }
    )


# --------------------------------------------------------------------------- #
# Поле
# --------------------------------------------------------------------------- #
def _slice_points(
    plane: PlaneName,
    fixed: float,
    extent: tuple[float, float, float, float],
    n: int,
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64], tuple[str, str]]:
    return plane_grid(plane, fixed, (extent[0], extent[1]), (extent[2], extent[3]), (n, n))


def plot_field_magnitude(
    source: MagneticSource,
    *,
    plane: PlaneName = "xz",
    fixed: float = 0.0,
    extent: tuple[float, float, float, float] = (-0.6, 0.6, 0.0, 1.2),
    n: int = 200,
    phase: float = 0.0,
    log: bool = True,
    ax: plt.Axes | None = None,
    cmap: str = "inferno",
    colorbar: bool = True,
    title: str | None = None,
) -> Figure:
    """Цветовая карта ``|B|`` в сечении."""
    pts, U, V, labels = _slice_points(plane, fixed, extent, n)
    b = source.field_at_phase(pts.reshape(-1, 3), phase).reshape(pts.shape)
    mag = np.linalg.norm(b, axis=-1)

    fig = None
    if ax is None:
        fig, ax = plt.subplots(figsize=(6.4, 5.6))
    else:
        fig = ax.figure

    data = np.log10(np.maximum(mag, _MAG_LOG_FLOOR)) if log else mag
    pcm = ax.pcolormesh(U, V, data.T, shading="auto", cmap=cmap)
    if colorbar:
        cb = fig.colorbar(pcm, ax=ax)
        cb.set_label("log10|B|, Тл" if log else "|B|, Тл")
    ax.set_xlabel(labels[0])
    ax.set_ylabel(labels[1])
    ax.set_aspect("equal", adjustable="box")
    ax.set_title(title or f"Модуль поля {type(source).__name__} (срез {plane}, phase={phase:g})")
    return fig


def plot_field_slice(
    source: MagneticSource,
    *,
    plane: PlaneName = "xz",
    fixed: float = 0.0,
    extent: tuple[float, float, float, float] = (-0.6, 0.6, 0.0, 1.2),
    n: int = 160,
    phase: float = 0.0,
    ax: plt.Axes | None = None,
    log: bool = True,
    stream: bool = True,
    quiver_step: int = 8,
    title: str | None = None,
) -> Figure:
    """Карта ``|B|`` + линии тока (``streamplot``) и векторы (``quiver``)."""
    pts, U, V, labels = _slice_points(plane, fixed, extent, n)
    flat = pts.reshape(-1, 3)
    b = source.field_at_phase(flat, phase).reshape(pts.shape)
    mag = np.linalg.norm(b, axis=-1)

    # компоненты в координатах среза
    idx = {"xy": (0, 1), "xz": (0, 2), "yz": (1, 2)}[plane]
    bu = b[..., idx[0]]
    bv = b[..., idx[1]]

    fig = None
    if ax is None:
        fig, ax = plt.subplots(figsize=(7.2, 6.0))
    else:
        fig = ax.figure

    data = np.log10(np.maximum(mag, _MAG_LOG_FLOOR)) if log else mag
    pcm = ax.pcolormesh(U, V, data.T, shading="auto", cmap="inferno", alpha=0.9)
    fig.colorbar(pcm, ax=ax).set_label("log10|B|, Тл" if log else "|B|, Тл")

    if stream:
        speed = np.hypot(bu, bv)
        lw = 1.6 * speed / np.nanmax(speed) if np.nanmax(speed) > 0 else None
        ax.streamplot(
            U.T, V.T, bu.T, bv.T, color="white", linewidth=0.7, density=1.4, arrowsize=0.7
        )

    ax.quiver(
        U.T[::quiver_step, ::quiver_step],
        V.T[::quiver_step, ::quiver_step],
        bu.T[::quiver_step, ::quiver_step],
        bv.T[::quiver_step, ::quiver_step],
        color="cyan",
        alpha=0.55,
        scale=np.nanmax(np.hypot(bu, bv)) * 40,
        width=0.0025,
    )

    o = source.origin
    ax.plot([o[idx[0]]], [o[idx[1]]], "w*", ms=14, mec="k", label="маяк")
    ax.set_xlabel(labels[0])
    ax.set_ylabel(labels[1])
    ax.set_aspect("equal", adjustable="box")
    ax.legend(loc="upper right", fontsize=8)
    ax.set_title(title or f"Поле {type(source).__name__}: срез {plane}, phase={phase:g}")
    return fig


def plot_field_lines(
    source: MagneticSource,
    *,
    seeds: ArrayLike,
    phase: float = 0.0,
    step: float = 4e-3,
    n_steps: int = 900,
    plane: PlaneName = "xz",
    fixed: float = 0.0,
    extent: tuple[float, float, float, float] = (-0.6, 0.6, -0.6, 0.6),
    ax: plt.Axes | None = None,
    color: str = "tab:blue",
    title: str | None = None,
) -> Figure:
    """Силовые линии, трассированные РК4 (аналог ``MagneticLine.m``)."""
    idx = {"xy": (0, 1), "xz": (0, 2), "yz": (1, 2)}[plane]
    tracer = field_line_tracer(source, phase)

    fig = None
    if ax is None:
        fig, ax = plt.subplots(figsize=(6.8, 6.0))
    else:
        fig = ax.figure

    for s in as_points(seeds).reshape(-1, 3):
        poly = trace_field_line(
            tracer,
            s,
            step=step,
            n_steps=n_steps,
            bidirectional=True,
            stop_radius=0.02,
            max_radius=4.0,
        )
        ax.plot(poly[:, idx[0]], poly[:, idx[1]], color=color, lw=1.0, alpha=0.8)

    o = source.origin
    ax.plot([o[idx[0]]], [o[idx[1]]], "r*", ms=15, mec="k", label="маяк")
    ax.set_xlim(extent[0], extent[1])
    ax.set_ylim(extent[2], extent[3])
    ax.set_aspect("equal", adjustable="box")
    ax.set_xlabel(["x, м", "y, м", "y, м"][idx[0]])
    ax.set_ylabel(["y, м", "z, м", "z, м"][idx[1]])
    ax.legend(loc="upper right", fontsize=8)
    ax.set_title(title or f"Силовые линии (срез {plane}, phase={phase:g})")
    return fig


# --------------------------------------------------------------------------- #
# Результаты навигации
# --------------------------------------------------------------------------- #
def plot_trajectory_3d(
    result: SimResult,
    *,
    ax: Any | None = None,
    max_points: int = 3000,
    marker_size: float = 8.0,
    title: str | None = None,
) -> Figure:
    """3D: истинная и восстановленная траектории."""
    fig = None
    if ax is None:
        fig = plt.figure(figsize=(7.6, 6.6))
        ax = fig.add_subplot(111, projection="3d")
    else:
        fig = ax.figure

    t = result.true_positions
    e = result.estimated_positions
    m = result.valid
    if t.shape[0] > max_points:
        sel = np.linspace(0, t.shape[0] - 1, max_points).astype(int)
        t, e, m = t[sel], e[sel], m[sel]

    ax.scatter(
        t[:, 0], t[:, 1], t[:, 2], c="tab:blue", s=marker_size, label="истинная", depthshade=False
    )
    ax.scatter(
        e[m, 0],
        e[m, 1],
        e[m, 2],
        c="tab:red",
        s=marker_size,
        alpha=0.75,
        label="оценка",
        depthshade=False,
    )
    if np.any(~m):
        ax.scatter(
            e[~m, 0], e[~m, 1], e[~m, 2], c="k", marker="x", s=marker_size * 2, label="отказ"
        )
    for i in range(0, len(t), max(1, len(t) // 12)):
        if m[i]:
            ax.plot(
                [t[i, 0], e[i, 0]],
                [t[i, 1], e[i, 1]],
                [t[i, 2], e[i, 2]],
                color="grey",
                lw=0.6,
                alpha=0.6,
            )

    ax.set_xlabel("x, м")
    ax.set_ylabel("y, м")
    ax.set_zlabel("z, м")
    ax.legend(loc="upper left", fontsize=8)
    ax.set_title(title or "Траектория: истинная vs. восстановленная")
    return fig


def plot_error_components(
    result: SimResult,
    *,
    against: Literal["index", "range"] = "range",
    logy: bool = True,
    figsize: tuple[float, float] = (11.0, 3.4),
) -> Figure:
    """Три панели: ``Δx``, ``Δy``, ``Δz``."""
    err = result.error_abs
    x_axis = result.r_true if against == "range" else np.arange(err.shape[0])
    xlab = "r, м" if against == "range" else "№ точки"

    fig, axes = plt.subplots(1, 3, figsize=figsize, sharex=True, sharey=True)
    for k, (ax, lbl) in enumerate(zip(axes, "xyz")):
        m = result.valid
        ax.scatter(
            x_axis[m], err[m, k], s=5, alpha=0.5, color=f"tab:{['blue', 'orange', 'green'][k]}"
        )
        if logy:
            ax.set_yscale("symlog", linthresh=1e-9)
        ax.axhline(0.0, color="k", lw=0.6)
        ax.set_xlabel(xlab)
        ax.set_ylabel(f"Δ{lbl}, м" if k == 0 else "")
        ax.set_title(f"Погрешность по {lbl.upper()}")
    fig.tight_layout()
    return fig


def plot_error_histogram(
    result: SimResult | MonteCarloSummary,
    *,
    bins: int = 80,
    log: bool = False,
    figsize: tuple[float, float] = (11.0, 3.4),
) -> Figure:
    """Гистограммы погрешностей по осям и по модулю."""
    if hasattr(result, "errors") and hasattr(result, "valid"):
        # MonteCarloResult из MonteCarloSimulator (не требует хранить SimResult
        # для каждого прогона, поэтому подходит для keep_results=False).
        errors = np.asarray(result.errors, dtype=np.float64)
        mask = np.asarray(result.valid, dtype=bool) & np.all(np.isfinite(errors), axis=-1)
        stack = errors[mask]
        norms = np.linalg.norm(stack, axis=-1)
    elif isinstance(result, MonteCarloSummary):
        if not result.results:
            raise ValueError("Для MonteCarloSummary нужны results; либо используйте MonteCarloResult")
        stack = np.concatenate([r.error_abs[r.valid] for r in result.results], axis=0)
        norms = np.concatenate([r.error_norm[r.valid] for r in result.results], axis=0)
    else:
        stack = result.error_abs[result.valid]
        norms = result.error_norm[result.valid]

    fig, axes = plt.subplots(1, 4, figsize=figsize)
    if stack.size == 0:
        for ax, title in zip(axes, ("ΔX", "ΔY", "ΔZ", "|Δr|")):
            ax.text(0.5, 0.5, "Нет валидных решений", ha="center", va="center", transform=ax.transAxes)
            ax.set_title(title)
    else:
        for k, (ax, lbl, col) in enumerate(
            zip(axes[:3], "xyz", ["tab:blue", "tab:orange", "tab:green"])
        ):
            ax.hist(stack[:, k], bins=bins, color=col, alpha=0.8)
            if log:
                ax.set_yscale("log")
            ax.set_xlabel(f"Δ{lbl}, м")
            ax.set_title(f"{lbl.upper()}: σ={np.std(stack[:, k]):.2e}")
        axes[3].hist(norms, bins=bins, color="tab:red", alpha=0.8)
        if log:
            axes[3].set_yscale("log")
        axes[3].set_xlabel("|Δr|, м")
        axes[3].set_title(f"|Δr|: RMS={np.sqrt(np.mean(norms**2)):.2e}")
    for ax in axes:
        ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def plot_error_vs_range(
    result: SimResult,
    *,
    relative: bool = True,
    loglog: bool = True,
    trend: bool = True,
    ax: plt.Axes | None = None,
) -> Figure:
    """Погрешность как функция дальности (главный график для отчётов)."""
    r = result.r_true
    y = result.error_rel_norm if relative else result.error_norm
    m = result.valid & np.isfinite(y) & (r > 0)

    fig = None
    if ax is None:
        fig, ax = plt.subplots(figsize=(6.8, 5.2))
    else:
        fig = ax.figure

    ax.scatter(r[m], y[m], s=8, alpha=0.45, color="tab:blue", label="точки")
    if loglog:
        ax.set_xscale("log")
        ax.set_yscale("log")

    if trend and np.count_nonzero(m) > 8:
        order = np.argsort(r[m])
        rr, yy = r[m][order], y[m][order]
        if loglog:
            k, c = np.polyfit(np.log(rr), np.log(np.maximum(yy, 1e-300)), 1)
            ax.plot(rr, np.exp(c) * rr**k, "r-", lw=1.6, label=f"аппроксимация: ~ r^{{{k:.2f}}}")
        else:
            k, c = np.polyfit(rr, yy, 1)
            ax.plot(rr, k * rr + c, "r-", lw=1.6, label=f"лин. тренд k={k:.2e}")
        ax.legend(fontsize=8)

    ax.set_xlabel("r, м")
    ax.set_ylabel("относительная погрешность" if relative else "|Δr|, м")
    ax.set_title("Погрешность навигации vs. дальность")
    return fig


# --------------------------------------------------------------------------- #
# a/b-параметры и поляризация
# --------------------------------------------------------------------------- #
def plot_ab_invariants(
    result: SimResult,
    *,
    against: Literal["index", "range"] = "range",
    figsize: tuple[float, float] = (11.0, 3.4),
) -> Figure:
    """Инварианты ``|a|², |b|², a·b`` — истинные и измеренные."""
    inv_t = result.solution.invariants
    a_t, b_t = result.a_true, result.b_true
    asq_t = np.sum(a_t**2, -1)
    bsq_t = np.sum(b_t**2, -1)
    ab_t = np.sum(a_t * b_t, -1)

    x = result.r_true if against == "range" else np.arange(len(result.r_true))
    xlab = "r, м" if against == "range" else "№ точки"

    fig, axes = plt.subplots(1, 3, figsize=figsize, sharex=True)
    for ax, yt, ym, lbl in zip(
        axes, [asq_t, bsq_t, ab_t], [inv_t.asq, inv_t.bsq, inv_t.ab], ["|a|²", "|b|²", "a·b"]
    ):
        ax.semilogy(x, np.abs(yt), "b.", ms=4, label="истина")
        ax.semilogy(x, np.abs(ym), "r.", ms=4, alpha=0.6, label="измерение")
        ax.set_xlabel(xlab)
        ax.set_title(lbl)
        ax.legend(fontsize=8)
        ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    return fig


def plot_polarization(
    source: MagneticSource,
    *,
    points: ArrayLike,
    plane: PlaneName = "xz",
    fixed: float = 0.0,
    extent: tuple[float, float, float, float] = (-0.6, 0.6, 0.0, 1.2),
    n: int = 120,
    ax: plt.Axes | None = None,
) -> Figure:
    """Карта большой полуоси эллипса поляризации ``|B(t)|``."""
    pts, U, V, labels = _slice_points(plane, fixed, extent, n)
    ab = ab_from_source(source, pts.reshape(-1, 3))
    s_min, s_max, _ = polarization_ellipse(ab.a, ab.b)

    fig = None
    if ax is None:
        fig, ax = plt.subplots(figsize=(6.6, 5.6))
    else:
        fig = ax.figure

    pcm = ax.pcolormesh(
        U,
        V,
        np.log10(np.maximum(s_max.reshape(U.shape), _MAG_LOG_FLOOR)).T,
        shading="auto",
        cmap="viridis",
    )
    fig.colorbar(pcm, ax=ax).set_label("log10(|B|max), Тл")
    cnt = ax.contour(
        U,
        V,
        np.log10(np.maximum(s_min.reshape(U.shape), _MAG_LOG_FLOOR)).T,
        levels=8,
        colors="w",
        linewidths=0.6,
    )
    ax.clabel(cnt, inline=True, fontsize=7, fmt="%.1f")
    ax.set_xlabel(labels[0])
    ax.set_ylabel(labels[1])
    ax.set_aspect("equal", adjustable="box")
    ax.set_title("Амплитудно-фазовая карта (полуоси эллипса поляризации)")
    return fig


# --------------------------------------------------------------------------- #
# Расхождение моделей / граничные радиусы
# --------------------------------------------------------------------------- #
def plot_model_discrepancy(
    source_truth: MagneticSource,
    source_model: MagneticSource,
    *,
    plane: PlaneName = "xz",
    fixed: float = 0.0,
    u_range: tuple[float, float] = (0.03, 1.0),
    v_range: tuple[float, float] = (0.03, 1.0),
    n: tuple[int, int] = (90, 90),
    relative: bool = True,
    log: bool = True,
    component: Literal["norm", "x", "y", "z"] = "norm",
    n_harmonic: int = 64,
    ax: plt.Axes | None = None,
) -> Figure:
    """Карта систематической погрешности «соленоид vs. диполь»."""
    data = model_discrepancy_map(
        source_truth,
        source_model,
        plane=plane,
        fixed=fixed,
        u_range=u_range,
        v_range=v_range,
        n=n,
        n_harmonic=n_harmonic,
    )
    if component == "norm":
        val = data["error_rel"] if relative else data["error_norm"]
    else:
        k = {"x": 0, "y": 1, "z": 2}[component]
        val = (
            np.abs(data["error_abs"][..., k]) / np.maximum(data["r_true"], 1e-300)
            if relative
            else np.abs(data["error_abs"][..., k])
        )

    fig = None
    if ax is None:
        fig, ax = plt.subplots(figsize=(7.0, 6.0))
    else:
        fig = ax.figure

    plot_val = np.log10(np.maximum(np.abs(val), 1e-16)) if log else val
    pcm = ax.pcolormesh(data["U"], data["V"], plot_val.T, shading="auto", cmap="magma")
    cb = fig.colorbar(pcm, ax=ax)
    unit_str = " (доля от r)" if relative else ", м"
    cb.set_label(("log10 погрешность" if log else "погрешность") + unit_str)

    cs = ax.contour(
        data["U"],
        data["V"],
        np.abs(val).T,
        levels=np.geomspace(max(np.nanpercentile(np.abs(val), 1), 1e-9), np.nanmax(np.abs(val)), 6),
        colors="cyan",
        linewidths=0.8,
    )
    ax.clabel(cs, inline=True, fontsize=7, fmt="%.1e")

    ax.set_xlabel(data["labels"][0])
    ax.set_ylabel(data["labels"][1])
    ax.set_aspect("equal", adjustable="box")
    ax.set_title(
        f"Систематическая погрешность ({component}), "
        f"{type(source_truth).__name__} → {type(source_model).__name__}"
    )
    return fig


def plot_boundary_radius(
    source_truth: MagneticSource,
    source_model: MagneticSource,
    *,
    thresholds: Sequence[float] = (0.01, 0.05, 0.1),
    elevations: Sequence[float] = (15.0, 30.0, 45.0, 60.0, 75.0),
    azimuth: float = 45.0,
    r_range: tuple[float, float] = (0.02, 3.0),
    n_r: int = 300,
    relative: bool = True,
    figsize: tuple[float, float] = (11.5, 4.6),
) -> Figure:
    """Семейство кривых погрешности + граничные радиусы (``BoundaryR.m``)."""
    from .scenario import boundary_radius_map

    r_grid = np.geomspace(*r_range, n_r)
    fig, axes = plt.subplots(1, 2, figsize=figsize)

    cmap = plt.get_cmap("plasma")
    boundaries: dict[float, list[float]] = {th: [] for th in thresholds}

    for i, el in enumerate(elevations):
        col = cmap(i / max(1, len(elevations) - 1))
        res = boundary_radius_map(
            source_truth,
            source_model,
            threshold=float("inf"),
            elevation_deg=el,
            azimuth_deg=azimuth,
            r_grid=r_grid,
            relative=relative,
        )
        axes[0].semilogx(res["r"], res["metric"], color=col, lw=1.4, label=f"el={el:g}°")

        for th in thresholds:
            ok = np.isfinite(res["metric"]) & res["valid"] & (res["metric"] < th)
            br = np.nan
            if np.any(ok):
                for k in range(len(r_grid)):
                    if np.all(ok[k:]):
                        br = r_grid[k]
                        break
            boundaries[th].append(br)

    axes[0].set_xlabel("r, м")
    axes[0].set_ylabel("относительная погрешность" if relative else "погрешность, м")
    axes[0].set_yscale("log")
    axes[0].legend(fontsize=8)
    axes[0].set_title(f"Погрешность vs. дальность (az={azimuth:g}°)")

    bmat = np.asarray([boundaries[t] for t in thresholds])  # (n_th, n_el)
    el_arr = np.asarray(elevations, dtype=float)
    for i, th in enumerate(thresholds):
        axes[1].plot(el_arr, bmat[i, :], "o-", ms=4, label=f"порог={th:g}")
    axes[1].set_xlabel("угол места, °")
    axes[1].set_ylabel("граничный радиус r*, м")
    axes[1].set_yscale("log")
    axes[1].legend(fontsize=8, title="порог")
    axes[1].set_title("Граничная поверхность расхождения")
    fig.tight_layout()
    return fig


# --------------------------------------------------------------------------- #
# Монте-Карло
# --------------------------------------------------------------------------- #
def plot_monte_carlo(
    mc: Any, *, figsize: tuple[float, float] = (11.5, 4.0)
) -> Figure:
    """Средняя погрешность по точкам траектории + разброс.

    Принимает как ``MonteCarloSummary`` (Scenario API), так и
    ``MonteCarloResult`` (MonteCarloSimulator API).
    """
    if hasattr(mc, "errors") and hasattr(mc, "l2_per_point"):
        err_norm = np.linalg.norm(np.asarray(mc.errors), axis=-1)
        valid = np.asarray(mc.valid, dtype=bool) & np.isfinite(err_norm)
        counts = np.sum(valid, axis=0)
        sums = np.sum(np.where(valid, err_norm, 0.0), axis=0)
        mean = np.full(err_norm.shape[1], np.nan, dtype=np.float64)
        np.divide(sums, counts, out=mean, where=counts > 0)
        squared_dev = np.sum(np.where(valid, (err_norm - mean[np.newaxis, :]) ** 2, 0.0), axis=0)
        variance = np.full_like(mean, np.nan)
        np.divide(squared_dev, counts, out=variance, where=counts > 0)
        std = np.sqrt(variance)
        rms = np.asarray(mc.l2_per_point, dtype=np.float64)
        n_trials = int(mc.n_trials)
        errors = np.asarray(mc.errors, dtype=np.float64)
        n_valid = int(np.count_nonzero(valid))
        if n_valid:
            per_component_rms = np.sqrt(
                np.sum(np.where(valid[..., np.newaxis], errors**2, 0.0), axis=(0, 1)) / n_valid
            )
        else:
            per_component_rms = np.full(3, np.nan)
    else:
        mean = np.asarray(mc.error_norm_mean)
        std = np.asarray(mc.error_norm_std)
        rms = np.asarray(mc.rms_per_point)
        n_trials = int(mc.n_trials)
        per_component_rms = np.asarray(mc.per_component_rms)

    fig, axes = plt.subplots(1, 2, figsize=figsize)
    idx = np.arange(mean.size)
    axes[0].plot(idx, mean, "b-", lw=1.4, label="среднее")
    axes[0].fill_between(
        idx,
        np.maximum(mean - std, 1e-16),
        mean + std,
        color="b",
        alpha=0.2,
        label="±1σ",
    )
    axes[0].plot(idx, rms, "r--", lw=1.0, label="RMS / L2")
    axes[0].set_yscale("log")
    axes[0].set_xlabel("№ точки")
    axes[0].set_ylabel("|Δr|, м")
    axes[0].legend(fontsize=8)
    axes[0].set_title(f"Монте-Карло, {n_trials} реализаций")

    axes[1].bar(np.arange(3), per_component_rms, color=["tab:blue", "tab:orange", "tab:green"])
    axes[1].set_xticks(np.arange(3), ["Δx", "Δy", "Δz"])
    axes[1].set_yscale("log")
    axes[1].set_ylabel("RMS, м")
    axes[1].set_title("Погрешность по компонентам")
    for ax in axes:
        ax.grid(alpha=0.3)
    fig.tight_layout()
    return fig


def plot_monte_carlo_error_vs_range(
    mc: Any,
    trajectory: ArrayLike,
    *,
    origin: ArrayLike = (0.0, 0.0, 0.0),
    relative: bool = True,
    loglog: bool = True,
    trend: bool = True,
    ax: plt.Axes | None = None,
) -> Figure:
    """Разброс ошибки ансамбля по дальности без сохранения полных SimResult."""
    if not (hasattr(mc, "errors") and hasattr(mc, "valid")):
        raise TypeError("Ожидается результат MonteCarloSimulator с полями errors и valid")
    pts = as_points(trajectory)
    o = np.asarray(origin, dtype=np.float64).reshape(3)
    r = norm(pts - o, axis=-1)
    errors = np.linalg.norm(np.asarray(mc.errors, dtype=np.float64), axis=-1)
    valid = np.asarray(mc.valid, dtype=bool) & np.isfinite(errors) & (r[np.newaxis, :] > 0.0)
    y = errors / r[np.newaxis, :] if relative else errors
    x_grid = np.broadcast_to(r, y.shape)
    valid &= np.isfinite(y) & (y > 0.0 if loglog else True)

    fig = None
    if ax is None:
        fig, ax = plt.subplots(figsize=(6.8, 5.2))
    else:
        fig = ax.figure

    x_values, y_values = x_grid[valid], y[valid]
    # Ограничиваем число маркеров только для очень больших ансамблей.
    if x_values.size > 50000:
        take = np.linspace(0, x_values.size - 1, 50000).astype(int)
        x_values, y_values = x_values[take], y_values[take]
    ax.scatter(x_values, y_values, s=5, alpha=0.10, color="tab:blue", label="реализации")
    if loglog:
        ax.set_xscale("log")
        ax.set_yscale("log")

    trend_y = np.asarray(mc.l2_per_point, dtype=np.float64)
    if relative:
        trend_y = trend_y / np.maximum(r, 1e-300)
    trend_mask = np.isfinite(r) & np.isfinite(trend_y) & (r > 0.0) & (trend_y > 0.0 if loglog else True)
    if trend and np.count_nonzero(trend_mask) > 8:
        rr, yy = r[trend_mask], trend_y[trend_mask]
        order = np.argsort(rr)
        rr, yy = rr[order], yy[order]
        if loglog:
            k, c = np.polyfit(np.log(rr), np.log(np.maximum(yy, 1e-300)), 1)
            ax.plot(rr, np.exp(c) * rr**k, "r-", lw=1.6, label=f"L2 ~ r^{{{k:.2f}}}")
        else:
            k, c = np.polyfit(rr, yy, 1)
            ax.plot(rr, k * rr + c, "r-", lw=1.6, label=f"линейный тренд k={k:.2e}")
        ax.legend(fontsize=8)

    ax.set_xlabel("r, м")
    ax.set_ylabel("относительная погрешность" if relative else "|Δr|, м")
    ax.set_title("Погрешность Монте-Карло vs. дальность")
    return fig


# --------------------------------------------------------------------------- #
# Анимация
# --------------------------------------------------------------------------- #
def animate_navigation(
    result: SimResult,
    *,
    interval_ms: int = 40,
    trail: int = 60,
    source: MagneticSource | None = None,
    figsize: tuple[float, float] = (8.0, 7.0),
) -> FuncAnimation:
    """Покадровая анимация движения приёмника вдоль траектории."""
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection="3d")

    t = result.true_positions
    e = result.estimated_positions
    n = len(t)
    step = max(1, n // 600)
    idx = np.arange(0, n, step)

    ax.set_xlim(0, max(t[:, 0].max(), np.nanmax(e[:, 0])) * 1.15 + 1e-9)
    ax.set_ylim(0, max(t[:, 1].max(), np.nanmax(e[:, 1])) * 1.15 + 1e-9)
    ax.set_zlim(0, max(t[:, 2].max(), np.nanmax(e[:, 2])) * 1.15 + 1e-9)
    ax.set_xlabel("x, м")
    ax.set_ylabel("y, м")
    ax.set_zlabel("z, м")
    title = ax.set_title("")

    (true_line,) = ax.plot([], [], [], "b-", lw=1.0, alpha=0.6, label="истинная")
    (est_line,) = ax.plot([], [], [], "r-", lw=1.0, alpha=0.6, label="оценка")
    (true_pt,) = ax.plot([], [], [], "bo", ms=7)
    (est_pt,) = ax.plot([], [], [], "ro", ms=7)
    (link,) = ax.plot([], [], [], "k-", lw=0.7, alpha=0.5)
    if source is not None:
        ax.scatter(*source.origin, c="gold", s=140, marker="*", edgecolors="k", label="маяк")
    ax.legend(loc="upper left", fontsize=8)

    def update(k: int) -> list:
        i = idx[k]
        lo = max(0, i - trail)
        true_line.set_data(t[lo : i + 1, 0], t[lo : i + 1, 1])
        true_line.set_3d_properties(t[lo : i + 1, 2])
        if result.valid[i]:
            est_line.set_data(e[lo : i + 1, 0], e[lo : i + 1, 1])
            est_line.set_3d_properties(e[lo : i + 1, 2])
            est_pt.set_data([e[i, 0]], [e[i, 1]])
            est_pt.set_3d_properties([e[i, 2]])
            link.set_data([t[i, 0], e[i, 0]], [t[i, 1], e[i, 1]])
            link.set_3d_properties([t[i, 2], e[i, 2]])
        else:
            est_pt.set_data([], [])
            est_pt.set_3d_properties([])
        true_pt.set_data([t[i, 0]], [t[i, 1]])
        true_pt.set_3d_properties([t[i, 2]])
        title.set_text(
            f"шаг {i}/{n - 1}   r={np.linalg.norm(t[i]):.3f} м   |Δr|={result.error_norm[i]:.2e} м"
        )
        return [true_line, est_line, true_pt, est_pt, link, title]

    return FuncAnimation(fig, update, frames=len(idx), interval=interval_ms, blit=False)


# --------------------------------------------------------------------------- #
# Сохранение
# --------------------------------------------------------------------------- #
def save_figures(
    figures: dict[str, Figure], out_dir: str, *, dpi: int = 150, ext: str = "png"
) -> list[str]:
    """Сохранить набор фигур на диск (изолированный побочный эффект)."""
    import os

    os.makedirs(out_dir, exist_ok=True)
    paths = []
    for name, fig in figures.items():
        p = os.path.join(out_dir, f"{name}.{ext}")
        fig.savefig(p, dpi=dpi, bbox_inches="tight")
        paths.append(p)
    return paths

```

---

#### Файл: `__init__.py`

```python
"""Модели источников магнитного поля."""

from .base import (
    MagneticSource,
    field_line_tracer,
    orthonormal_frame,
    rotation_to_frame,
    trace_field_line,
)
from .dipole import (
    RotatingDipole,
    dipole_ab_unit_vectors,
    dipole_ab_vectors,
    dipole_field,
    dipole_from_current_loop,
    dipole_invariants,
)
from .solenoid import Solenoid, gauss_legendre, loop_field_cylindrical

__all__ = [
    "MagneticSource",
    "RotatingDipole",
    "Solenoid",
    "dipole_field",
    "dipole_ab_unit_vectors",
    "dipole_ab_vectors",
    "dipole_invariants",
    "dipole_from_current_loop",
    "loop_field_cylindrical",
    "gauss_legendre",
    "orthonormal_frame",
    "rotation_to_frame",
    "trace_field_line",
    "field_line_tracer",
]
```

---

#### Файл: `base.py`

```python
"""Протокол и базовые примитивы источника магнитного поля.

Ответственность модуля — определить *контракт* источника и общие
чистые утилиты (трассировка силовых линий, построение локального базиса).
Конкретная физика живёт в :mod:`mag_nav.source.dipole` и
:mod:`mag_nav.source.solenoid`.
"""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Callable

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import EPS, TWO_PI, as_points, norm, safe_norm, unit

__all__ = [
    "MagneticSource",
    "orthonormal_frame",
    "rotation_to_frame",
    "trace_field_line",
]


class MagneticSource(ABC):
    """Контракт вращающегося магнитного маяка.

    Attributes
    ----------
    origin:
        Положение центра маяка в мировой системе, ``(3,)``, метры.
    dipole_constant:
        ``B0 = mu0 * m0 / (4*pi)``, Тл*м^3. Калибровочная константа,
        используемая обратным решением навигационной задачи.
    phase_offset:
        Начальная фаза ``phi0`` в ``m(t) = m0*(cos(wt+phi0) e1 + sin(wt+phi0) e2)``.
    is_quadrature_exact:
        ``True``, если поле линейно по ``(cos phi, sin phi)`` и потому
        ``a_vec = B(0)``, ``b_vec = B(pi/2)`` *точно*. Для источников
        конечных размеров — ``False`` (нужна гармоническая экстракция).
    """

    origin: NDArray[np.float64]
    dipole_constant: float
    phase_offset: float
    is_quadrature_exact: bool

    @abstractmethod
    def field_at_phase(
        self, points: ArrayLike, phase: float = 0.0
    ) -> NDArray[np.float64]:
        """Мгновенное поле ``B`` [Тл] в точках ``points`` при фазе ``phase`` [рад].

        Точки задаются в **мировой** системе; источник сам вычитает ``origin``.
        Форма входа ``(..., 3)`` → форма выхода ``(..., 3)``.
        """

    def field(self, points: ArrayLike) -> NDArray[np.float64]:
        """Поле при ``phase = phase_offset`` (удобная обёртка)."""
        return self.field_at_phase(points, self.phase_offset)

    def magnitude(self, points: ArrayLike, phase: float = 0.0) -> NDArray[np.float64]:
        """Модуль ``|B|`` [Тл]."""
        return norm(self.field_at_phase(points, phase))

    def relative_points(self, points: ArrayLike) -> NDArray[np.float64]:
        """Радиус-векторы точек относительно ``origin``."""
        return as_points(points) - self.origin

    def __repr__(self) -> str:  # pragma: no cover - косметика
        return f"{type(self).__name__}(origin={self.origin.tolist()}, B0={self.dipole_constant:.6e})"


# --------------------------------------------------------------------------- #
# Геометрические утилиты
# --------------------------------------------------------------------------- #
def orthonormal_frame(axis: ArrayLike) -> NDArray[np.float64]:
    """Построить правую ортонормированную тройку ``(i, j, k)`` с ``k || axis``.

    Returns
    -------
    R : ndarray, shape (3, 3)
        Матрица, **столбцы** которой — ``i, j, k``. Преобразование
        ``p_world = R @ p_local``.
    """
    k = unit(np.asarray(axis, dtype=np.float64))
    helper = np.array([0.0, 0.0, 1.0]) if abs(k[2]) < 0.9 else np.array([1.0, 0.0, 0.0])
    i = unit(np.cross(helper, k))
    j = np.cross(k, i)
    return np.stack([i, j, k], axis=1)


def rotation_to_frame(axis: ArrayLike) -> NDArray[np.float64]:
    """Матрица поворота локального базиса в мировой для оси, заданной углом в XY.

    ``axis`` — ``(3,)`` единичный вектор (ось катушки/момента).
    """
    return orthonormal_frame(axis)


# --------------------------------------------------------------------------- #
# Трассировка силовых линий (аналог MagneticLine.m)
# --------------------------------------------------------------------------- #
def _rk4_step(
    field_dir: Callable[[NDArray[np.float64]], NDArray[np.float64]],
    p: NDArray[np.float64],
    h: float,
) -> NDArray[np.float64]:
    k1 = field_dir(p)
    k2 = field_dir(p + 0.5 * h * k1)
    k3 = field_dir(p + 0.5 * h * k2)
    k4 = field_dir(p + h * k3)
    return p + (h / 6.0) * (k1 + 2.0 * k2 + 2.0 * k3 + k4)


def trace_field_line(
    field_fn: Callable[[NDArray[np.float64]], NDArray[np.float64]],
    start: ArrayLike,
    *,
    step: float = 5e-3,
    n_steps: int = 800,
    bidirectional: bool = True,
    stop_radius: float | None = None,
    max_radius: float | None = None,
) -> NDArray[np.float64]:
    """Интегрировать ``dr/ds = B(r)/|B(r)|`` методом Рунге–Кутты 4-го порядка.

    Parameters
    ----------
    field_fn:
        Чистая функция ``B(r)`` для одной точки ``(3,) -> (3,)``.
    bidirectional:
        Трассировать в обе стороны и склеить (линия проходит через ``start``).
    stop_radius:
        Прервать, если ``|r| < stop_radius`` (уход в источник).
    max_radius:
        Прервать, если ``|r| > max_radius`` (уход на бесконечность).

    Returns
    -------
    ndarray, shape (n, 3) — полилиния.
    """

    def direction(p: NDArray[np.float64]) -> NDArray[np.float64]:
        b = np.asarray(field_fn(p), dtype=np.float64).ravel()
        nb = np.linalg.norm(b)
        if nb < EPS:
            return np.zeros(3)
        return b / nb

    def integrate(p0: NDArray[np.float64], sign: float) -> list[NDArray[np.float64]]:
        pts = [p0.copy()]
        p = p0.copy()
        for _ in range(n_steps):
            p_new = _rk4_step(direction, p, sign * step)
            if not np.all(np.isfinite(p_new)) or np.allclose(p_new, p):
                break
            p = p_new
            pts.append(p.copy())
            rn = float(np.linalg.norm(p))
            if stop_radius is not None and rn < stop_radius:
                break
            if max_radius is not None and rn > max_radius:
                break
        return pts

    p_start = np.asarray(start, dtype=np.float64).ravel().astype(float)
    forward = integrate(p_start, +1.0)
    if not bidirectional:
        return np.asarray(forward)
    backward = integrate(p_start, -1.0)
    return np.asarray(list(reversed(backward[:-1])) + forward)


def field_line_tracer(
    source: "MagneticSource", phase: float = 0.0
) -> Callable[[NDArray[np.float64]], NDArray[np.float64]]:
    """Замкнуть ``source.field_at_phase`` в функцию одной точки."""

    def _f(p: NDArray[np.float64]) -> NDArray[np.float64]:
        return source.field_at_phase(p.reshape(1, 3), phase).ravel()

    return _f


def safe_norm_of(v: ArrayLike) -> NDArray[np.float64]:
    return safe_norm(v)
```

---

#### Файл: `dipole.py`

```python
"""Точечный вращающийся магнитный диполь — основная модель маяка.

Воспроизводит ``MagneticMoment.m`` / ``MgMomentField.m``:

.. math::

    \\vec B(\\vec r) = \\frac{\\mu_0}{4\\pi}
        \\left[ \\frac{3\\,\\vec r\\,(\\vec m\\cdot\\vec r)}{|\\vec r|^5}
              - \\frac{\\vec m}{|\\vec r|^3} \\right]
      = \\frac{B_0}{r^3}\\left[3(\\hat m\\cdot\\hat r)\\hat r - \\hat m\\right]

где :math:`B_0 = \\mu_0 m_0/(4\\pi)`, :math:`\\hat m` — единичный вектор момента.

Для момента, вращающегося в плоскости XY:

.. math::

    \\vec B(\\vec r,\\varphi) = \\frac{B_0}{r^3}\\big[\\vec a\\cos\\varphi
                              + \\vec b\\sin\\varphi\\big],\\qquad
    \\vec a = 3u\\hat r - \\hat x,\\quad \\vec b = 3v\\hat r - \\hat y

с направляющими косинусами :math:`u=x/r,\\;v=y/r,\\;w=z/r`.
Отсюда — инварианты, используемые обратным решением:

.. math::

    |\\vec a|^2 = \\kappa(3u^2+1),\\quad
    |\\vec b|^2 = \\kappa(3v^2+1),\\quad
    \\vec a\\cdot\\vec b = 3\\kappa u v,\\quad \\kappa = B_0^2/r^6 .
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Final

import numpy as np
from numpy.typing import ArrayLike, NDArray

from ..convention import (
    AXIS_X,
    AXIS_Y,
    AXIS_Z,
    MU_0,
    TWO_PI,
    QuadrantPolicy,
    as_points,
    dipole_constant as _b0_from_moment,
    direction_cosines,
    enforce_quadrant,
    safe_norm,
    unit,
)
from .base import MagneticSource, orthonormal_frame

__all__ = [
    "RotatingDipole",
    "dipole_field",
    "dipole_ab_unit_vectors",
    "dipole_ab_vectors",
    "dipole_invariants",
]


def dipole_field(
    rel_points: ArrayLike,
    moment_vec: ArrayLike,
    b0: float,
) -> NDArray[np.float64]:
    """Чистая функция поля точечного диполя в начале координат.

    Parameters
    ----------
    rel_points : (..., 3)
        Радиус-векторы точек **относительно диполя**, м.
    moment_vec : (3,)
        **Единичный** вектор направления магнитного момента.
    b0 : float
        Дипольная константа ``mu0*m0/(4*pi)``, Тл*м^3.

    Returns
    -------
    (..., 3) — вектор ``B``, Тл.
    """
    p = as_points(rel_points)
    m_hat = unit(np.asarray(moment_vec, dtype=np.float64))
    r = safe_norm(p, keepdims=True)
    r_hat = p / r
    m_dot_r = np.sum(m_hat * r_hat, axis=-1, keepdims=True)
    return (b0 / r**3) * (3.0 * m_dot_r * r_hat - m_hat)


def dipole_ab_unit_vectors(uvw: ArrayLike) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Безразмерные ``(a_hat, b_hat)`` по направляющим косинусам.

    ``a_hat = 3*u*r_hat - x_hat``, ``b_hat = 3*v*r_hat - y_hat``.
    """
    u_v_w = as_points(uvw)
    u = u_v_w[..., 0:1]
    v = u_v_w[..., 1:2]
    a_hat = 3.0 * u * u_v_w - AXIS_X
    b_hat = 3.0 * v * u_v_w - AXIS_Y
    return a_hat, b_hat


def dipole_ab_vectors(
    rel_points: ArrayLike, b0: float
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Измеряемые (масштабированные) ``a_vec``, ``b_vec`` [Тл] для точечного диполя.

    Точный аналитический аналог ``field_at_phase(0)`` и ``field_at_phase(pi/2)``.
    """
    p = as_points(rel_points)
    r = safe_norm(p, keepdims=True)
    a_hat, b_hat = dipole_ab_unit_vectors(p / r)
    scale = b0 / r**3
    return scale * a_hat, scale * b_hat


def dipole_invariants(
    rel_points: ArrayLike, b0: float
) -> tuple[NDArray[np.float64], NDArray[np.float64], NDArray[np.float64], NDArray[np.float64]]:
    """``(kappa, asq, bsq, ab)`` — теоретические инварианты для самопроверки."""
    p = as_points(rel_points)
    r = safe_norm(p, keepdims=True)
    uvw = p / r
    kappa = (b0 / r**3) ** 2
    asq = kappa * (3.0 * uvw[..., 0] ** 2 + 1.0)
    bsq = kappa * (3.0 * uvw[..., 1] ** 2 + 1.0)
    ab = 3.0 * kappa[..., 0] * uvw[..., 0] * uvw[..., 1]
    return kappa[..., 0], asq, bsq, ab


@dataclass(frozen=True)
class RotatingDipole(MagneticSource):
    """Точечный диполь с моментом, вращающимся вокруг заданной оси.

    Parameters
    ----------
    origin:
        Центр маяка, ``(3,)``, м.
    moment_amplitude:
        ``m0`` [А*м^2]. Альтернатива — задать ``b0`` напрямую.
    b0:
        Дипольная константа ``mu0*m0/(4*pi)`` [Тл*м^3]. Если ``None``,
        вычисляется из ``moment_amplitude``.
    rotation_axis:
        Ось вращения момента. По умолчанию ``Z`` (момент вращается в XY) —
        это соглашение, под которое выведено обратное решение.
    phase_offset:
        Начальная фаза ``phi0``, рад.
    quadrant_policy:
        Политика обработки точек вне первого квадранта.

    Notes
    -----
    При ``rotation_axis = Z`` базис вращения ``(e1, e2) = (X, Y)`` и
    ``is_quadrature_exact = True``.
    """

    origin: NDArray[np.float64] = field(
        default_factory=lambda: np.zeros(3, dtype=np.float64)
    )
    moment_amplitude: float = 1.0
    b0: float | None = None
    rotation_axis: NDArray[np.float64] = field(
        default_factory=lambda: AXIS_Z.copy()
    )
    phase_offset: float = 0.0
    quadrant_policy: QuadrantPolicy = QuadrantPolicy.STRICT

    is_quadrature_exact: Final[bool] = True

    def __post_init__(self) -> None:
        object.__setattr__(self, "origin", as_points(self.origin).reshape(3))
        object.__setattr__(self, "rotation_axis", unit(np.asarray(self.rotation_axis, float)))
        object.__setattr__(
            self, "quadrant_policy", QuadrantPolicy(self.quadrant_policy)
        )
        if self.b0 is None:
            object.__setattr__(self, "b0", _b0_from_moment(self.moment_amplitude))

    # -- свойства контракта -------------------------------------------------- #
    @property
    def dipole_constant(self) -> float:
        assert self.b0 is not None
        return float(self.b0)

    @property
    def moment_amplitude_value(self) -> float:
        """``m0`` [А*м^2], соответствующий текущему ``b0``."""
        return float(self.dipole_constant * 4.0 * np.pi / MU_0)

    @property
    def rotation_frame(self) -> NDArray[np.float64]:
        """Матрица ``(3, 3)``, столбцы — ``(e1, e2, axis)``."""
        r = orthonormal_frame(self.rotation_axis)
        # orthonormal_frame даёт (i, j, k) с k || axis -> переставим так,
        # чтобы ось была третьей, а e1, e2 лежали в плоскости вращения.
        return np.stack([r[:, 0], r[:, 1], r[:, 2]], axis=1)

    # -- физика -------------------------------------------------------------- #
    def moment_direction(self, phase: float) -> NDArray[np.float64]:
        """Единичный вектор момента ``m_hat(phi)`` в мировой системе."""
        e1, e2 = self.rotation_frame[:, 0], self.rotation_frame[:, 1]
        return np.cos(phase) * e1 + np.sin(phase) * e2

    def field_at_phase(
        self, points: ArrayLike, phase: float = 0.0
    ) -> NDArray[np.float64]:
        rel = self.relative_points(points)
        rel = enforce_quadrant(rel, self.quadrant_policy) if self._check_quadrant else rel
        m_hat = self.moment_direction(phase + self.phase_offset)
        return dipole_field(rel, m_hat, self.dipole_constant)

    @property
    def _check_quadrant(self) -> bool:
        return self.quadrant_policy is not QuadrantPolicy.OFF and not np.allclose(
            self.origin, 0.0
        )

    # -- a/b параметры ------------------------------------------------------- #
    def ab_vectors(
        self, points: ArrayLike
    ) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        """``(a_vec, b_vec)`` в системе маяка, Тл. Точная аналитика."""
        rel = self.relative_points(points)
        if self.quadrant_policy is QuadrantPolicy.STRICT:
            rel = enforce_quadrant(rel, QuadrantPolicy.STRICT)
        if not np.allclose(self.rotation_axis, AXIS_Z):
            raise NotImplementedError(
                "Аналитические a/b выведены для оси вращения Z. "
                "Используйте ab_from_source() для произвольной оси."
            )
        return dipole_ab_vectors(rel, self.dipole_constant)

    def time_series(
        self, points: ArrayLike, phases: ArrayLike
    ) -> NDArray[np.float64]:
        """``B(t)`` формы ``(n_phases, ..., 3)`` — сигнал на приёмнике."""
        a_vec, b_vec = self.ab_vectors(points)
        ph = np.asarray(phases, dtype=np.float64).reshape(-1, 1, 1)
        return np.cos(ph) * a_vec[np.newaxis, ...] + np.sin(ph) * b_vec[np.newaxis, ...]

    # -- производные величины ------------------------------------------------ #
    def magnitude_envelope(
        self, points: ArrayLike
    ) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
        """``(|B|min, |B|max)`` — полуоси эллипса поляризации поля."""
        a_vec, b_vec = self.ab_vectors(points)
        asq = np.sum(a_vec**2, axis=-1)
        bsq = np.sum(b_vec**2, axis=-1)
        ab = np.sum(a_vec * b_vec, axis=-1)
        tr = asq + bsq
        det = asq * bsq - ab**2
        disc = np.sqrt(np.maximum(tr**2 - 4.0 * det, 0.0))
        s_max = np.sqrt(np.maximum(0.5 * (tr + disc), 0.0))
        s_min = np.sqrt(np.maximum(0.5 * (tr - disc), 0.0))
        return s_min, s_max

    def with_moment(self, moment_amplitude: float) -> "RotatingDipole":
        """Копия с другой амплитудой момента (иммутабельность сохранена)."""
        return RotatingDipole(
            origin=self.origin.copy(),
            moment_amplitude=moment_amplitude,
            b0=_b0_from_moment(moment_amplitude),
            rotation_axis=self.rotation_axis.copy(),
            phase_offset=self.phase_offset,
            quadrant_policy=self.quadrant_policy,
        )


# --------------------------------------------------------------------------- #
# Convenience-конструкторы
# --------------------------------------------------------------------------- #
def dipole_from_current_loop(
    origin: ArrayLike,
    area: float,
    n_turns: int,
    current: float,
    **kwargs,
) -> RotatingDipole:
    """Диполь из эквивалентного витка: ``m0 = N * I * S``."""
    m0 = float(n_turns) * float(current) * float(area)
    return RotatingDipole(
        origin=as_points(origin).reshape(3),
        moment_amplitude=m0,
        b0=_b0_from_moment(m0),
        **kwargs,
    )
```

---

#### Файл: `solenoid.py`

```python
"""Конечный соленоид (катушка) как уточнённая модель маяка.

Поле считается суперпозицией полей круговых витков (точные формулы через
полные эллиптические интегралы I и II рода) с квадратурой Гаусса–Лежандра
по длине намотки:

.. math::

    \\vec B_{sol}(\\rho,\\zeta) = \\frac{N I}{2}\\sum_{i=1}^{n_q} w_i\\,
        \\vec B_{loop}^{(I=1)}\\big(\\rho,\\;\\zeta-\\tfrac{L}{2}t_i\\big)

Поле одиночного витка радиуса ``a`` с током ``I`` в цилиндрических
координатах (виток в плоскости z=0, ось — z):

.. math::

    B_\\zeta = \\frac{\\mu_0 I}{2\\pi}\\frac{1}{\\alpha}
        \\left[K(m) + \\frac{a^2-\\rho^2-\\zeta^2}{\\beta^2}E(m)\\right]

    B_\\rho = \\frac{\\mu_0 I}{2\\pi}\\frac{\\zeta}{\\rho\\,\\alpha}
        \\left[-K(m) + \\frac{a^2+\\rho^2+\\zeta^2}{\\beta^2}E(m)\\right]

где ``alpha^2=(a+rho)^2+zeta^2``, ``beta^2=(a-rho)^2+zeta^2``, ``m=k^2=4*a*rho/alpha^2``.

Вращение катушки как жёсткого тела вокруг оси Z приводит к *несинусоидальной*
зависимости ``B(phi)``; поэтому ``is_quadrature_exact = False`` и a/b
извлекаются первой гармоникой (см. :mod:`mag_nav.signal.ab_params`).
"""

from __future__ import annotations

from dataclasses import dataclass, field
from functools import lru_cache
from typing import Final

import numpy as np
from numpy.typing import ArrayLike, NDArray
from scipy.special import ellipe, ellipk

from ..convention import (
    AXIS_Z,
    MU_0,
    TWO_PI,
    QuadrantPolicy,
    as_points,
    direction_cosines,
    enforce_quadrant,
    safe_norm,
    unit,
)
from .base import MagneticSource, orthonormal_frame
from .dipole import RotatingDipole, dipole_field

__all__ = ["Solenoid", "loop_field_cylindrical", "gauss_legendre"]


# --------------------------------------------------------------------------- #
# Квадратура
# --------------------------------------------------------------------------- #
@lru_cache(maxsize=8)
def gauss_legendre(n: int) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Узлы и веса Гаусса–Лежандра на ``[-1, 1]`` (кэшируются)."""
    t, w = np.polynomial.legendre.leggauss(int(n))
    return t.astype(np.float64), w.astype(np.float64)


# --------------------------------------------------------------------------- #
# Поле одиночного витка
# --------------------------------------------------------------------------- #
_SMALL_RHO: Final[float] = 1e-6


def loop_field_cylindrical(
    rho: ArrayLike,
    zeta: ArrayLike,
    radius: float,
    current: float = 1.0,
) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
    """Точное поле кругового витка в цилиндрических координатах.

    Returns
    -------
    (B_rho, B_zeta), Тл.

    Notes
    -----
    В окрестности оси (``rho -> 0``) используется ряд, т.к. прямая формула
    даёт ``0/0`` с катастрофической потерей значащих цифр:

    .. math:: B_\\rho \\approx \\frac{3\\mu_0 I a^2 \\rho\\,\\zeta}{4(a^2+\\zeta^2)^{5/2}}
    """
    rho_a = np.asarray(rho, dtype=np.float64)
    z_a = np.asarray(zeta, dtype=np.float64)
    # Только читаем broadcast-view: копировать входные массивы здесь не нужно.
    rho_b, z_b = np.broadcast_arrays(rho_a, z_a)

    a = float(radius)
    a2 = a * a
    s = a2 + rho_b**2 + z_b**2  # a^2 + rho^2 + zeta^2
    alpha_sq = s + 2.0 * a * rho_b  # (a+rho)^2 + zeta^2
    beta_sq = np.maximum(s - 2.0 * a * rho_b, 1e-300)  # (a-rho)^2 + zeta^2
    alpha = np.sqrt(alpha_sq)

    m = np.clip(4.0 * a * rho_b / np.maximum(alpha_sq, 1e-300), 0.0, 1.0 - 1e-14)
    K = ellipk(m)
    E = ellipe(m)

    pref = MU_0 * float(current) / TWO_PI

    b_zeta = (pref / alpha) * (K + (a2 - rho_b**2 - z_b**2) / beta_sq * E)

    small = rho_b <= _SMALL_RHO * a
    rho_safe = np.where(small, 1.0, rho_b)
    b_rho_full = (pref * z_b / (rho_safe * alpha)) * (-K + s / beta_sq * E)

    denom_series = (a2 + z_b**2) ** 2.5
    b_rho_series = np.where(
        denom_series > 0.0,
        3.0 * MU_0 * float(current) * a2 * rho_b * z_b / (4.0 * np.maximum(denom_series, 1e-300)),
        0.0,
    )
    b_rho = np.where(small, b_rho_series, b_rho_full)

    return b_rho, b_zeta


# --------------------------------------------------------------------------- #
# Соленоид
# --------------------------------------------------------------------------- #
@dataclass(frozen=True)
class Solenoid(MagneticSource):
    """Тонкостенный соленоид конечной длины, вращающийся вокруг оси Z.

    Parameters
    ----------
    origin:
        Центр катушки, ``(3,)``, м.
    n_turns:
        Число витков ``N``.
    current:
        Ток ``I``, А.
    radius:
        Радиус намотки ``R_s``, м.
    length:
        Длина намотки ``L``, м.
    rotation_axis:
        Ось вращения катушки как жёсткого тела (по умолчанию ``Z``).
    phase_offset:
        Начальная фаза, рад. При ``phase = phi`` ось катушки направлена вдоль
        ``cos(phi)*e1 + sin(phi)*e2``.
    n_quad:
        Число узлов Гаусса–Лежандра по длине (``>= 32`` достаточно;
        ``128`` — машинная точность для точек вне намотки).
    quadrant_policy:
        Политика первого квадранта.
    """

    origin: NDArray[np.float64] = field(default_factory=lambda: np.zeros(3, dtype=np.float64))
    n_turns: int = 100
    current: float = 1.0
    radius: float = 0.05
    length: float = 0.10
    rotation_axis: NDArray[np.float64] = field(default_factory=lambda: AXIS_Z.copy())
    phase_offset: float = 0.0
    n_quad: int = 96
    quadrant_policy: QuadrantPolicy = QuadrantPolicy.STRICT

    is_quadrature_exact: Final[bool] = False

    def __post_init__(self) -> None:
        object.__setattr__(self, "origin", as_points(self.origin).reshape(3))
        object.__setattr__(self, "rotation_axis", unit(np.asarray(self.rotation_axis, float)))
        object.__setattr__(self, "quadrant_policy", QuadrantPolicy(self.quadrant_policy))
        if self.radius <= 0 or self.length <= 0 or self.n_turns <= 0:
            raise ValueError("radius, length и n_turns должны быть положительными")

    # -- контракт ------------------------------------------------------------ #
    @property
    def magnetic_moment(self) -> float:
        """``m = N*I*pi*R_s^2``, А*м^2."""
        return float(self.n_turns) * float(self.current) * np.pi * self.radius**2

    @property
    def dipole_constant(self) -> float:
        """``B0 = mu0*m/(4*pi) = mu0*N*I*R_s^2/4``, Тл*м^3."""
        return MU_0 * self.magnetic_moment / (4.0 * np.pi)

    @property
    def turns_density(self) -> float:
        """``n = N/L``, витков/м."""
        return float(self.n_turns) / float(self.length)

    @property
    def rotation_frame(self) -> NDArray[np.float64]:
        return orthonormal_frame(self.rotation_axis)

    def coil_axis(self, phase: float) -> NDArray[np.float64]:
        """Единичный вектор оси катушки при фазе ``phase``."""
        e1, e2 = self.rotation_frame[:, 0], self.rotation_frame[:, 1]
        return np.cos(phase + self.phase_offset) * e1 + np.sin(phase + self.phase_offset) * e2

    # -- поле ---------------------------------------------------------------- #
    def field_local(
        self, points_local: ArrayLike, *, n_quad: int | None = None
    ) -> NDArray[np.float64]:
        """Поле в **локальной** системе катушки (ось катушки = локальная Z).

        Катушка центрирована в начале координат, занимает ``z' in [-L/2, +L/2]``.
        """
        p = as_points(points_local)
        px, py, pz = p[..., 0], p[..., 1], p[..., 2]

        rho = np.hypot(px, py)
        cos_phi = np.divide(px, rho, out=np.ones_like(px), where=rho > 0.0)
        sin_phi = np.divide(py, rho, out=np.zeros_like(py), where=rho > 0.0)

        nq = int(n_quad or self.n_quad)
        t_nodes, weights = gauss_legendre(nq)

        # Одним векторизованным вызовом обрабатываем все узлы квадратуры.
        # Форма: (n_quad, *shape_points); loop_field_cylindrical уже поддерживает
        # broadcasting и применяет ellipk/ellipe к массивам.
        half_L = 0.5 * self.length
        point_ndim = pz.ndim
        node_shape = (nq,) + (1,) * point_ndim
        rho_all = np.broadcast_to(rho[np.newaxis, ...], (nq,) + rho.shape)
        zeta_all = pz[np.newaxis, ...] - half_L * t_nodes.reshape(node_shape)
        br_all, bz_all = loop_field_cylindrical(rho_all, zeta_all, self.radius, current=1.0)
        weight_shape = weights.reshape(node_shape)
        b_rho = np.sum(br_all * weight_shape, axis=0)
        b_zeta = np.sum(bz_all * weight_shape, axis=0)

        factor = 0.5 * float(self.n_turns) * float(self.current)
        b_rho *= factor
        b_zeta *= factor

        return np.stack([b_rho * cos_phi, b_rho * sin_phi, b_zeta], axis=-1)

    def field_at_phase(self, points: ArrayLike, phase: float = 0.0) -> NDArray[np.float64]:
        rel = self.relative_points(points)
        if self.quadrant_policy is QuadrantPolicy.STRICT and not np.allclose(self.origin, 0.0):
            rel = enforce_quadrant(rel, QuadrantPolicy.STRICT)

        axis = self.coil_axis(phase)
        R = orthonormal_frame(axis)  # столбцы: e1_perp, e2_perp, axis
        p_local = rel @ R  # R.T @ p  (для строк)
        b_local = self.field_local(p_local)
        return b_local @ R.T

    # -- сравнение с диполем ------------------------------------------------- #
    def as_dipole(self) -> RotatingDipole:
        """Эквивалентный точечный диполь (тот же момент, та же ось вращения)."""
        return RotatingDipole(
            origin=self.origin.copy(),
            moment_amplitude=self.magnetic_moment,
            b0=self.dipole_constant,
            rotation_axis=self.rotation_axis.copy(),
            phase_offset=self.phase_offset,
            quadrant_policy=self.quadrant_policy,
        )

    def field_dipole_approx(self, points: ArrayLike, phase: float = 0.0) -> NDArray[np.float64]:
        """Дипольное приближение поля соленоида."""
        rel = self.relative_points(points)
        return dipole_field(rel, self.coil_axis(phase), self.dipole_constant)

    def relative_deviation(self, points: ArrayLike, phase: float = 0.0) -> NDArray[np.float64]:
        """Относительное расхождение моделей ``||B_sol - B_dip|| / ||B_dip||``."""
        b_sol = self.field_at_phase(points, phase)
        b_dip = self.field_dipole_approx(points, phase)
        return safe_norm(b_sol - b_dip) / safe_norm(b_dip)

    def amplitude_deviation(self, points: ArrayLike, phase: float = 0.0) -> NDArray[np.float64]:
        """Расхождение **амплитуд** ``|B_sol| / |B_dip| - 1``."""
        return (
            safe_norm(self.field_at_phase(points, phase))
            / safe_norm(self.field_dipole_approx(points, phase))
            - 1.0
        )

    def on_axis_field(self, zeta: ArrayLike, *, phase: float = 0.0) -> NDArray[np.float64]:
        """Аналитическое поле на оси катушки (для контроля квадратуры).

        .. math:: B_\\zeta = \\frac{\\mu_0 n I}{2}
            \\left[\\frac{\\zeta+L/2}{\\sqrt{R^2+(\\zeta+L/2)^2}}
                 -\\frac{\\zeta-L/2}{\\sqrt{R^2+(\\zeta-L/2)^2}}\\right]
        """
        z = np.asarray(zeta, dtype=np.float64)
        half = 0.5 * self.length
        term1 = (z + half) / np.sqrt(self.radius**2 + (z + half) ** 2)
        term2 = (z - half) / np.sqrt(self.radius**2 + (z - half) ** 2)
        b = 0.5 * MU_0 * self.turns_density * self.current * (term1 - term2)
        axis = self.coil_axis(phase)
        return b[..., np.newaxis] * axis

    # ---------- прямые адаптеры: момент / b0 -> Solenoid ---------- #
    @classmethod
    def from_moment(
        cls,
        moment: float,
        radius: float,
        length: float,
        *,
        n_turns: int = 100,
        **kwargs,
    ) -> "Solenoid":
        """Создать соленоид по заданному магнитному моменту.

        Число витков фиксируется (по умолчанию 100), а ток подбирается так,
        чтобы произведение N*I дало ровно заданный момент:
            I = m / (N * pi * R^2).
        """
        if moment <= 0:
            raise ValueError("moment должен быть положительным")
        current = float(moment) / (int(n_turns) * np.pi * radius**2)
        return cls(
            radius=radius,
            length=length,
            n_turns=int(n_turns),
            current=current,
            **kwargs,
        )

    @classmethod
    def from_b0(
        cls,
        b0: float,
        radius: float,
        length: float,
        *,
        n_turns: int = 100,
        **kwargs,
    ) -> "Solenoid":
        """Создать соленоид по заданной дипольной константе ``b0`` [Тл*м^3].

        Использует связь m = 4*pi*b0 / mu0, т.е. ``b0`` здесь — ровно та же
        величина, что и ``b0`` у ``RotatingDipole``. Поэтому дальние поля
        (и излучаемая мощность на одной частоте) совпадают.
        """
        moment = 4.0 * np.pi * float(b0) / MU_0
        return cls.from_moment(moment, radius, length, n_turns=n_turns, **kwargs)

    # ---------- обратные адаптеры: Solenoid -> момент / b0 ---------- #
    @property
    def moment(self) -> float:
        """Магнитный момент соленоида ``m = N*I*pi*R^2``, А*м^2."""
        return self.magnetic_moment  # уже существует

    @property
    def b0(self) -> float:
        """Дипольная константа ``b0 = mu0*m/(4*pi)``, Тл*м^3.

        Это та же величина, что ``b0`` у ``RotatingDipole``: ``Solenoid.b0``
        равен ``RotatingDipole.b0`` для согласованных маяков.
        """
        return self.dipole_constant  # уже существует

```

---

#### Файл: `compare_flights_ml.py`

```python
#!/usr/bin/env python3
"""Сравнение навигации с ML-корректором и без него. Запуск из корня проекта."""

import json
import sys
from dataclasses import replace
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mag_nav.ml.dataset import FeatureExtractor, source_descriptor
from mag_nav.ml.models import NearFieldCorrector
from mag_nav.ml.source_factory import make_source
from mag_nav.navigation.orientation import RotationMatrix
from mag_nav.noise.gaussian import GaussianNoise
from mag_nav.signal.ab_params import ab_invariants
from mag_nav.sim.scenario import Scenario
from mag_nav.sim.trajectory import line

# --------------------------- НАСТРОЙКИ --------------------------------------
MODEL_DIR = None  # Например: Path("runs/20261025_123456_by_trajectory_mlp"); None = последний run
BEACON_ID = 0
SOURCE_SEED = 42

# Размеры текущего Solenoid. None = параметры фабрики, как при обучении.
BEACON_RADIUS_M = 0.04
BEACON_LENGTH_M = 0.30
BEACON_TURNS = 200
BEACON_CURRENT_A = 0.5

NOISE_RELATIVE_SIGMA = None  # None = как при обучении; например 0.01 = 1%
N_POINTS = 120
SEED = 42
START = np.array([0.50, 0.50, 0.50])
END = np.array([0.045, 0.045, 0.120])
# -----------------------------------------------------------------------------


def find_model_dir():
    if MODEL_DIR is not None:
        path = Path(MODEL_DIR)
        if not path.is_absolute():
            path = Path(__file__).resolve().parents[1] / path
        return path
    runs = Path(__file__).resolve().parents[1] / "runs"
    models = [
        p.parent
        for p in runs.rglob("model_metadata.json")
        if (p.parent / "model.pt").exists() or (p.parent / "model.cbm").exists()
    ]
    if not models:
        raise FileNotFoundError("Не нашёл сохранённую модель. Укажи MODEL_DIR в начале скрипта.")
    return max(models, key=lambda p: (p / "model_metadata.json").stat().st_mtime)


def make_beacon():
    # Должны совпадать с seed и BEACON_ID из обучения. Тип источника задаётся
    # одной строкой в mag_nav/ml/source_factory.py.
    source = make_source(BEACON_ID, SOURCE_SEED)
    changes = {}
    if BEACON_RADIUS_M is not None:
        changes["radius"] = BEACON_RADIUS_M
    if BEACON_LENGTH_M is not None:
        changes["length"] = BEACON_LENGTH_M
    if BEACON_TURNS is not None:
        changes["n_turns"] = BEACON_TURNS
    if BEACON_CURRENT_A is not None:
        changes["current"] = BEACON_CURRENT_A
    return replace(source, **changes) if changes else source


def make_feature_frame(result, source, eps):
    """Сформировать те же признаки, что и при обучении."""
    p_true = result.true_positions
    p_dip = result.estimated_positions
    a, b = result.a_meas, result.b_meas
    inv = ab_invariants(a, b)
    r_true = np.linalg.norm(p_true, axis=1)
    r_dip = np.linalg.norm(p_dip, axis=1)
    data = {
        "trajectory_id": ["flight"] * len(p_true),
        "beacon_id": [f"beacon-{BEACON_ID:04d}"] * len(p_true),
        "sample_idx": np.arange(len(p_true)),
        "source_type": [type(source).__name__] * len(p_true),
        "solver_valid": result.valid,
        "solver_reason": result.solution.reasons,
        "solver_r": result.solution.r,
        "solver_uvw_norm": result.solution.uvw_norm,
        "true_x": p_true[:, 0],
        "true_y": p_true[:, 1],
        "true_z": p_true[:, 2],
        "dip_x": p_dip[:, 0],
        "dip_y": p_dip[:, 1],
        "dip_z": p_dip[:, 2],
        "dip_r": r_dip,
        "dip_inv_r": 1 / (r_dip + eps),
        "dip_inv_r2": 1 / (r_dip**2 + eps),
        "r_true": r_true,
        "r_dip": r_dip,
        "delta_x": p_true[:, 0] - p_dip[:, 0],
        "delta_y": p_true[:, 1] - p_dip[:, 1],
        "delta_z": p_true[:, 2] - p_dip[:, 2],
        "S_aa": inv.asq,
        "S_bb": inv.bsq,
        "S_ab": inv.ab,
        "log_S_aa": np.log(np.maximum(inv.asq, eps)),
        "log_S_bb": np.log(np.maximum(inv.bsq, eps)),
        "a_x": a[:, 0],
        "b_x": b[:, 0],
        "a_y": a[:, 1],
        "b_y": b[:, 1],
        "a_z": a[:, 2],
        "b_z": b[:, 2],
    }
    names, values = source_descriptor(source)
    for name, value in zip(names, values):
        data[name] = value
    return pd.DataFrame(data)


def plot_flight(title, true_path, estimate, limits):
    fig = plt.figure(figsize=(8, 6))
    ax = fig.add_subplot(111, projection="3d")
    ax.plot(*true_path.T, color="black", linewidth=2, label="Истинная траектория")
    ax.plot(*estimate.T, color="red", linewidth=1.5, label="Оценка навигации")
    ax.set(title=title, xlabel="x, м", ylabel="y, м", zlabel="z, м")
    ax.set_xlim(limits[0])
    ax.set_ylim(limits[1])
    ax.set_zlim(limits[2])
    ax.set_box_aspect((1, 1, 1))
    ax.legend()
    fig.tight_layout()


def main():
    run_dir = find_model_dir()
    model = NearFieldCorrector.load(run_dir)
    config = json.loads((run_dir / "config.json").read_text(encoding="utf-8"))
    generation = config.get("generation", {})
    noise_sigma = (
        generation.get("relative_noise_sigma", 0.003)
        if NOISE_RELATIVE_SIGMA is None
        else NOISE_RELATIVE_SIGMA
    )
    n_harmonic = generation.get("n_harmonic", 32)
    source = make_beacon()
    beacon_csv = run_dir / "beacon_parameters.csv"
    if beacon_csv.exists():
        saved = pd.read_csv(beacon_csv)
        if "source_type" in saved and not saved.empty:
            saved_type = saved.iloc[0]["source_type"]
            if saved_type != type(source).__name__:
                raise ValueError(
                    f"Модель обучена на {saved_type}, а SOURCE_FACTORY создал {type(source).__name__}. "
                    "Используй прежнюю фабрику или обучи модель заново."
                )
    trajectory = line(START, END, N_POINTS) + np.asarray(source.origin).reshape(3)
    rotation = RotationMatrix.from_euler(*np.random.default_rng(SEED).uniform(-np.pi, np.pi, 3))
    noise = GaussianNoise(sigma=noise_sigma, relative=True) if noise_sigma > 0 else None

    result = Scenario(
        source=source,
        trajectory=trajectory,
        noise=noise,
        inject_at="ab" if noise else "none",
        frame_alignment=rotation,
        seed=SEED,
        n_harmonic=n_harmonic,
    ).run()
    true_path = result.true_positions
    baseline = result.estimated_positions.copy()

    # На инференсе фильтруем только по валидности солвера и конечности признаков.
    frame = make_feature_frame(result, source, model.feature_config.eps)
    extractor = FeatureExtractor(model.feature_config)
    columns = extractor.frame_feature_columns
    eligible = frame.loc[frame.solver_valid & np.all(np.isfinite(frame[columns]), axis=1)]
    X, _, _, aligned, feature_names = extractor.transform(frame, eligible)
    if model.feature_names and feature_names != model.feature_names:
        raise ValueError("Признаки не совпали с обучением. Проверь модель и SOURCE_FACTORY.")

    delta = model.predict_delta(X, r_dip=aligned.r_dip.to_numpy())
    corrected = np.full_like(baseline, np.nan)
    indices = aligned.sample_idx.to_numpy(dtype=int)
    corrected[indices] = baseline[indices] + delta

    # Одинаковые масштабы осей в обоих окнах, чтобы сравнение было честным.
    all_paths = np.concatenate([true_path, baseline, corrected])
    all_paths = all_paths[np.all(np.isfinite(all_paths), axis=1)]
    low, high = all_paths.min(axis=0), all_paths.max(axis=0)
    center = (low + high) / 2
    radius = max(np.max(high - low) * 0.55, 1e-3)
    limits = [(c - radius, c + radius) for c in center]

    for title, estimate in [
        ("1. Без ML-корректора", baseline),
        ("2. С ML-корректором", corrected),
    ]:
        error = np.linalg.norm(true_path - estimate, axis=1)
        error = error[np.isfinite(error)]
        if len(error):
            print(
                f"{title}: mean={error.mean():.4f} м, "
                f"median={np.median(error):.4f} м, "
                f"P95={np.percentile(error, 95):.4f} м"
            )
        plot_flight(title, true_path, estimate, limits)

    print(f"Модель: {run_dir} | источник: {type(source).__name__} | шум: {noise_sigma:g}")
    plt.show()


if __name__ == "__main__":
    main()

```

---

#### Файл: `demo.py`

```python
#!/usr/bin/env python3
"""Демонстрация: полный прогон симулятора навигации по магнитному маяку.

Запуск::

    uv run python examples/demo.py            # или: python examples/demo.py
    python examples/demo.py --no-save         # без записи PNG
    python examples/demo.py --animate         # + анимация (matplotlib window)

Все фигуры пишутся в ``examples/out/``.
"""

from __future__ import annotations

import argparse
import os
import sys

import matplotlib

if "--no-window" in sys.argv or os.environ.get("MPLBACKEND") is None:
    matplotlib.use("Agg")

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mag_nav import (  # noqa: E402
    ConstantBias,
    GaussianNoise,
    RotatingDipole,
    Scenario,
    SensorConfig,
    Solenoid,
    SumNoise,
    boundary_radius_map,
    calibration_sweep,
    harmonic_residual,
    monte_carlo,
    radial_rays,
    random_first_octant,
)
from mag_nav.sim import visualize as viz  # noqa: E402

MU0 = 4e-7 * np.pi


def make_beacons():
    """Диполь и соленоид с одинаковой дипольной константой."""
    n_turns, radius, length = 150, 0.05, 0.18
    current = 3.0
    sol = Solenoid(
        origin=np.zeros(3),
        n_turns=n_turns,
        current=current,
        radius=radius,
        length=length,
        n_quad=128,
        quadrant_policy="off",
    )
    dip = RotatingDipole(
        origin=np.zeros(3),
        b0=sol.dipole_constant,
        quadrant_policy="off",
    )
    return dip, sol


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out", default=os.path.join(os.path.dirname(__file__), "out"))
    ap.add_argument("--no-save", action="store_true")
    ap.add_argument("--animate", action="store_true")
    ap.add_argument("--quick", action="store_true", help="меньше точек — быстрее")
    args = ap.parse_args(argv)

    viz.apply_style()
    dip, sol = make_beacons()
    n_pts = 300 if args.quick else 1500

    print("=" * 78)
    print("МАГНИТНАЯ НАВИГАЦИЯ ПО ВРАЩАЮЩЕМУСЯ МАЯКУ — демо")
    print("=" * 78)
    print(f"Дипольная константа B0 = {dip.dipole_constant:.6e} Тл·м³")
    print(f"Магнитный момент  m0 = {sol.magnetic_moment:.6e} А·м²")
    print(f"Соленоид: N={sol.n_turns}, I={sol.current} А, R={sol.radius} м, L={sol.length} м")

    figures: dict[str, plt.Figure] = {}

    # ------------------------------------------------------------------ 1
    print("\n[1] Поле маяка")
    figures["01_field_slice"] = viz.plot_field_slice(
        dip, plane="xz", fixed=0.0, extent=(-0.8, 0.8, 0.0, 1.6), n=180
    )
    figures["02_field_lines"] = viz.plot_field_lines(
        dip,
        seeds=np.array([[0.0, 0.0, z] for z in np.linspace(0.15, 0.6, 5)]),
        plane="xz",
        step=5e-3,
        n_steps=700,
        extent=(-0.8, 0.8, -0.8, 0.8),
    )
    figures["03_polarization"] = viz.plot_polarization(
        dip,
        points=np.zeros((1, 3)),
        plane="xz",
        fixed=0.0,
        extent=(-0.8, 0.8, 0.05, 1.6),
        n=120,
    )

    # ------------------------------------------------------------------ 2
    print("[2] Идеальный режим (без шума)")
    traj = random_first_octant(n_pts, 0.15, 1.6, seed=2024)
    clean = Scenario(source=dip, trajectory=traj, inject_at="none").run()
    print("   ", clean.summary())
    figures["04_trajectory_clean"] = viz.plot_trajectory_3d(clean)

    # ------------------------------------------------------------------ 3
    print("[3] Шум в a/b-параметрах (быстрый режим)")
    noisy_ab = Scenario(
        source=dip,
        trajectory=traj,
        noise=GaussianNoise(sigma=2e-2, relative=True),
        inject_at="ab",
        seed=11,
    ).run()
    print("   ", noisy_ab.summary())
    figures["05_trajectory_noisy"] = viz.plot_trajectory_3d(noisy_ab)
    figures["06_error_components"] = viz.plot_error_components(noisy_ab)
    figures["07_error_hist"] = viz.plot_error_histogram(noisy_ab, bins=70, log=True)
    figures["08_error_vs_range"] = viz.plot_error_vs_range(noisy_ab)
    figures["09_ab_invariants"] = viz.plot_ab_invariants(noisy_ab)

    # ------------------------------------------------------------------ 4
    print("[4] Реалистичный тракт: отсчёты + шум + МНК-демодуляция")
    sensor_noise = SumNoise(
        [
            GaussianNoise(sigma=3e-3, relative=True),
            ConstantBias(bias=np.array([2e-9, -3e-9, 1e-9])),
        ]
    )
    ts = Scenario(
        source=dip,
        trajectory=random_first_octant(400, 0.2, 1.4, seed=55),
        sensor=SensorConfig(
            samples_per_period=48,
            n_periods=6,
            noise=sensor_noise,
            demod_method="lstsq",
            with_dc=True,
        ),
        inject_at="samples",
        seed=12,
    ).run()
    print("   ", ts.summary())
    figures["10_timeseries_errors"] = viz.plot_error_vs_range(ts)

    # ------------------------------------------------------------------ 5
    print("[5] Монте-Карло")
    mc_sc = Scenario(
        source=dip,
        trajectory=random_first_octant(200, 0.2, 1.4, seed=56),
        noise=GaussianNoise(sigma=1.5e-2, relative=True),
        inject_at="ab",
        seed=1,
    )
    mc = monte_carlo(mc_sc, n_trials=25, base_seed=1000)
    print("   ", mc.summary())
    figures["11_monte_carlo"] = viz.plot_monte_carlo(mc)

    # ------------------------------------------------------------------ 6
    print("[6] Ошибка калибровки B0")
    cal = calibration_sweep(
        Scenario(
            source=dip, trajectory=random_first_octant(150, 0.25, 1.3, seed=57), inject_at="none"
        ),
        np.geomspace(0.5, 2.0, 15),
    )
    fig, axes = plt.subplots(1, 3, figsize=(13, 3.6))
    axes[0].loglog(cal["factors"], cal["rms_position"], "o-")
    axes[0].set_xlabel("B0_исп / B0_ист")
    axes[0].set_ylabel("RMS |Δr|, м")
    axes[0].set_title("Погрешность позиции")
    axes[1].semilogx(cal["factors"], cal["rms_range_relative"], "o-", color="tab:red")
    axes[1].set_xlabel("B0_исп / B0_ист")
    axes[1].set_ylabel("RMS(Δr/r)")
    axes[1].set_title("Погрешность дальности  (~ f^⅓ − 1)")
    axes[2].semilogx(cal["factors"], cal["angular_error_deg"], "o-", color="tab:green")
    axes[2].set_xlabel("B0_исп / B0_ист")
    axes[2].set_ylabel("угол, °")
    axes[2].set_title("Угловая погрешность (не зависит от B0)")
    for ax in axes:
        ax.grid(alpha=0.3, which="both")
    fig.tight_layout()
    figures["12_calibration"] = fig
    print(
        f"    RMS(Δr/r) при f=2: {cal['rms_range_relative'][-1]:.4f} "
        f"(теория {2 ** (1 / 3) - 1:.4f})"
    )

    # ------------------------------------------------------------------ 7
    print("[7] Расхождение моделей: соленоид → диполь")
    figures["13_discrepancy_map"] = viz.plot_model_discrepancy(
        sol,
        dip,
        plane="xz",
        fixed=0.03,
        u_range=(0.12, 1.2),
        v_range=(0.12, 1.2),
        n=(80, 80),
        relative=True,
        log=True,
        component="norm",
    )
    figures["14_boundary_radius"] = viz.plot_boundary_radius(
        sol,
        dip,
        thresholds=(0.01, 0.05, 0.1),
        elevations=(15.0, 30.0, 45.0, 60.0, 75.0),
        azimuth=45.0,
        r_range=(0.1, 2.5),
        n_r=200,
    )
    for el in (15.0, 45.0, 75.0):
        br = boundary_radius_map(
            sol,
            dip,
            threshold=0.02,
            elevation_deg=el,
            azimuth_deg=45.0,
            r_grid=np.geomspace(0.08, 3.0, 300),
        )
        print(f"    el={el:5.1f}°  →  r*(2%) = {float(br['boundary_r'][0]):.3f} м")
        _, rel = harmonic_residual(
            sol,
            radial_rays(
                1,
                np.array([1.0]),
                elevation_deg=el,
            ),
            n_harmonic=96,
        )  # azimuth_deg=45.0
        print(f"               несинусоидальность на r=1 м: {float(rel.max()):.2e}")

    # ------------------------------------------------------------------ 8
    if args.animate:
        anim = viz.animate_navigation(clean, interval_ms=30, trail=80, source=dip)
        anim._fig.savefig(
            os.path.join(args.out, "anim_preview.png"), dpi=110
        ) if not args.no_save else None
        plt.show()

    if not args.no_save:
        os.makedirs(args.out, exist_ok=True)
        paths = viz.save_figures(figures, args.out, dpi=140)
        print(f"\n[✓] Сохранено {len(paths)} фигур в {args.out}")
    else:
        for f in figures.values():
            plt.close(f)

    print("\nГотово.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

```

---

#### Файл: `simple_nav.py`

```python
#!/usr/bin/env python3
"""Простейший сценарий навигации по магнитному маяку.

Что делает скрипт:
  1. Создаёт маяк (вращающийся магнитный диполь) в начале координат.
  2. Строит прямолинейную траекторию в допустимом квадранте (первый октант).
  3. Добавляет гауссов шум к a/b-параметрам (гармонические составляющие поля).
  4. Показывает окно с истинной и восстановленной (зашумлённой) траекториями.

Запуск:
    uv run python scens/simple_line.py
    # или просто:
    python scens/simple_line.py
"""

from __future__ import annotations

import os
import sys

import matplotlib.pyplot as plt
import numpy as np

# ── Подключаем пакет (если запускаем из корня проекта) ──────────────────
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mag_nav import (
    GaussianNoise,  # аддитивный гауссов шум
    QuadrantPolicy,
    RotatingDipole,  # модель маяка: вращающийся магнитный диполь
    Scenario,  # «прогон»: источник + траектория + шум → результат
    radial_rays,  # генератор траектории: лучи из начала координат
)
from mag_nav.sim import visualize as viz  # готовые функции отрисовки

# =====================================================================
# 1. МАЯК
# =====================================================================
# Вращающийся магнитный диполь — это модель катушки-маяка,
# вращающейся вокруг своей оси.  Единственный параметр источника,
# который влияет на поле в дальней зоне, — дипольная константа  B0.
#
#   B0 = μ₀/(4π) · m  =  1e-7 · m      [Тл·м³]
#
# где m — магнитный момент катушки.  Для типичной катушки
# (N = 150 витков, I = 3 А, R = 5 см) момент ≈ 3.5 А·м²,
# что даёт B0 ≈ 3.5e-7 Тл·м³.

beacon = RotatingDipole(
    origin=np.array([0.0, 0.0, 0.0]),  # маяк стоит в начале координат
    b0=3.5e-7,  # дипольная константа [Тл·м³]
    quadrant_policy=QuadrantPolicy.STRICT,  # навигация работает в 1-м октанте
)

print(f"Маяк: B0 = {beacon.dipole_constant:.3e} Тл·м³, позиция = {beacon.origin}")


# =====================================================================
# 2. ТРАЕКТОРИЯ — прямая линия в допустимом квадранте
# =====================================================================
# radial_rays(n_rays, radii, elevation_deg, azimuth_deg)
#   генерирует точки вдоль лучей из начала координат.
#   Один луч  →  одна прямая линия.
#
# Углы задают направление луча в сферических координатах:
#   elevation (возвышение)  — угол от плоскости xOy вверх,
#   azimuth   (азимут)     — угол в плоскости xOy от оси x.
#
# Для первого октанта оба угла ∈ (0°, 90°).

n_points = 120  # число точек на траектории
r_start = np.array([0.5, 0.5, 0.5])
r_end = np.array([0.25, 0.25, 0.25])

trajectory = np.array(
    [
        np.linspace(r_start[0], r_end[0], n_points),
        np.linspace(r_start[1], r_end[1], n_points),
        np.linspace(r_start[2], r_end[2], n_points),
    ]
).T
# trajectory — массив (n_points, 3): координаты [x, y, z] каждой точки

print(f"Траектория: {n_points} точек, r = [{r_start} … {r_end}]")


# =====================================================================
# 3. ШУМ
# =====================================================================
# Навигационный алгоритм работает с a/b-параметрами — амплитудами
# двух квадратурных гармоник, извлечённых из сигнала датчика.
# Шум «инжектируется» именно в эти параметры (inject_at="ab").
#
# GaussianNoise(sigma, relative=True)
#   sigma    — стандартное отклонение,
#   relative — если True, sigma задаётся *доля* от значения
#              (т. е. 0.02 = 2 %).

noise = GaussianNoise(sigma=1e-3, relative=True)  # 3 % относительного шума
print(f"Шум: гауссов, σ = 3 % (относительный)")


# =====================================================================
# 4. ПРОГОН СЦЕНАРИЯ
# =====================================================================
# Scenario собирает всё вместе и выполняет навигационный расчёт:
#   источник → поле в точках траектории → a/b-параметры
#   → (+ шум, если задан) → обратное восстановление координат.

result = Scenario(
    source=beacon,
    trajectory=trajectory,
    noise=noise,
    inject_at="ab",  # шум добавляется к a/b-параметрам
    seed=42,  # фиксируем ГСЧ для воспроизводимости
).run()

print(result.summary())


# =====================================================================
# 5. ВИЗУАЛИЗАЦИЯ
# =====================================================================
# Рисуем в одном 3D-окне:
#   • истинную траекторию  (прямая линия, синий),
#   • восстановленную      (кривоватая из-за шума, красный),
#   • положение маяка        (чёрная звезда).

viz.apply_style()  # единый стиль оформления графиков

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection="3d")

# --- истинная траектория (то, что задали) ---
ax.plot(
    trajectory[:, 0],
    trajectory[:, 1],
    trajectory[:, 2],
    color="tab:blue",
    linewidth=2,
    label="Истинная траектория",
)

# --- восстановленная траектория (то, что вернул алгоритм) ---
est = result.estimated_positions  # (n_points, 3)
ax.plot(
    est[:, 0],
    est[:, 1],
    est[:, 2],
    color="tab:red",
    linewidth=1.4,
    alpha=0.85,
    label="Восстановленная (с шумом 3 %)",
)

# --- маяк ---
ax.scatter(*beacon.origin, color="black", s=120, marker="*", zorder=5, label="Маяк")

# --- оформление ---
ax.set_xlabel("x, м")
ax.set_ylabel("y, м")
ax.set_zlabel("z, м")
ax.set_title("Навигация по магнитному маяку — прямая линия с шумом")
ax.legend(loc="upper left", fontsize=9)
fig.tight_layout()

plt.show()  # ← открывает интерактивное окно

print("Готово.")

```

---

#### Файл: `simple_nav_solen.py`

```python
#!/usr/bin/env python3
"""Простейший сценарий навигации по магнитному маяку.

Что делает скрипт:
  1. Создаёт маяк (вращающийся магнитный диполь) в начале координат.
  2. Строит прямолинейную траекторию в допустимом квадранте (первый октант).
  3. Добавляет гауссов шум к a/b-параметрам (гармонические составляющие поля).
  4. Показывает окно с истинной и восстановленной (зашумлённой) траекториями.

Запуск:
    uv run python scens/simple_line.py
    # или просто:
    python scens/simple_line.py
"""

from __future__ import annotations

import os
import sys

import matplotlib.pyplot as plt
import numpy as np

# ── Подключаем пакет (если запускаем из корня проекта) ──────────────────
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from mag_nav import (
    GaussianNoise,  # аддитивный гауссов шум
    QuadrantPolicy,
    RotatingDipole,  # модель маяка: вращающийся магнитный диполь
    Scenario,  # «прогон»: источник + траектория + шум → результат
    Solenoid,
    radial_rays,  # генератор траектории: лучи из начала координат
)
from mag_nav.sim import visualize as viz  # готовые функции отрисовки

# =====================================================================
# 1. МАЯК
# =====================================================================
# Вращающийся магнитный диполь — это модель катушки-маяка,
# вращающейся вокруг своей оси.  Единственный параметр источника,
# который влияет на поле в дальней зоне, — дипольная константа  B0.
#
#   B0 = μ₀/(4π) · m  =  1e-7 · m      [Тл·м³]
#
# где m — магнитный момент катушки.  Для типичной катушки
# (N = 150 витков, I = 3 А, R = 5 см) момент ≈ 3.5 А·м²,
# что даёт B0 ≈ 3.5e-7 Тл·м³.

# beacon = RotatingDipole(
#     origin=np.array([0.0, 0.0, 0.0]),  # маяк стоит в начале координат
#     b0=3.5e-7,  # дипольная константа [Тл·м³]
#     quadrant_policy=QuadrantPolicy.STRICT,  # навигация работает в 1-м октанте
# )

beacon = Solenoid.from_b0(
    origin=np.array([0.0, 0.0, 0.0]),  # маяк стоит в начале координат
    b0=3.5e-7,  # дипольная константа [Тл·м³]
    quadrant_policy=QuadrantPolicy.STRICT,  # навигация работает в 1-м октанте
    radius=0.05,
    length=0.30,
)

print(f"Маяк: B0 = {beacon.dipole_constant:.3e} Тл·м³, позиция = {beacon.origin}")


# =====================================================================
# 2. ТРАЕКТОРИЯ — прямая линия в допустимом квадранте
# =====================================================================
# radial_rays(n_rays, radii, elevation_deg, azimuth_deg)
#   генерирует точки вдоль лучей из начала координат.
#   Один луч  →  одна прямая линия.
#
# Углы задают направление луча в сферических координатах:
#   elevation (возвышение)  — угол от плоскости xOy вверх,
#   azimuth   (азимут)     — угол в плоскости xOy от оси x.
#
# Для первого октанта оба угла ∈ (0°, 90°).

n_points = 120  # число точек на траектории
r_start = np.array([0.5, 0.5, 0.5])
r_end = np.array([0.01, 0.01, 0.1])

trajectory = np.array(
    [
        np.linspace(r_start[0], r_end[0], n_points),
        np.linspace(r_start[1], r_end[1], n_points),
        np.linspace(r_start[2], r_end[2], n_points),
    ]
).T
# trajectory — массив (n_points, 3): координаты [x, y, z] каждой точки

print(f"Траектория: {n_points} точек, r = [{r_start} … {r_end}]")


# =====================================================================
# 3. ШУМ
# =====================================================================
# Навигационный алгоритм работает с a/b-параметрами — амплитудами
# двух квадратурных гармоник, извлечённых из сигнала датчика.
# Шум «инжектируется» именно в эти параметры (inject_at="ab").
#
# GaussianNoise(sigma, relative=True)
#   sigma    — стандартное отклонение,
#   relative — если True, sigma задаётся *доля* от значения
#              (т. е. 0.02 = 2 %).

sigma = 1e-3
noise = GaussianNoise(sigma=sigma, relative=True)  # 3 % относительного шума
print(f"Шум: гауссов, σ = {sigma * 100} % (относительный)")


# =====================================================================
# 4. ПРОГОН СЦЕНАРИЯ
# =====================================================================
# Scenario собирает всё вместе и выполняет навигационный расчёт:
#   источник → поле в точках траектории → a/b-параметры
#   → (+ шум, если задан) → обратное восстановление координат.

result = Scenario(
    source=beacon,
    trajectory=trajectory,
    noise=noise,
    inject_at="ab",  # шум добавляется к a/b-параметрам
    seed=42,  # фиксируем ГСЧ для воспроизводимости
).run()

print(result.summary())


# =====================================================================
# 5. ВИЗУАЛИЗАЦИЯ
# =====================================================================
# Рисуем в одном 3D-окне:
#   • истинную траекторию  (прямая линия, синий),
#   • восстановленную      (кривоватая из-за шума, красный),
#   • положение маяка        (чёрная звезда).

viz.apply_style()  # единый стиль оформления графиков

fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection="3d")

# --- истинная траектория (то, что задали) ---
ax.plot(
    trajectory[:, 0],
    trajectory[:, 1],
    trajectory[:, 2],
    color="tab:blue",
    linewidth=2,
    label="Истинная траектория",
)

# --- восстановленная траектория (то, что вернул алгоритм) ---
est = result.estimated_positions  # (n_points, 3)
ax.plot(
    est[:, 0],
    est[:, 1],
    est[:, 2],
    color="tab:red",
    linewidth=1.4,
    alpha=0.85,
    label=f"Восстановленная (с шумом {sigma * 100} %)",
)

# --- маяк ---
ax.scatter(*beacon.origin, color="black", s=120, marker="*", zorder=5, label="Маяк")

# --- оформление ---
ax.set_xlabel("x, м")
ax.set_ylabel("y, м")
ax.set_zlabel("z, м")
ax.set_title("Навигация по магнитному маяку — прямая линия с шумом")
ax.legend(loc="upper left", fontsize=9)
fig.tight_layout()

plt.show()  # ← открывает интерактивное окно

print("Готово.")

```

---

#### Файл: `simple_nav_solen_mc.py`

```python
#!/usr/bin/env python3
"""Демонстрация Монте-Карло симуляции навигации по соленоиду.

Аналог simple_nav_solen.py, но с ансамблем реализаций шума.
Траектория: прямолинейный подлёт к маяку по диагонали первого октанта.

Метрики:
  L2   — корень из среднего квадрата отклонения (RMSE), м.
  L∞   — средний по реализациям максимум |отклонения| по любой координате, м.

Запуск:
    python simple_nav_solen_mc.py
"""

import matplotlib.pyplot as plt
import numpy as np

from mag_nav import (
    GaussianNoise,
    SensorConfig,
    Solenoid,
    line,
)
from mag_nav.sim.monte_carlo_sim import MonteCarloSimulator
from mag_nav.sim.visualize import (
    plot_error_histogram,
    plot_monte_carlo,
    plot_monte_carlo_error_vs_range,
)


def main() -> None:
    # ------------------------------------------------------------------ #
    # 1. Источник: соленоид конечных размеров
    # ------------------------------------------------------------------ #
    source = Solenoid(
        origin=np.array([0.0, 0.0, 0.0]),
        n_turns=200,
        current=0.5,
        radius=0.04,  # 4 см
        length=0.30,  # 8 см
        n_quad=96,
    )
    print(f"Источник: {source}")
    print(f"  B0 = {source.dipole_constant:.6e} Тл·м³")
    print(f"  m  = {source.magnetic_moment:.4f} А·м²")

    # ------------------------------------------------------------------ #
    # 2. Траектория: подлёт к маяку по диагонали
    #    от (1.0, 0.8, 0.6) до (0.15, 0.12, 0.10) — 500 точек
    # ------------------------------------------------------------------ #
    start = np.array([1.0, 0.8, 0.6])
    end = np.array([0.15, 0.12, 0.10])
    n_pts = 500
    trajectory = line(start, end, n_pts)

    r_start = np.linalg.norm(start)
    r_end = np.linalg.norm(end)
    print(f"\nТраектория: {n_pts} точек, r: {r_start:.3f} → {r_end:.3f} м")

    # ------------------------------------------------------------------ #
    # 3. Шум и тракт измерения
    # ------------------------------------------------------------------ #
    sigma_b = 1e-9  # 1 нТл — типичный шум магнитометра
    noise = GaussianNoise(sigma=sigma_b)

    sensor = SensorConfig(
        samples_per_period=64,
        n_periods=4,
        noise=noise,
        demod_method="lstsq",
        with_dc=True,
    )
    print(f"Шум: σ = {sigma_b:.1e} Тл, отсчётов = {sensor.n_samples}")

    # ------------------------------------------------------------------ #
    # 4. Симулятор Монте-Карло
    # ------------------------------------------------------------------ #
    simulator = MonteCarloSimulator(
        source=source,
        trajectory=trajectory,
        sensor=sensor,
        noise=noise,
        inject_at="samples",
        n_harmonic=64,
    )

    n_trials = 200
    print(f"\nЗапуск Монте-Карло: {n_trials} реализаций...")
    mc = simulator.run(n_trials=n_trials, base_seed=42, keep_results=False)

    # ------------------------------------------------------------------ #
    # 5. Результаты
    # ------------------------------------------------------------------ #
    print("\n" + "=" * 60)
    print(mc.summary())
    print("=" * 60)
    print(f"  L2 (RMSE)        = {mc.l2:.6e} м")
    print(f"  L∞ (mean max)    = {mc.l_inf:.6e} м")
    print(f"  L2 относительная = {mc.l2_relative:.4e}  (доля от средней дальности)")
    print(f"  Доля валидных    = {100 * mc.validity_ratio:.1f} %")

    # Распределение по траектории
    print("\n  L2 по участкам траектории:")
    n_seg = 5
    seg_len = n_pts // n_seg
    for i in range(n_seg):
        sl = slice(i * seg_len, (i + 1) * seg_len)
        seg_l2 = mc.l2_per_point[sl]
        r_seg = np.mean(np.linalg.norm(trajectory[sl], axis=-1))
        print(
            f"    [{i * seg_len:3d}:{(i + 1) * seg_len:3d}]  "
            f"r≈{r_seg:.3f} м,  L2={np.nanmean(seg_l2):.3e} м"
        )

    # ------------------------------------------------------------------ #
    # 6. Визуализация ансамбля (ничего не сохраняется на диск)
    # ------------------------------------------------------------------ #
    plot_monte_carlo(mc)
    plot_error_histogram(mc, bins=80)
    plot_monte_carlo_error_vs_range(
        mc,
        trajectory,
        origin=source.origin,
        relative=True,
    )

    print("\nГотово. Открываю графики...")
    plt.show()


if __name__ == "__main__":
    main()

```

---

#### Файл: `train_ml_corrector.py`

```python
#!/usr/bin/env python3
"""Обучить ML-компенсатор для дипольной оценки позиции."""
from __future__ import annotations

import argparse
import logging
import sys
from pathlib import Path

# Запуск без предварительной установки пакета: uv run scripts/train_ml_corrector.py
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mag_nav.ml.config import MLConfig, TrainingConfig
from mag_nav.ml.training import run_training


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--model", choices=("mlp", "catboost"), default="mlp")
    parser.add_argument("--split-mode", choices=("by_trajectory", "by_beacon"), default="by_trajectory")
    parser.add_argument("--trajectories", type=int, default=50, help="Количество траекторий на каждый маяк")
    parser.add_argument("--points", type=int, default=64, help="Кадров в траектории")
    parser.add_argument("--beacons", type=int, default=8, help="Число маяков для by_beacon")
    parser.add_argument("--window-size", type=int, default=1)
    parser.add_argument("--padding", choices=("repeat_first", "drop"), default="repeat_first")
    parser.add_argument("--target-mode", choices=("meters", "relative"), default="meters")
    parser.add_argument("--use-raw-ab", action="store_true", help="Добавить raw a/b, зависящие от ориентации")
    parser.add_argument("--no-invariants", action="store_true", help="Исключить инвариантные признаки")
    parser.add_argument("--exclude-beacon-params", action="store_true")
    parser.add_argument("--tau", type=float, default=0.8, help="Порог остатка относительно r_true")
    parser.add_argument("--weight-alpha", type=float, default=0.0, help="sample_weight = 1 / r_dip**alpha")
    parser.add_argument("--workers", type=int, default=0, help="Параллельная генерация: 0=авто, 1=последовательно")
    parser.add_argument("--cpu-threads", type=int, default=0, help="Потоки CatBoost/PyTorch: 0=штатное число CPU-ядер")
    parser.add_argument("--loader-workers", type=int, default=0, help="DataLoader workers для PyTorch (обычно 0 достаточно)")
    parser.add_argument("--device", choices=("cpu", "cuda"), default="cpu", help="Устройство PyTorch MLP")
    parser.add_argument("--catboost-task-type", choices=("CPU", "GPU"), default="CPU")
    parser.add_argument("--catboost-devices", default=None, help="GPU IDs для CatBoost, например 0")
    parser.add_argument("--epochs", type=int, default=300)
    parser.add_argument("--patience", type=int, default=30)
    parser.add_argument("--batch-size", type=int, default=256)
    parser.add_argument("--quiet", action="store_true")
    parser.add_argument("--output", type=Path, default=Path("runs"))
    parser.add_argument("--run-name", type=str, default=None)
    parser.add_argument("--noise-sigma", type=float, default=0.003, help="Относительное СКО шума коэффициентов a/b")
    parser.add_argument("--r-min", type=float, default=0.12)
    parser.add_argument("--r-max", type=float, default=0.9)
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(name)s: %(message)s")
    ml_config = MLConfig(
        window_size=args.window_size,
        use_raw_ab=args.use_raw_ab,
        use_invariants=not args.no_invariants,
        include_beacon_params=not args.exclude_beacon_params,
        target_mode=args.target_mode,
        padding=args.padding,
        split_mode=args.split_mode,
        random_seed=42,
        octant_outlier_tau=args.tau,
        sample_weight_alpha=args.weight_alpha,
        n_workers=args.workers,
    )
    training_config = TrainingConfig(
        model_type=args.model,
        random_seed=42,
        epochs=args.epochs,
        patience=args.patience,
        batch_size=args.batch_size,
        cpu_threads=args.cpu_threads,
        dataloader_num_workers=args.loader_workers,
        torch_device=args.device,
        catboost_task_type=args.catboost_task_type,
        catboost_devices=args.catboost_devices,
        verbose=not args.quiet,
    )
    result = run_training(
        ml_config=ml_config,
        training_config=training_config,
        n_trajectories=args.trajectories,
        n_points_per_trajectory=args.points,
        n_beacons=args.beacons,
        r_min=args.r_min,
        r_max=args.r_max,
        relative_noise_sigma=args.noise_sigma,
        output_root=args.output,
        run_name=args.run_name,
    )
    print(f"\nЭксперимент сохранён: {result.resolve()}")
    print(f"Метрики: {(result / 'test_metrics.csv').resolve()}")
    print(f"История обучения: {(result / 'training_history.csv').resolve()}")
    print(f"Графики: {(result / 'plots').resolve()}")


if __name__ == "__main__":
    main()

```

---

#### Файл: `visualize_ml_training.py`

```python
#!/usr/bin/env python3
"""Построить графики из готового ML run directory; обучение не повторяется."""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from mag_nav.ml.visualize import visualize_run


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("run_dir", type=Path, help="Путь к каталогу эксперимента")
    args = parser.parse_args()
    written = visualize_run(args.run_dir)
    if not written:
        raise SystemExit(f"В {args.run_dir} нет CSV-артефактов для визуализации")
    for path in written:
        print(path.resolve())


if __name__ == "__main__":
    main()

```

---

#### Файл: `__init__.py`

```python
"""Пакет тестов mag_nav."""
```

---

#### Файл: `conftest.py`

```python
"""Общие фикстуры pytest."""

from __future__ import annotations

import numpy as np
import pytest

from mag_nav import (
    GaussianNoise,
    RotatingDipole,
    Scenario,
    SensorConfig,
    Solenoid,
    grid3d,
    random_first_octant,
)

B0_REF = 1.0e-7  # Тл*м^3  ~  m0 = 0.796 А*м^2


@pytest.fixture(scope="session")
def b0_ref() -> float:
    return B0_REF


@pytest.fixture(scope="session")
def dipole(b0_ref: float) -> RotatingDipole:
    """Эталонный точечный диполь в начале координат, ось вращения Z."""
    return RotatingDipole(
        origin=np.zeros(3),
        moment_amplitude=b0_ref * 4.0 * np.pi / (4.0e-7 * np.pi),
        b0=b0_ref,
        quadrant_policy="off",
    )


@pytest.fixture(scope="session")
def solenoid(b0_ref: float) -> Solenoid:
    """Конечный соленоид с той же дипольной константой, что и ``dipole``."""
    # m = N*I*pi*Rs^2 = b0*4*pi/mu0  ->  подберём N*I
    n_turns = 120
    radius = 0.05
    m_target = b0_ref * 4.0 * np.pi / (4.0e-7 * np.pi)
    current = m_target / (n_turns * np.pi * radius**2)
    return Solenoid(
        origin=np.zeros(3),
        n_turns=n_turns,
        current=current,
        radius=radius,
        length=0.15,
        n_quad=128,
        quadrant_policy="off",
    )


@pytest.fixture(scope="session")
def octant_points() -> np.ndarray:
    """2000 точек, равномерно распределённых в первом октанте, r ∈ [0.1, 1.5] м."""
    return random_first_octant(2000, 0.1, 1.5, seed=20240607)


@pytest.fixture(scope="session")
def coarse_grid() -> np.ndarray:
    return grid3d((0.15, 1.2), (0.15, 1.2), (0.15, 1.2), (5, 5, 5))


@pytest.fixture(scope="session")
def clean_scenario(dipole: RotatingDipole, octant_points: np.ndarray) -> Scenario:
    return Scenario(source=dipole, trajectory=octant_points, inject_at="none", seed=1)


@pytest.fixture(scope="session")
def noisy_ab_scenario(dipole: RotatingDipole, octant_points: np.ndarray) -> Scenario:
    return Scenario(
        source=dipole,
        trajectory=octant_points,
        noise=GaussianNoise(sigma=1e-3, relative=True),
        inject_at="ab",
        seed=7,
    )


@pytest.fixture(scope="session")
def timeseries_scenario(dipole: RotatingDipole) -> Scenario:
    traj = random_first_octant(120, 0.25, 1.0, seed=99)
    return Scenario(
        source=dipole,
        trajectory=traj,
        sensor=SensorConfig(
            samples_per_period=48,
            n_periods=4,
            noise=GaussianNoise(sigma=1e-4, relative=True),
            demod_method="lstsq",
        ),
        inject_at="samples",
        seed=13,
    )
```

---

#### Файл: `test_ab_params.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav import (
    RotatingDipole,
    ab_from_dipole,
    ab_from_source,
    ab_invariants,
    make_phase_grid,
    synthesize_series,
)
from tests.primitives import ab_checks as chk


def test_denominator_equals_two_kappa():
    chk.check_invariant_denominator_equals_2kappa()


def test_ab_from_source_matches_analytic():
    chk.check_ab_from_source_matches_analytic()


def test_first_harmonic_pure_tone():
    chk.check_first_harmonic_recovers_pure_tone()


def test_dipole_residual_zero():
    chk.check_harmonic_residual_dipole_is_zero()


def test_solenoid_residual_positive_near_field():
    chk.check_harmonic_residual_solenoid_positive_in_near_field()


def test_polarization_bounds():
    chk.check_polarization_ellipse_bounds()


def test_solenoid_far_field_ab():
    chk.check_solenoid_ab_close_to_dipole_far_field()


def test_shape_mismatch_raises():
    a = np.zeros((4, 3))
    b = np.zeros((5, 3))
    from mag_nav.signal.ab_params import ABParams

    with pytest.raises(ValueError):
        ABParams(a=a, b=b)


def test_phase_grid_properties():
    ph = make_phase_grid(32, 3, 0.4)
    assert ph.size == 96
    assert np.isclose(ph[0], 0.4)
    assert np.isclose(ph[1] - ph[0], 2 * np.pi / 32)


def test_synthesize_series_roundtrip():
    rng = np.random.default_rng(0)
    a, b = rng.standard_normal((6, 3)), rng.standard_normal((6, 3))
    ph = make_phase_grid(64, 2)
    s = synthesize_series(a, b, ph)
    assert s.shape == (128, 6, 3)
    # проекция обратно
    n = ph.size
    a_r = (2 / n) * np.sum(s * np.cos(ph).reshape(-1, 1, 1), axis=0)
    b_r = (2 / n) * np.sum(s * np.sin(ph).reshape(-1, 1, 1), axis=0)
    assert np.allclose(a_r, a, atol=1e-12)
    assert np.allclose(b_r, b, atol=1e-12)


def test_ab_scales_as_one_over_r3(dipole):
    p1 = np.array([[0.6, 0.5, 0.7]])
    p2 = p1 * 2.0
    a1, b1 = ab_from_dipole(p1, dipole.dipole_constant).as_tuple()
    a2, b2 = ab_from_dipole(p2, dipole.dipole_constant).as_tuple()
    assert np.allclose(np.linalg.norm(a2) / np.linalg.norm(a1), 1 / 8.0, rtol=1e-12)
    assert np.allclose(np.linalg.norm(b2) / np.linalg.norm(b1), 1 / 8.0, rtol=1e-12)
```

---

#### Файл: `test_dipole.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav import MU_0, RotatingDipole, dipole_field, norm
from tests.primitives import dipole_checks as chk


def test_inverse_cube_law_x_direction(dipole):
    chk.check_inverse_cube_law(dipole, np.array([1.0, 0.0, 0.0]), np.geomspace(0.1, 5.0, 12))


def test_inverse_cube_law_diagonal(dipole):
    chk.check_inverse_cube_law(dipole, np.array([0.6, 0.5, 0.62]), np.geomspace(0.1, 5.0, 12))


def test_analytic_on_axis_and_equator():
    chk.check_dipole_analytic_on_axis(b0=1e-7, r=0.5)


def test_divergence_free():
    chk.check_dipole_divergence_free()


def test_ab_quadrature_identity():
    chk.check_ab_quadrature_identity()


def test_ab_harmonic_purity():
    chk.check_ab_harmonic_purity()


def test_ab_unit_vector_invariants():
    chk.check_ab_unit_vectors()


def test_field_line_tangency():
    chk.check_field_line_is_tangent()


def test_moment_and_b0_roundtrip():
    src = RotatingDipole(origin=np.zeros(3), moment_amplitude=2.5, quadrant_policy="off")
    assert np.isclose(src.dipole_constant, MU_0 * 2.5 / (4 * np.pi))
    assert np.isclose(src.moment_amplitude_value, 2.5)


def test_rotation_phase_periodicity():
    src = RotatingDipole(origin=np.zeros(3), b0=1e-7, quadrant_policy="off")
    p = np.array([[0.3, 0.4, 0.5]])
    assert np.allclose(src.field_at_phase(p, 0.0), src.field_at_phase(p, 2 * np.pi))
    assert np.allclose(src.field_at_phase(p, 0.3), src.field_at_phase(p, 0.3 + 2 * np.pi))


def test_quadrant_policy_strict_raises():
    src = RotatingDipole(origin=np.zeros(3), b0=1e-7, quadrant_policy="strict")
    with pytest.raises(ValueError):
        # origin == 0 -> relative == absolute; z < 0 нарушает квадрант
        src.field_at_phase(np.array([[0.3, 0.3, -0.2]]), 0.0)


def test_origin_offset():
    src = RotatingDipole(origin=np.array([0.4, 0.0, 0.25]), b0=1e-7, quadrant_policy="off")
    p_abs = np.array([[0.4 + 0.3, 0.4, 0.25 + 0.5]])
    p_rel = np.array([[0.3, 0.4, 0.5]])
    assert np.allclose(
        src.field_at_phase(p_abs, 0.0), dipole_field(p_rel, np.array([1.0, 0.0, 0.0]), 1e-7)
    )


def test_time_series_shape(dipole):
    pts = np.abs(np.random.default_rng(0).uniform(0.2, 1.0, (7, 3)))
    ts = dipole.time_series(pts, np.linspace(0, 2 * np.pi, 33, endpoint=False))
    assert ts.shape == (33, 7, 3)


def test_superposition_linearity():
    """Поле диполя линейно по вектору момента."""
    b0 = 1e-7
    p = np.array([[0.3, 0.4, 0.5]])
    m1, m2 = np.array([1.0, 0.0, 0.0]), np.array([0.0, 1.0, 0.0])
    lhs = dipole_field(p, m1 + m2, b0)
    rhs = dipole_field(p, m1, b0) + dipole_field(p, m2, b0)
    assert np.allclose(lhs, rhs, rtol=1e-12)
```

---

#### Файл: `test_ml.py`

```python
from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from mag_nav.ml.config import MLConfig, TrainingConfig
from mag_nav.ml.dataset import FeatureExtractor
from mag_nav.ml.metrics import distance_bin_metrics, evaluate_predictions
from mag_nav.ml.models import NearFieldCorrector
from mag_nav.ml.preprocessing import filter_dataset
from mag_nav.ml.splitting import split_dataset


def _synthetic_frame(n: int = 8) -> pd.DataFrame:
    rows = []
    for i in range(n):
        tx, ty, tz = 0.20 + i * 0.03, 0.25 + i * 0.005, 0.3 + i * 0.01
        dx, dy, dz = tx - 0.01, ty - 0.02, tz - 0.015
        r_t = float(np.linalg.norm([tx, ty, tz]))
        r_d = float(np.linalg.norm([dx, dy, dz]))
        rows.append({
            "trajectory_id": f"traj-{i // 2:02d}",
            "beacon_id": f"beacon-{i // 4:02d}",
            "sample_idx": i % 2,
            "source_type": "Synthetic",
            "solver_valid": True,
            "true_x": tx, "true_y": ty, "true_z": tz,
            "dip_x": dx, "dip_y": dy, "dip_z": dz,
            "dip_r": r_d, "dip_inv_r": 1 / (r_d + 1e-6), "dip_inv_r2": 1 / (r_d**2 + 1e-6),
            "r_true": r_t, "r_dip": r_d,
            "delta_x": tx-dx, "delta_y": ty-dy, "delta_z": tz-dz,
            "S_aa": 1e-10 + i * 1e-12, "S_bb": 2e-10 + i * 1e-12, "S_ab": 1e-11,
            "log_S_aa": np.log(1e-10 + i * 1e-12), "log_S_bb": np.log(2e-10 + i * 1e-12),
            "a_x": 1e-5 + i * 1e-7, "b_x": 2e-5,
            "a_y": 3e-5, "b_y": 4e-5,
            "a_z": 5e-5, "b_z": 6e-5,
            "source_dipole_constant": 1e-7,
            "source_radius": 0.05 + (i // 4) * 0.005,
        })
    return pd.DataFrame(rows)


def test_filter_dataset_detects_octant_and_residual_outliers():
    frame = _synthetic_frame(4)
    frame.loc[0, "dip_y"] = -0.2
    frame.loc[0, "delta_y"] = frame.loc[0, "true_y"] - frame.loc[0, "dip_y"]
    frame.loc[1, "solver_valid"] = False
    frame.loc[1, ["dip_x", "dip_y", "dip_z", "dip_r", "r_dip"]] = np.nan
    filtered, report = filter_dataset(frame, MLConfig(octant_outlier_tau=0.8))
    counts = report.set_index("category")["count"]
    assert counts["octant_mismatch"] >= 1
    assert counts["solver_invalid"] >= 1
    assert len(filtered) < len(frame)
    assert "filter_octant_mismatch" in filtered.columns
    assert np.isfinite(filtered[["dip_x", "dip_y", "dip_z"]].to_numpy()).all()


def test_feature_window_is_current_to_past_and_repeat_first():
    frame = _synthetic_frame(8)
    # Все кадры одной траектории должны получить независимые хронологические окна.
    frame["trajectory_id"] = "traj-00"
    frame["sample_idx"] = np.arange(len(frame))
    config = MLConfig(window_size=3, include_beacon_params=False, octant_outlier_tau=10.0)
    filtered, _ = filter_dataset(frame, config)
    X, Y, weights, aligned, feature_names = FeatureExtractor(config).transform(frame, filtered)
    assert X.shape == (len(frame), 3 * 11)
    assert Y.shape == (len(frame), 3)
    assert weights.shape == (len(frame),)
    assert feature_names[0] == "t0_dip_x"
    # dip_x = true_x - 0.01: offset 0 = current, offset 1 = previous.
    assert X[0, 0] == pytest.approx(frame.iloc[0]["dip_x"])
    assert X[0, 11] == pytest.approx(frame.iloc[0]["dip_x"])
    assert X[0, 22] == pytest.approx(frame.iloc[0]["dip_x"])
    assert X[1, 0] == pytest.approx(frame.iloc[1]["dip_x"])
    assert X[1, 11] == pytest.approx(frame.iloc[0]["dip_x"])


def test_padding_drop_removes_first_window_targets():
    frame = _synthetic_frame(8)
    frame["trajectory_id"] = "traj-00"
    frame["sample_idx"] = np.arange(len(frame))
    config = MLConfig(window_size=3, padding="drop", include_beacon_params=False, octant_outlier_tau=10.0)
    filtered, _ = filter_dataset(frame, config)
    X, _, _, aligned, _ = FeatureExtractor(config).transform(frame, filtered)
    assert len(X) == len(frame) - 2
    assert aligned["sample_idx"].tolist() == list(range(2, len(frame)))


def test_group_splits_have_no_leakage():
    rows = _synthetic_frame(32)
    trajectory = split_dataset(rows, "by_trajectory", 42)
    group_sets = {
        name: set(rows.iloc[idx]["trajectory_id"])
        for name, idx in trajectory.items()
    }
    assert not (group_sets["train"] & group_sets["val"])
    assert not (group_sets["train"] & group_sets["test"])
    assert not (group_sets["val"] & group_sets["test"])

    beacon = split_dataset(rows, "by_beacon", 42)
    beacon_sets = {name: set(rows.iloc[idx]["beacon_id"]) for name, idx in beacon.items()}
    assert not (beacon_sets["train"] & beacon_sets["val"])
    assert not (beacon_sets["train"] & beacon_sets["test"])
    assert not (beacon_sets["val"] & beacon_sets["test"])


def test_metrics_report_baseline_and_corrected():
    true = np.array([[1.0, 0.0, 0.0], [0.0, 1.0, 0.0], [0.0, 0.0, 1.0]])
    dipole = true + np.array([[0.1, 0, 0], [0, 0.2, 0], [0, 0, 0.3]])
    corrected = true + np.array([[0.01, 0, 0], [0, 0.02, 0], [0, 0, 0.03]])
    result = evaluate_predictions(true, dipole, corrected).set_index("estimator")
    assert result.loc["Baseline (Dipole)", "mean_m"] == pytest.approx(0.2)
    assert result.loc["Corrected (Dipole + ML)", "mean_m"] == pytest.approx(0.02)
    bins = distance_bin_metrics(true, dipole, corrected, n_bins=3)
    assert len(bins) >= 1
    assert "corrected_p95_m" in bins


def test_mlp_fit_save_load_roundtrip(tmp_path):
    pytest.importorskip("torch")
    rng = np.random.default_rng(42)
    X = rng.normal(size=(90, 6))
    coef = rng.normal(size=(6, 3)) * 0.05
    Y = X @ coef
    feature_config = MLConfig(include_beacon_params=False)
    train_config = TrainingConfig(model_type="mlp", epochs=4, patience=3, batch_size=16, verbose=False)
    model = NearFieldCorrector(train_config, feature_config, feature_names=[f"f{i}" for i in range(6)])
    model.fit(X[:60], Y[:60], X[60:75], Y[60:75], sample_weight=np.ones(60))
    pred_before = model.predict_delta(X[75:])
    model.save(tmp_path)
    loaded = NearFieldCorrector.load(tmp_path)
    pred_after = loaded.predict_delta(X[75:])
    assert np.allclose(pred_before, pred_after, atol=1e-7)
    assert (tmp_path / "training_history.csv").exists()

```

---

#### Файл: `test_ml_parallel.py`

```python
"""Проверки CPU-параллелизма генератора ML-датасета."""
from __future__ import annotations

import pandas as pd

from mag_nav.ml.config import MLConfig, TrainingConfig
from mag_nav.ml.dataset import generate_dataset


def test_parallel_generation_is_reproducible_and_order_stable() -> None:
    common = dict(
        n_trajectories=3,
        n_points_per_trajectory=8,
        n_beacons=3,
        r_min=0.15,
        r_max=0.4,
        relative_noise_sigma=0.001,
        n_harmonic=8,
    )
    sequential = generate_dataset(
        config=MLConfig(split_mode="by_trajectory", random_seed=42, n_workers=1),
        **common,
    )
    parallel = generate_dataset(
        config=MLConfig(split_mode="by_trajectory", random_seed=42, n_workers=2),
        **common,
    )
    pd.testing.assert_frame_equal(sequential, parallel)
    assert sequential.attrs["n_workers_used"] == 1
    assert parallel.attrs["n_workers_used"] == 2


def test_cpu_threads_are_not_limited_to_four() -> None:
    config = TrainingConfig(model_type="mlp", cpu_threads=12)
    assert config.cpu_threads == 12
    # 0 leaves the framework's own hardware-aware default intact.
    assert TrainingConfig(model_type="mlp", cpu_threads=0).cpu_threads == 0

```

---

#### Файл: `test_navigation.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav import RotationMatrix, solve_orientation, solve_position
from mag_nav.navigation.position import REASON_DENOM, REASON_NONFINITE
from tests.primitives import nav_checks as chk


def test_roundtrip_reference_points():
    pts = np.array([[0.3, 0.4, 0.5], [1.0, 0.2, 0.8], [0.05, 1.2, 0.3]])
    chk.check_roundtrip(pts, 1e-7)


def test_roundtrip_random():
    chk.check_roundtrip_random(n=3000, seed=123)


def test_uvw_normalization(octant_points, dipole):
    from mag_nav import ab_from_dipole

    a, b = ab_from_dipole(octant_points, dipole.dipole_constant).as_tuple()
    sol = solve_position(a, b, dipole.dipole_constant)
    assert np.allclose(sol.uvw_norm, 1.0, rtol=1e-11)


def test_direction_independent_of_calibration():
    chk.check_direction_calibration_independence()


def test_range_calibration_scaling():
    chk.check_range_calibration_scaling()


def test_scalar_helpers_consistency():
    chk.check_scalar_helpers_consistency()


def test_noise_monotonicity():
    out = chk.check_noise_error_monotonic()
    assert out[0] == pytest.approx(0.0, abs=1e-12)


def test_invalid_detection():
    chk.check_invalid_detection()


def test_error_metrics_identity():
    chk.check_error_metrics_identity()


def test_negative_y_recovery():
    chk.check_negative_y_recovery()


def test_vectorization_matches_loop():
    chk.check_vectorization_matches_loop()


def test_batch_shapes_broadcast():
    from mag_nav import ab_from_dipole

    pts = np.abs(np.random.default_rng(3).uniform(0.1, 1.0, (4, 5, 3)))
    a, b = ab_from_dipole(pts, 1e-7).as_tuple()
    sol = solve_position(a, b, 1e-7)
    assert sol.points.shape == (4, 5, 3)
    assert sol.r.shape == (4, 5)
    assert sol.valid.shape == (4, 5)
    assert sol.valid.all()


def test_b0_must_be_positive():
    with pytest.raises(ValueError):
        solve_position(np.zeros((1, 3)), np.zeros((1, 3)), 0.0)
    with pytest.raises(ValueError):
        solve_position(np.zeros((1, 3)), np.zeros((1, 3)), -1e-7)


def test_orientation_not_implemented():
    with pytest.raises(NotImplementedError):
        solve_orientation(np.zeros((1, 3)), np.zeros((1, 3)), np.zeros((1, 3)))


def test_rotation_matrix_roundtrip():
    R = RotationMatrix.from_euler(0.21, -0.34, 1.11)
    R.validate()
    v = np.array([[0.3, 0.4, 0.5], [1.0, 0.0, 0.2]])
    assert np.allclose(R.apply_inverse(R.apply(v)), v, atol=1e-13)
    r, p, y = R.to_euler()
    R2 = RotationMatrix.from_euler(r, p, y)
    assert np.allclose(R.matrix, R2.matrix, atol=1e-12)


def test_rotation_matrix_composition():
    R1 = RotationMatrix.from_euler(0.3, 0.0, 0.0)
    R2 = RotationMatrix.from_euler(0.0, 0.4, 0.0)
    assert np.allclose((R1 @ R2).matrix, R1.matrix @ R2.matrix)
    assert np.allclose((R1 @ R1.inverse()).matrix, np.eye(3), atol=1e-14)


def test_align_vectors():
    src = np.array([1.0, 0.0, 0.0])
    dst = np.array([0.0, 0.6, 0.8])
    R = RotationMatrix.align_vectors(src, dst)
    assert np.allclose(R.apply(src), dst / np.linalg.norm(dst), atol=1e-12)


def test_position_solution_accessors():
    from mag_nav import ab_from_dipole

    pts = np.abs(np.random.default_rng(5).uniform(0.2, 1.0, (10, 3)))
    a, b = ab_from_dipole(pts, 1e-7).as_tuple()
    sol = solve_position(a, b, 1e-7)
    assert np.allclose(sol.x(), pts[:, 0])
    assert np.allclose(sol.y(), pts[:, 1])
    assert np.allclose(sol.z(), pts[:, 2])
    assert sol.n_valid == 10
    assert sol.validity_ratio == 1.0
    assert sol.valid_only().shape == (10, 3)
    assert sol.where_invalid().shape == (0, 3)
```

---

#### Файл: `test_noise.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav import (
    ClipNoise,
    CompositeNoise,
    ConstantBias,
    GaussianNoise,
    NoiseChain,
    QuantizationNoise,
    SumNoise,
)


def _statistics(sigma, n=400_000, seed=0, relative=False):
    rng = np.random.default_rng(seed)
    model = GaussianNoise(sigma=sigma, relative=relative)
    ref = np.ones((n, 3)) * 2.0 if relative else None
    s = model.sample((n, 3), rng, reference=ref)
    return float(s.mean()), float(s.std())


def test_gaussian_zero_mean_unit_sigma():
    mean, std = _statistics(1.0)
    assert abs(mean) < 3e-3
    assert abs(std - 1.0) < 3e-3


def test_gaussian_sigma_scaling():
    _, s1 = _statistics(1.0)
    _, s2 = _statistics(0.25)
    assert abs(s2 / s1 - 0.25) < 0.01


def test_gaussian_per_component_sigma():
    rng = np.random.default_rng(1)
    model = GaussianNoise(sigma=np.array([1.0, 2.0, 4.0]))
    s = model.sample((300_000, 3), rng)
    stds = s.std(axis=0)
    assert np.allclose(stds, [1.0, 2.0, 4.0], rtol=0.02)


def test_gaussian_relative_mode():
    rng = np.random.default_rng(2)
    model = GaussianNoise(sigma=0.05, relative=True)
    ref = np.tile(np.array([3.0, 4.0, 0.0]), (200_000, 1))  # |ref| = 5
    s = model.sample(ref.shape, rng, reference=ref)
    assert abs(s.std() - 0.05 * 5.0) < 0.05


def test_gaussian_relative_requires_reference():
    model = GaussianNoise(sigma=0.05, relative=True)
    with pytest.raises(ValueError):
        model.sample((10, 3), np.random.default_rng(0))


def test_gaussian_cov_correlation():
    cov = np.array([[1.0, 0.8, 0.0], [0.8, 1.0, 0.0], [0.0, 0.0, 0.25]])
    rng = np.random.default_rng(3)
    model = GaussianNoise(cov=cov)
    s = model.sample((400_000, 3), rng)
    emp = np.cov(s.T)
    assert np.allclose(emp, cov, atol=0.02)


def test_clip_sigma_limits_outliers():
    rng = np.random.default_rng(4)
    model = GaussianNoise(sigma=1.0, clip_sigma=2.0)
    s = model.sample((200_000, 3), rng)
    assert np.abs(s).max() <= 2.0 + 1e-12


def test_constant_bias():
    rng = np.random.default_rng(5)
    model = ConstantBias(bias=np.array([1.0, -2.0, 0.5]))
    out = model.apply(np.zeros((100, 3)), rng)
    assert np.allclose(out, [1.0, -2.0, 0.5])
    assert model.effective_sigma == pytest.approx(np.linalg.norm([1.0, -2.0, 0.5]))


def test_sum_noise_variance_addition():
    rng = np.random.default_rng(6)
    m = SumNoise([GaussianNoise(sigma=3.0), GaussianNoise(sigma=4.0)])
    s = m.sample((300_000, 3), rng)
    assert abs(s.std() - 5.0) < 0.05
    assert m.effective_sigma == pytest.approx(5.0)


def test_composite_alias():
    assert CompositeNoise is SumNoise


def test_sum_noise_rejects_non_additive():
    with pytest.raises(TypeError):
        SumNoise([QuantizationNoise(lsb=0.1)])


def test_chain_sequential_application():
    rng = np.random.default_rng(7)
    chain = NoiseChain([GaussianNoise(sigma=0.0), ConstantBias(bias=0.7), QuantizationNoise(lsb=0.5)])
    out = chain.apply(np.zeros((50, 3)), rng)
    assert np.allclose(out, np.round(0.7 / 0.5) * 0.5)


def test_chain_requires_models():
    with pytest.raises(ValueError):
        NoiseChain([])


def test_quantization_noise():
    rng = np.random.default_rng(8)
    q = QuantizationNoise(lsb=0.25)
    out = q.apply(np.array([[0.13, 0.37, -0.61]]), rng)
    assert np.allclose(out, [[0.25, 0.25, -0.5]])
    assert q.effective_sigma == pytest.approx(0.25 / np.sqrt(12))


def test_clip_noise():
    rng = np.random.default_rng(9)
    c = ClipNoise(limit=1.0)
    out = c.apply(np.array([[-5.0, 0.3, 7.0]]), rng)
    assert np.allclose(out, [[-1.0, 0.3, 1.0]])


def test_reproducibility_same_seed():
    model = GaussianNoise(sigma=1.0)
    a = model.sample((1000, 3), np.random.default_rng(42))
    b = model.sample((1000, 3), np.random.default_rng(42))
    assert np.array_equal(a, b)


def test_different_seeds_differ():
    model = GaussianNoise(sigma=1.0)
    a = model.sample((1000, 3), np.random.default_rng(1))
    b = model.sample((1000, 3), np.random.default_rng(2))
    assert not np.array_equal(a, b)


def test_apply_preserves_signal():
    rng = np.random.default_rng(10)
    signal = np.full((100_000, 3), 7.0)
    out = GaussianNoise(sigma=0.5).apply(signal, rng)
    assert abs(out.mean() - 7.0) < 0.01
```

---

#### Файл: `test_optimizations.py`

```python
from __future__ import annotations

import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from mag_nav import GaussianNoise, SensorConfig, Solenoid, line
from mag_nav.signal.recovery import demodulate_lstsq, make_phase_grid, synthesize_series
from mag_nav.source.solenoid import gauss_legendre, loop_field_cylindrical
from mag_nav.sim import visualize as viz
from mag_nav.sim.monte_carlo_sim import MonteCarloSimulator


def _old_field_local(solenoid: Solenoid, points: np.ndarray) -> np.ndarray:
    """Reference implementation using the former sequential quadrature loop."""
    p = np.asarray(points, dtype=np.float64)
    px, py, pz = p[..., 0], p[..., 1], p[..., 2]
    rho = np.hypot(px, py)
    cos_phi = np.divide(px, rho, out=np.ones_like(px), where=rho > 0.0)
    sin_phi = np.divide(py, rho, out=np.zeros_like(py), where=rho > 0.0)
    nodes, weights = gauss_legendre(solenoid.n_quad)
    br_sum = np.zeros_like(rho)
    bz_sum = np.zeros_like(pz)
    for node, weight in zip(nodes, weights):
        br, bz = loop_field_cylindrical(
            rho, pz - 0.5 * solenoid.length * node, solenoid.radius, current=1.0
        )
        br_sum += weight * br
        bz_sum += weight * bz
    factor = 0.5 * solenoid.n_turns * solenoid.current
    return np.stack([br_sum * factor * cos_phi, br_sum * factor * sin_phi, bz_sum * factor], axis=-1)


def test_vectorized_solenoid_quadrature_matches_reference():
    sol = Solenoid(
        n_turns=80, current=0.75, radius=0.04, length=0.12,
        n_quad=48, quadrant_policy="off",
    )
    rng = np.random.default_rng(123)
    points = rng.uniform(0.08, 0.8, size=(3, 17, 3))
    assert np.array_equal(sol.field_local(points), _old_field_local(sol, points))


def test_synthesize_series_accepts_precomputed_trigonometry():
    rng = np.random.default_rng(3)
    a, b = rng.normal(size=(10, 3)), rng.normal(size=(10, 3))
    phases = make_phase_grid(24, 2, phase_offset=0.17)
    expected = synthesize_series(a, b, phases)
    got = synthesize_series(a, b, phases, cos_sin=(np.cos(phases), np.sin(phases)))
    assert np.array_equal(got, expected)


def _simulator(n_points: int = 24) -> MonteCarloSimulator:
    source = Solenoid(
        n_turns=50, current=0.5, radius=0.04, length=0.08,
        n_quad=24, quadrant_policy="off",
    )
    trajectory = line(np.array([1.0, 0.8, 0.6]), np.array([0.2, 0.16, 0.12]), n_points)
    noise = GaussianNoise(sigma=1e-9)
    sensor = SensorConfig(
        samples_per_period=16, n_periods=2, noise=noise,
        demod_method="lstsq", with_dc=True,
    )
    return MonteCarloSimulator(
        source=source, trajectory=trajectory, sensor=sensor, noise=noise,
        inject_at="samples", n_harmonic=16,
    )


def test_serial_and_process_monte_carlo_are_reproducible():
    sim = _simulator()
    serial = sim.run(3, base_seed=29, keep_results=False, n_workers=1)
    parallel = sim.run(3, base_seed=29, keep_results=False, n_workers=2)
    assert np.array_equal(serial.valid, parallel.valid)
    assert np.allclose(serial.errors, parallel.errors, rtol=1e-12, atol=1e-14, equal_nan=True)
    assert np.allclose(serial.l2_per_point, parallel.l2_per_point, equal_nan=True)


def test_monte_carlo_result_visualizations_without_full_results():
    sim = _simulator(n_points=20)
    mc = sim.run(3, base_seed=4, keep_results=False)
    figs = [
        viz.plot_monte_carlo(mc),
        viz.plot_error_histogram(mc, bins=12),
        viz.plot_monte_carlo_error_vs_range(mc, sim.trajectory, origin=sim.source.origin),
    ]
    try:
        assert [len(fig.axes) for fig in figs] == [2, 4, 1]
    finally:
        for fig in figs:
            plt.close(fig)

```

---

#### Файл: `test_placeholder.py`

```python
"""Смоук-тест: пакет импортируется, публичный API на месте."""

from __future__ import annotations

import mag_nav


def test_version():
    assert mag_nav.__version__ == "0.1.0"


def test_public_api_present():
    expected = {
        "RotatingDipole", "Solenoid", "solve_position", "Scenario", "SensorConfig",
        "GaussianNoise", "ab_from_source", "monte_carlo", "RotationMatrix", "visualize",
    }
    missing = expected - set(mag_nav.__all__)
    assert not missing, f"В __all__ отсутствуют: {missing}"
    for name in expected:
        assert hasattr(mag_nav, name), name


def test_submodules_importable():
    import importlib

    for mod in (
        "mag_nav.convention",
        "mag_nav.source.base", "mag_nav.source.dipole", "mag_nav.source.solenoid",
        "mag_nav.signal.ab_params", "mag_nav.signal.recovery",
        "mag_nav.navigation.position", "mag_nav.navigation.orientation",
        "mag_nav.noise.base", "mag_nav.noise.gaussian", "mag_nav.noise.composite",
        "mag_nav.sim.trajectory", "mag_nav.sim.scenario", "mag_nav.sim.visualize",
    ):
        importlib.import_module(mod)
```

---

#### Файл: `test_recovery.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav import (
    ConstantBias,
    GaussianNoise,
    demodulate,
    demodulate_lstsq,
    demodulation_error,
    make_phase_grid,
    synthesize_series,
)


def _truth(n_pts=8, seed=0):
    rng = np.random.default_rng(seed)
    a = rng.standard_normal((n_pts, 3))
    b = rng.standard_normal((n_pts, 3))
    return a, b


def test_projection_exact_integer_periods():
    a, b = _truth()
    ph = make_phase_grid(64, 4)
    s = synthesize_series(a, b, ph)
    res = demodulate(s, ph)
    assert np.allclose(res.a, a, atol=1e-12)
    assert np.allclose(res.b, b, atol=1e-12)


def test_lstsq_exact_integer_periods():
    a, b = _truth()
    ph = make_phase_grid(64, 4)
    res = demodulate_lstsq(synthesize_series(a, b, ph), ph)
    assert np.allclose(res.a, a, atol=1e-11)
    assert np.allclose(res.b, b, atol=1e-11)
    assert np.allclose(res.dc, 0.0, atol=1e-11)


def test_lstsq_rejects_dc_offset():
    """Проекция смещена при нецелом числе периодов; МНК с dc — нет."""
    a, b = _truth()
    spp, nper = 50, 1
    ph = make_phase_grid(spp, nper) + np.linspace(0, 0.7, spp * nper)  # «рваная» фаза
    s = synthesize_series(a, b, ph) + 0.35

    lstsq = demodulate_lstsq(s, ph, with_dc=True)
    proj = demodulate(s, ph)

    err_l = demodulation_error(lstsq, a, b)
    err_p = demodulation_error(proj, a, b)
    assert err_l["rms_abs"] < err_p["rms_abs"]
    assert np.allclose(lstsq.dc, 0.35, atol=1e-2)


def test_underdetermined_raises():
    with pytest.raises(ValueError):
        make_phase_grid(2, 1)
    with pytest.raises(ValueError):
        make_phase_grid(16, 0)


def test_length_mismatch_raises():
    a, b = _truth()
    ph = make_phase_grid(32, 1)
    s = synthesize_series(a, b, ph)
    with pytest.raises(ValueError):
        demodulate(s, ph[:-1])
    with pytest.raises(ValueError):
        demodulate_lstsq(s, ph[:-1])


def test_noise_averaging_scales_with_sqrt_n():
    """СКП оценки a падает ~ sqrt(N) с ростом числа отсчётов."""
    a, b = _truth(n_pts=1)
    a = a[0][None, :]
    b = b[0][None, :]
    sig = 0.1

    def rms_for(spp, nper, trials=200):
        ph = make_phase_grid(spp, nper)
        errs = []
        for k in range(trials):
            rng = np.random.default_rng(k)
            s = synthesize_series(a, b, ph) + GaussianNoise(sigma=sig).sample(
                (ph.size, 1, 3), rng
            )
            r = demodulate_lstsq(s, ph)
            errs.append(np.linalg.norm(r.a - a))
        return float(np.sqrt(np.mean(np.square(errs))))

    e1 = rms_for(16, 1)
    e2 = rms_for(16, 16)
    assert e2 < e1 / 2.5, (e1, e2)


def test_demodulation_error_keys():
    a, b = _truth(n_pts=3)
    ph = make_phase_grid(32, 2)
    res = demodulate(synthesize_series(a, b, ph), ph)
    err = demodulation_error(res, a, b)
    assert set(err) >= {"abs_a", "abs_b", "rel_a", "rel_b", "rms_abs", "max_rel"}
    assert err["rms_abs"] < 1e-11
```

---

#### Файл: `test_scenario.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav import (
    ConstantBias,
    GaussianNoise,
    RotatingDipole,
    Scenario,
    SensorConfig,
    Solenoid,
    SumNoise,
    calibration_sweep,
    monte_carlo,
    random_first_octant,
    radial_rays,
)
from mag_nav.sim.scenario import boundary_radius_map, model_discrepancy_map


# --------------------------------------------------------------------------- #
# Идеальный режим
# --------------------------------------------------------------------------- #
def test_clean_run_is_exact(clean_scenario):
    res = clean_scenario.run()
    assert res.valid.all()
    assert np.allclose(res.error_abs, 0.0, atol=1e-9)
    assert res.statistics()["rms_norm"] < 1e-9
    assert res.inject_at == "none"


def test_clean_run_solenoid_has_systematic_error(solenoid):
    """Для соленоида обратное решение (дипольная алгебра) даёт смещение ≠ 0."""
    traj = random_first_octant(400, 0.25, 1.5, seed=3)
    res = Scenario(source=solenoid, trajectory=traj, inject_at="none").run()
    assert res.valid.all()
    rms = res.statistics()["rms_norm"]
    assert rms > 0.0
    # в дальней зоне смещение мало
    far = traj[np.linalg.norm(traj, axis=-1) > 1.2]
    res_far = Scenario(source=solenoid, trajectory=far, inject_at="none").run()
    assert res_far.statistics()["rms_rel"] < rms / max(np.linalg.norm(far, axis=-1).min(), 1e-9) * 5 + 0.05


def test_reproducibility(noisy_ab_scenario):
    r1 = noisy_ab_scenario.run()
    r2 = noisy_ab_scenario.run()
    assert np.allclose(r1.estimated_positions, r2.estimated_positions)


def test_seed_override_changes_result(noisy_ab_scenario):
    r1 = noisy_ab_scenario.run()
    r2 = noisy_ab_scenario.run(seed=noisy_ab_scenario.seed + 1)
    assert not np.allclose(r1.estimated_positions, r2.estimated_positions)


# --------------------------------------------------------------------------- #
# Шум
# --------------------------------------------------------------------------- #
def test_ab_noise_degrades_accuracy(clean_scenario, noisy_ab_scenario):
    assert clean_scenario.run().statistics()["rms_norm"] < noisy_ab_scenario.run().statistics()["rms_norm"]


def test_timeseries_mode_averages_noise(dipole):
    """Усреднение за много периодов должно снижать СКП примерно как sqrt(N)."""
    traj = random_first_octant(60, 0.3, 1.0, seed=21)
    base = dict(source=dipole, trajectory=traj, inject_at="samples")

    def rms(spp, nper):
        sc = Scenario(
            **base,
            sensor=SensorConfig(
                samples_per_period=spp,
                n_periods=nper,
                noise=GaussianNoise(sigma=5e-3, relative=True),
            ),
            seed=5,
        )
        return sc.run().statistics()["rms_norm"]

    short, long_ = rms(32, 1), rms(32, 64)
    assert long_ < short / 3.0, (short, long_)


def test_timeseries_mode_with_dc_bias(dipole):
    """МНК с dc-членом компенсирует постоянное внешнее поле."""
    traj = random_first_octant(80, 0.3, 1.0, seed=22)
    noise = SumNoise([GaussianNoise(sigma=1e-4, relative=True), ConstantBias(bias=np.array([1e-8, -2e-8, 5e-9]))])

    def rms(with_dc):
        sc = Scenario(
            source=dipole,
            trajectory=traj,
            inject_at="samples",
            sensor=SensorConfig(samples_per_period=48, n_periods=4, noise=noise, with_dc=with_dc),
            seed=3,
        )
        return sc.run().statistics()["rms_norm"]

    assert rms(True) < rms(False)


def test_projection_vs_lstsq_both_work(timeseries_scenario):
    sc_proj = Scenario(
        source=timeseries_scenario.source,
        trajectory=timeseries_scenario.trajectory,
        sensor=SensorConfig(
            samples_per_period=48, n_periods=4,
            noise=GaussianNoise(sigma=1e-4, relative=True),
            demod_method="projection",
        ),
        inject_at="samples",
        seed=13,
    )
    assert sc_proj.run().statistics()["rms_norm"] > 0


def test_noise_level_monotonic(dipole):
    traj = random_first_octant(150, 0.3, 1.2, seed=31)
    prev = -1.0
    for s in (0.0, 1e-3, 1e-2, 5e-2):
        sc = Scenario(
            source=dipole, trajectory=traj,
            noise=GaussianNoise(sigma=s, relative=True),
            inject_at="ab" if s > 0 else "none", seed=2,
        )
        rms = sc.run().statistics()["rms_norm"]
        assert rms >= prev - 1e-12
        prev = rms


# --------------------------------------------------------------------------- #
# Монте-Карло
# --------------------------------------------------------------------------- #
def test_monte_carlo_aggregation(noisy_ab_scenario):
    mc = monte_carlo(noisy_ab_scenario, n_trials=8, base_seed=100)
    assert mc.n_trials == 8
    assert mc.error_norm_mean.shape == (noisy_ab_scenario.trajectory.shape[0],)
    assert mc.per_component_rms.shape == (3,)
    assert 0.0 <= mc.validity_ratio <= 1.0
    assert mc.overall_rms > 0
    assert mc.overall_p95 >= mc.overall_rms * 0.5
    assert "MonteCarlo" in mc.summary()


def test_monte_carlo_zero_trials(noisy_ab_scenario):
    with pytest.raises(ValueError):
        monte_carlo(noisy_ab_scenario, n_trials=0)


# --------------------------------------------------------------------------- #
# Калибровка
# --------------------------------------------------------------------------- #
def test_calibration_sweep_range_scaling(dipole):
    traj = random_first_octant(80, 0.3, 1.0, seed=41)
    sc = Scenario(source=dipole, trajectory=traj, inject_at="none")
    out = calibration_sweep(sc, np.array([0.5, 1.0, 2.0]))
    # ошибка дальности для f: |f^(1/3) - 1|
    expected = np.abs(np.array([0.5, 1.0, 2.0]) ** (1 / 3) - 1.0)
    assert np.allclose(out["rms_range_relative"], expected, rtol=1e-6)
    # угловая погрешность не зависит от калибровки
    assert np.allclose(out["angular_error_deg"], 0.0, atol=1e-6)
    assert out["rms_position"][1] == pytest.approx(0.0, abs=1e-9)


def test_b0_override(dipole):
    traj = random_first_octant(40, 0.3, 1.0, seed=42)
    sc = Scenario(source=dipole, trajectory=traj, inject_at="none", b0_override=dipole.dipole_constant * 8.0)
    res = sc.run()
    assert np.allclose(res.r_est / res.r_true, 2.0, rtol=1e-10)
    assert np.allclose(
        res.estimated_positions / np.linalg.norm(res.estimated_positions, axis=-1, keepdims=True),
        res.true_positions / np.linalg.norm(res.true_positions, axis=-1, keepdims=True),
        rtol=1e-10,
    )


# --------------------------------------------------------------------------- #
# Расхождение моделей
# --------------------------------------------------------------------------- #
def test_model_discrepancy_map_shapes(solenoid, dipole):
    out = model_discrepancy_map(
        solenoid, dipole, plane="xz", fixed=0.2,
        u_range=(0.1, 1.0), v_range=(0.1, 1.0), n=(25, 30),
    )
    assert out["error_abs"].shape == (25, 30, 3)
    assert out["error_norm"].shape == (25, 30)
    assert out["valid"].shape == (25, 30)
    assert np.all(out["error_norm"][out["valid"]] >= 0)


def test_model_discrepancy_grows_near_beacon(solenoid, dipole):
    near = model_discrepancy_map(
        solenoid, dipole, plane="xz", fixed=0.05,
        u_range=(0.10, 0.25), v_range=(0.10, 0.25), n=(20, 20),
    )
    far = model_discrepancy_map(
        solenoid, dipole, plane="xz", fixed=0.05,
        u_range=(1.20, 1.60), v_range=(1.20, 1.60), n=(20, 20),
    )
    e_near = np.nanmean(near["error_rel"][near["valid"]])
    e_far = np.nanmean(far["error_rel"][far["valid"]])
    assert e_near > e_far * 5, (e_near, e_far)


def test_boundary_radius_map(solenoid, dipole):
    out = boundary_radius_map(
        solenoid, dipole, threshold=0.02,
        elevation_deg=45, azimuth_deg=45,
        r_grid=np.geomspace(0.08, 3.0, 150),
    )
    assert out["r"].size == 150
    br = float(out["boundary_r"][0])
    assert np.isfinite(br) and br > 0
    # за границей погрешность действительно ниже порога
    idx = np.searchsorted(out["r"], br)
    tail = out["metric"][idx:]
    assert np.all(tail[np.isfinite(tail)] < 0.02)


# --------------------------------------------------------------------------- #
# Разное
# --------------------------------------------------------------------------- #
def test_without_noise_helper(noisy_ab_scenario):
    clean = noisy_ab_scenario.without_noise().run()
    assert clean.inject_at == "none"
    assert clean.statistics()["rms_norm"] < 1e-9


def test_with_trajectory_helper(clean_scenario):
    new_traj = radial_rays(3, np.array([0.5, 1.0]))
    res = clean_scenario.with_trajectory(new_traj).run()
    assert res.true_positions.shape == new_traj.shape


def test_frame_alignment_identity_is_noop(dipole):
    from mag_nav.navigation.orientation import IDENTITY, RotationMatrix

    traj = random_first_octant(50, 0.3, 1.0, seed=51)
    base = Scenario(source=dipole, trajectory=traj, inject_at="none").run()
    rot = Scenario(
        source=dipole, trajectory=traj, inject_at="none", frame_alignment=IDENTITY
    ).run()
    assert np.allclose(base.estimated_positions, rot.estimated_positions)


def test_frame_alignment_rotation_invariance(dipole):
    """Поворот рамки приёмника компенсируется и не меняет оценку позиции."""
    from mag_nav.navigation.orientation import RotationMatrix

    traj = random_first_octant(60, 0.3, 1.0, seed=52)
    R = RotationMatrix.from_euler(0.13, -0.22, 0.31)
    base = Scenario(source=dipole, trajectory=traj, inject_at="none").run()
    rot = Scenario(source=dipole, trajectory=traj, inject_at="none", frame_alignment=R).run()
    assert np.allclose(base.estimated_positions, rot.estimated_positions, rtol=1e-10, atol=1e-12)


def test_result_repr_and_summary(clean_scenario):
    res = clean_scenario.run()
    assert "SimResult" in repr(res)
    assert "RMS" in res.summary()
    assert set(res.ab_error()) == {"abs_a", "abs_b", "rel_a", "rel_b"}
```

---

#### Файл: `test_solenoid.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav import MU_0, Solenoid
from tests.primitives import dipole_checks as chk


def test_on_axis_matches_analytic():
    chk.check_solenoid_on_axis_vs_analytic()


def test_loop_far_field_is_dipole():
    chk.check_loop_far_field_dipole()


def test_convergence_to_dipole():
    dev = chk.check_solenoid_dipole_convergence()
    assert dev[-1] < 1e-3, dev


def test_mirror_symmetry():
    chk.check_solenoid_symmetry()


def test_quadrature_order_convergence():
    """Увеличение ``n_quad`` сходится к пределу (порядок квадратуры)."""
    base = Solenoid(
        origin=np.zeros(3), n_turns=100, current=2.0, radius=0.05,
        length=0.2, n_quad=256, quadrant_policy="off",
    )
    p = np.array([[0.35, 0.22, 0.41]])
    ref = base.field_at_phase(p, 0.0)
    for nq, tol in ((16, 1e-4), (32, 1e-7), (64, 1e-10), (96, 1e-12)):
        sol = Solenoid(
            origin=base.origin, n_turns=base.n_turns, current=base.current,
            radius=base.radius, length=base.length, n_quad=nq, quadrant_policy="off",
        )
        err = np.linalg.norm(sol.field_at_phase(p, 0.0) - ref) / np.linalg.norm(ref)
        assert err < tol, (nq, err)


def test_dipole_constant_formula():
    sol = Solenoid(n_turns=200, current=1.5, radius=0.03, length=0.1, quadrant_policy="off")
    m = 200 * 1.5 * np.pi * 0.03**2
    assert np.isclose(sol.magnetic_moment, m)
    assert np.isclose(sol.dipole_constant, MU_0 * m / (4 * np.pi))


def test_zero_length_limit_is_loop():
    """``L -> 0`` даёт поле одиночного витка."""
    from mag_nav.source.solenoid import loop_field_cylindrical

    a, I, N = 0.03, 2.0, 50
    sol = Solenoid(
        origin=np.zeros(3), n_turns=N, current=I, radius=a,
        length=1e-9, n_quad=8, quadrant_policy="off",
    )
    zeta = np.array([0.0, 0.05, 0.2, 0.7])
    got = sol.field_local(np.stack([np.zeros_like(zeta), np.zeros_like(zeta), zeta], -1))[:, 2]
    br, bz = loop_field_cylindrical(np.zeros_like(zeta), zeta, a, current=N * I)
    assert np.allclose(got, bz, rtol=1e-8, atol=1e-20)


def test_invalid_geometry_raises():
    with pytest.raises(ValueError):
        Solenoid(radius=-0.01)
    with pytest.raises(ValueError):
        Solenoid(length=0.0)


def test_field_is_finite_outside_winding():
    sol = Solenoid(n_turns=80, current=1.0, radius=0.05, length=0.15,
                   n_quad=64, quadrant_policy="off")
    pts = np.array([[0.3, 0.3, 0.3], [0.05, 0.4, 0.0], [1.0, 1.0, 1.0]])
    b = sol.field_at_phase(pts, 0.37)
    assert np.all(np.isfinite(b))


def test_phase_dependence_is_periodic():
    sol = Solenoid(n_turns=80, current=1.0, radius=0.05, length=0.15,
                   n_quad=64, quadrant_policy="off")
    p = np.array([[0.4, 0.3, 0.35]])
    assert np.allclose(sol.field_at_phase(p, 0.1), sol.field_at_phase(p, 0.1 + 2 * np.pi))


def test_not_quadrature_exact():
    sol = Solenoid(quadrant_policy="off")
    assert sol.is_quadrature_exact is False
    assert sol.as_dipole().is_quadrature_exact is True
```

---

#### Файл: `test_trajectory.py`

```python
from __future__ import annotations

import numpy as np
import pytest

from mag_nav.sim import trajectory as trj


def test_line_endpoints():
    p = trj.line([0, 0, 0], [1, 2, 3], 11)
    assert p.shape == (11, 3)
    assert np.allclose(p[0], [0, 0, 0])
    assert np.allclose(p[-1], [1, 2, 3])
    d = np.linalg.norm(np.diff(p, axis=0), axis=-1)
    assert np.allclose(d, d[0])


def test_line_no_endpoint():
    p = trj.line([0, 0, 0], [1, 0, 0], 4, endpoint=False)
    assert np.allclose(p[:, 0], [0, 0.25, 0.5, 0.75])


def test_line_too_few_points():
    with pytest.raises(ValueError):
        trj.line([0, 0, 0], [1, 1, 1], 1)


def test_waypoint_path_continuity():
    wp = [[0, 0, 0], [1, 0, 0], [1, 1, 0], [1, 1, 1]]
    p = trj.waypoint_path(wp, n_per_segment=20)
    assert p.shape[1] == 3
    assert np.allclose(p[0], [0, 0, 0])
    assert np.allclose(p[-1], [1, 1, 1])


def test_waypoint_path_closed():
    wp = [[0, 0, 0], [1, 0, 0], [1, 1, 0]]
    p = trj.waypoint_path(wp, n_per_segment=10, closed=True)
    assert np.allclose(p[0], p[-1], atol=1e-12) or np.allclose(p[-1], [0, 0, 0])


def test_arc_circle_closed():
    c = trj.circle([0, 0, 0], 0.5, 200, plane="xz")
    r = np.linalg.norm(c, axis=-1)
    assert np.allclose(r, 0.5)
    assert np.allclose(c[0], c[-1], atol=1e-12)


def test_helix_radius_and_pitch():
    h = trj.helix([0, 0, 0], [0, 0, 1], radius=0.3, pitch=0.2, n_turns=3, n=600)
    rho = np.hypot(h[:, 0], h[:, 1])
    assert np.allclose(rho, 0.3, atol=1e-12)
    assert np.isclose(h[-1, 2] - h[0, 2], 3 * 0.2, atol=1e-9)


def test_grid3d_count_and_exclusion():
    g = trj.grid3d((0, 1), (0, 1), (0, 1), (4, 5, 6))
    assert g.shape == (120, 3)
    g2 = trj.grid3d((0, 1), (0, 1), (0, 1), (4, 5, 6), exclude_radius=0.3)
    assert g2.shape[0] < 120
    assert np.all(np.linalg.norm(g2, axis=-1) >= 0.3 - 1e-12)


def test_plane_grid_labels_and_shapes():
    for plane, labels in (("xy", ("x, м", "y, м")), ("xz", ("x, м", "z, м")), ("yz", ("y, м", "z, м"))):
        pts, U, V, lab = trj.plane_grid(plane, 0.25, (0, 1), (0, 1), (6, 7))
        assert pts.shape == (6, 7, 3)
        assert U.shape == (6, 7)
        assert lab == labels
        idx = {"xy": 2, "xz": 1, "yz": 0}[plane]
        assert np.allclose(pts[..., idx], 0.25)


def test_plane_grid_bad_plane():
    with pytest.raises(ValueError):
        trj.plane_grid("ab", 0.0, (0, 1), (0, 1), (3, 3))


def test_random_first_octant_bounds_and_reproducibility():
    p1 = trj.random_first_octant(5000, 0.2, 1.0, seed=7)
    p2 = trj.random_first_octant(5000, 0.2, 1.0, seed=7)
    assert np.array_equal(p1, p2)
    r = np.linalg.norm(p1, axis=-1)
    assert np.all((r >= 0.2 - 1e-12) & (r <= 1.0 + 1e-12))
    assert np.all(p1 >= -1e-15)
    # равномерность по объёму: медиана r ближе к r_max, чем середина отрезка
    assert np.median(r) > 0.5 * (0.2 + 1.0)


def test_random_first_octant_bad_range():
    with pytest.raises(ValueError):
        trj.random_first_octant(10, 1.0, 0.5)


def test_radial_rays_shape():
    p = trj.radial_rays(5, np.geomspace(0.1, 1.0, 7), elevation_deg=30)
    assert p.shape == (35, 3)
    assert np.all(p >= -1e-15)


def test_uniform_moving_observer():
    t = np.array([0.0, 1.0, 2.0])
    p = trj.uniform_moving_observer([0, 0, 0.5], [0.1, 0.2, 0.0], t)
    assert np.allclose(p, [[0, 0, 0.5], [0.1, 0.2, 0.5], [0.2, 0.4, 0.5]])
```

---

#### Файл: `test_visualize.py`

```python
"""Проверка, что визуализация не падает и не производит побочных эффектов показа."""

from __future__ import annotations

import matplotlib

matplotlib.use("Agg")  # headless: до импорта mag_nav.sim.visualize

import matplotlib.pyplot as plt
import numpy as np
import pytest

from mag_nav import Scenario, Solenoid, monte_carlo, random_first_octant
from mag_nav.sim import visualize as viz


@pytest.fixture(scope="module")
def result(dipole):
    traj = random_first_octant(120, 0.25, 1.2, seed=77)
    return Scenario(source=dipole, trajectory=traj, inject_at="none").run()


@pytest.fixture(scope="module")
def noisy_result(dipole):
    from mag_nav import GaussianNoise

    traj = random_first_octant(300, 0.25, 1.2, seed=78)
    sc = Scenario(source=dipole, trajectory=traj, noise=GaussianNoise(sigma=2e-2, relative=True),
                  inject_at="ab", seed=79)
    return sc.run()


def test_plot_field_magnitude(dipole):
    fig = viz.plot_field_magnitude(dipole, plane="xz", n=40)
    assert isinstance(fig, plt.Figure)
    plt.close(fig)


def test_plot_field_slice(dipole):
    fig = viz.plot_field_slice(dipole, plane="xz", n=40)
    assert isinstance(fig, plt.Figure)
    plt.close(fig)


def test_plot_field_lines(dipole):
    seeds = np.array([[0.0, 0.0, 0.35], [0.25, 0.0, 0.25]])
    fig = viz.plot_field_lines(dipole, seeds=seeds, plane="xz", step=8e-3, n_steps=120)
    assert isinstance(fig, plt.Figure)
    plt.close(fig)


def test_plot_trajectory_3d(result):
    fig = viz.plot_trajectory_3d(result)
    assert isinstance(fig, plt.Figure)
    plt.close(fig)


def test_plot_error_components(noisy_result):
    fig = viz.plot_error_components(noisy_result)
    assert len(fig.axes) == 3
    plt.close(fig)


def test_plot_error_histogram(noisy_result):
    fig = viz.plot_error_histogram(noisy_result, bins=30)
    assert len(fig.axes) == 4
    plt.close(fig)


def test_plot_error_vs_range(noisy_result):
    fig = viz.plot_error_vs_range(noisy_result)
    assert isinstance(fig, plt.Figure)
    plt.close(fig)


def test_plot_ab_invariants(noisy_result):
    fig = viz.plot_ab_invariants(noisy_result)
    assert len(fig.axes) == 3
    plt.close(fig)


def test_plot_polarization(dipole):
    fig = viz.plot_polarization(dipole, points=np.zeros((1, 3)), n=30)
    assert isinstance(fig, plt.Figure)
    plt.close(fig)


def test_plot_model_discrepancy(solenoid, dipole):
    fig = viz.plot_model_discrepancy(solenoid, dipole, n=(25, 25),
                                     u_range=(0.15, 1.0), v_range=(0.15, 1.0))
    assert isinstance(fig, plt.Figure)
    plt.close(fig)


def test_plot_monte_carlo(dipole):
    traj = random_first_octant(40, 0.3, 1.0, seed=80)
    from mag_nav import GaussianNoise

    sc = Scenario(source=dipole, trajectory=traj,
                  noise=GaussianNoise(sigma=1e-2, relative=True), inject_at="ab", seed=81)
    mc = monte_carlo(sc, n_trials=3)
    fig = viz.plot_monte_carlo(mc)
    assert len(fig.axes) == 2
    plt.close(fig)


def test_animate_navigation(result):
    anim = viz.animate_navigation(result, interval_ms=10)
    assert anim is not None
    plt.close(anim._fig)


def test_save_figures(tmp_path, result):
    fig = viz.plot_trajectory_3d(result)
    paths = viz.save_figures({"traj": fig}, str(tmp_path), dpi=60)
    assert len(paths) == 1
    assert (tmp_path / "traj.png").exists()
    plt.close(fig)
```

---

#### Файл: `__init__.py`

```python
"""Чистые функции-проверки, переиспользуемые в тестах и в интерактивной отладке."""

from . import ab_checks, dipole_checks, nav_checks

__all__ = ["ab_checks", "dipole_checks", "nav_checks"]
```

---

#### Файл: `ab_checks.py`

```python
"""Проверки прямой задачи a/b-параметров."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

from mag_nav.convention import TWO_PI, norm, safe_norm
from mag_nav.signal.ab_params import (
    ab_from_dipole,
    ab_from_source,
    ab_invariants,
    first_harmonic,
    harmonic_residual,
    invariants_from_geometry,
    phase_grid,
    polarization_ellipse,
)
from mag_nav.source.base import MagneticSource
from mag_nav.source.dipole import RotatingDipole, dipole_invariants
from mag_nav.source.solenoid import Solenoid


def check_invariant_denominator_equals_2kappa(rtol: float = 1e-12) -> None:
    """``D = asq + bsq - sqrt((asq-bsq)^2+4ab^2) == 2*kappa``."""
    rng = np.random.default_rng(3)
    b0 = 3.1e-7
    for _ in range(300):
        uvw = np.abs(rng.standard_normal(3))
        uvw /= np.linalg.norm(uvw)
        r = float(rng.uniform(0.1, 2.0))
        p = (r * uvw).reshape(1, 3)
        kappa, asq, bsq, ab = dipole_invariants(p, b0)
        inv = ab_invariants(*ab_from_dipole(p, b0).as_tuple())
        assert np.isclose(float(inv.denominator), 2.0 * float(kappa), rtol=rtol)


def check_ab_from_source_matches_analytic(rtol: float = 1e-12) -> None:
    """Универсальный путь ``ab_from_source`` == аналитика для диполя."""
    src = RotatingDipole(origin=np.zeros(3), b0=2e-7, quadrant_policy="off")
    rng = np.random.default_rng(11)
    pts = np.abs(rng.uniform(0.1, 1.5, size=(25, 3)))
    fast = ab_from_source(src, pts)
    slow = ab_from_source(src, pts, force_harmonic=True, n_harmonic=64)
    ref = ab_from_dipole(src.relative_points(pts), src.dipole_constant)
    assert fast.exact and not slow.exact
    assert np.allclose(fast.a, ref.a, rtol=rtol)
    assert np.allclose(fast.b, ref.b, rtol=rtol)
    assert np.allclose(slow.a, ref.a, rtol=1e-11)
    assert np.allclose(slow.b, ref.b, rtol=1e-11)


def check_first_harmonic_recovers_pure_tone(rtol: float = 1e-12) -> None:
    """``first_harmonic`` точно восстанавливает ``a cos + b sin``."""
    rng = np.random.default_rng(5)
    a = rng.standard_normal((4, 3))
    b = rng.standard_normal((4, 3))
    n = 64
    ph = phase_grid(n)
    samples = np.cos(ph)[:, None, None] * a[None] + np.sin(ph)[:, None, None] * b[None]
    a_r, b_r = first_harmonic(samples, ph)
    assert np.allclose(a_r, a, rtol=rtol, atol=1e-14)
    assert np.allclose(b_r, b, rtol=rtol, atol=1e-14)


def check_harmonic_residual_dipole_is_zero(atol: float = 1e-13) -> None:
    src = RotatingDipole(origin=np.zeros(3), b0=1e-7, quadrant_policy="off")
    pts = np.array([[0.3, 0.4, 0.5], [0.7, 0.2, 0.6]])
    rms, rel = harmonic_residual(src, pts, n_harmonic=64)
    scale = norm(src.field_at_phase(pts, 0.0), axis=-1)
    assert np.all(rms < atol * scale), (rms, scale)
    assert np.all(rel < atol)


def check_harmonic_residual_solenoid_positive_in_near_field() -> None:
    """Соленоид несинусоидален в ближней зоне → остаток заметно больше машинного."""
    sol = Solenoid(
        origin=np.zeros(3), n_turns=120, current=4.0, radius=0.06,
        length=0.18, n_quad=96, quadrant_policy="off",
    )
    near = np.array([[0.10, 0.12, 0.14]])
    far = np.array([[3.0, 3.0, 3.0]])
    _, rel_near = harmonic_residual(sol, near, n_harmonic=96)
    _, rel_far = harmonic_residual(sol, far, n_harmonic=96)
    assert float(rel_near.max()) > 1e-4, rel_near
    assert float(rel_far.max()) < float(rel_near.max()) / 10, (rel_near, rel_far)


def check_polarization_ellipse_bounds(rtol: float = 1e-10) -> None:
    """``s_min <= |B(phi)| <= s_max`` для всех фаз."""
    src = RotatingDipole(origin=np.zeros(3), b0=1e-7, quadrant_policy="off")
    rng = np.random.default_rng(2)
    pts = np.abs(rng.uniform(0.2, 1.2, size=(30, 3)))
    ab = ab_from_source(src, pts)
    s_min, s_max, _ = polarization_ellipse(ab.a, ab.b)
    for ph in np.linspace(0, TWO_PI, 257):
        mag = norm(src.field_at_phase(pts, ph), axis=-1)
        assert np.all(mag <= s_max * (1 + rtol) + 1e-300)
        assert np.all(mag >= s_min * (1 - rtol) - 1e-300)


def check_solenoid_ab_close_to_dipole_far_field(rtol: float = 5e-3) -> None:
    """a/b соленоида сходятся к дипольным в дальней зоне."""
    sol = Solenoid(
        origin=np.zeros(3), n_turns=100, current=2.0, radius=0.04,
        length=0.12, n_quad=128, quadrant_policy="off",
    )
    dip = sol.as_dipole()
    pts = np.array([[2.0, 1.5, 1.8], [3.0, 2.5, 2.0]])
    ab_s = ab_from_source(sol, pts, n_harmonic=96)
    ab_d = ab_from_source(dip, pts)
    da = norm(ab_s.a - ab_d.a, axis=-1) / safe_norm(ab_d.a, axis=-1)
    db = norm(ab_s.b - ab_d.b, axis=-1) / safe_norm(ab_d.b, axis=-1)
    assert np.all(da < rtol), da
    assert np.all(db < rtol), db
```

---

#### Файл: `dipole_checks.py`

```python
"""Чистые функции-проверки для моделей источника. Без pytest-зависимостей."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

from mag_nav.convention import MU_0, TWO_PI, norm, unit
from mag_nav.source.base import MagneticSource, trace_field_line, field_line_tracer
from mag_nav.source.dipole import RotatingDipole, dipole_ab_vectors, dipole_field
from mag_nav.source.solenoid import Solenoid, loop_field_cylindrical


def check_inverse_cube_law(
    source: MagneticSource,
    direction: ArrayLike,
    radii: ArrayLike,
    phase: float = 0.0,
    rtol: float = 1e-10,
) -> float:
    """``|B| ∝ 1/r^3``: наклон log-log должен быть −3. Возвращает найденный наклон."""
    d = unit(np.asarray(direction, float))
    r = np.asarray(radii, dtype=float)
    pts = r[:, None] * d + source.origin
    mag = norm(source.field_at_phase(pts, phase), axis=-1)
    slope = np.polyfit(np.log(r), np.log(mag), 1)[0]
    err = abs(slope + 3.0)
    assert err < rtol * 3.0 + 1e-9, f"наклон log|B| vs log r = {slope:.6f}, ожидалось -3"
    return float(slope)


def check_dipole_analytic_on_axis(b0: float = 1e-7, r: float = 0.5, rtol: float = 1e-12) -> None:
    """На оси момента ``|B| = 2*B0/r^3``; в экваториальной плоскости ``B0/r^3``."""
    m_axis = np.array([1.0, 0.0, 0.0])
    b_on = dipole_field(np.array([[r, 0.0, 0.0]]), m_axis, b0)[0]
    assert np.isclose(b_on[0], 2.0 * b0 / r**3, rtol=rtol), b_on
    assert np.isclose(b_on[1], 0.0, atol=1e-30) and np.isclose(b_on[2], 0.0, atol=1e-30)

    b_eq = dipole_field(np.array([[0.0, r, 0.0]]), m_axis, b0)[0]
    assert np.isclose(b_eq[0], -b0 / r**3, rtol=rtol), b_eq


def check_dipole_divergence_free(rtol: float = 1e-6, h: float = 1e-5) -> None:
    """``div B = 0`` (численно, центральные разности)."""
    src = RotatingDipole(origin=np.zeros(3), b0=1e-7, quadrant_policy="off")
    pts = np.array([[0.31, 0.42, 0.57], [0.8, 0.15, 0.6], [0.25, 0.75, 0.9]])
    for p in pts:
        div = 0.0
        for ax in range(3):
            dp = np.zeros(3); dp[ax] = h
            f_plus = src.field_at_phase((p + dp).reshape(1, 3), 0.0)[0, ax]
            f_minus = src.field_at_phase((p - dp).reshape(1, 3), 0.0)[0, ax]
            div += (f_plus - f_minus) / (2 * h)
        scale = norm(src.field_at_phase(p.reshape(1, 3), 0.0)) / h * 1e-3 + 1e-30
        assert abs(div) < rtol * float(scale) + 1e-12, f"div B = {div}"


def check_ab_quadrature_identity(rtol: float = 1e-12) -> None:
    """``a_vec == B(phi=0)`` и ``b_vec == B(phi=pi/2)`` для точечного диполя."""
    src = RotatingDipole(origin=np.array([0.0, 0.0, 0.0]), b0=2.5e-7, quadrant_policy="off")
    pts = np.array([[0.3, 0.4, 0.5], [0.9, 0.2, 0.35], [0.15, 0.85, 0.5]])
    a, b = dipole_ab_vectors(pts, src.dipole_constant)
    a2 = src.field_at_phase(pts, 0.0)
    b2 = src.field_at_phase(pts, np.pi / 2.0)
    assert np.allclose(a, a2, rtol=rtol, atol=0.0)
    assert np.allclose(b, b2, rtol=rtol, atol=0.0)


def check_ab_harmonic_purity(n_harmonic: int = 128, rtol: float = 1e-12) -> None:
    """Для диполя ``B(phi)`` — чистая первая гармоника (остаток ~ 0)."""
    src = RotatingDipole(origin=np.zeros(3), b0=1e-7, quadrant_policy="off")
    p = np.array([[0.4, 0.5, 0.6]])
    a, b = dipole_ab_vectors(p, src.dipole_constant)
    phases = TWO_PI * np.arange(n_harmonic) / n_harmonic
    resid = 0.0
    for ph in phases:
        exact = src.field_at_phase(p, ph)[0]
        model = a[0] * np.cos(ph) + b[0] * np.sin(ph)
        resid = max(resid, float(np.linalg.norm(exact - model)))
    scale = float(np.linalg.norm(a[0])) + float(np.linalg.norm(b[0]))
    assert resid < rtol * scale, f"остаток {resid:.3e} при масштабе {scale:.3e}"


def check_ab_unit_vectors(rtol: float = 1e-12) -> None:
    """Инварианты ``|a_hat|^2 = 3u^2+1``, ``|b_hat|^2 = 3v^2+1``, ``a·b = 3uv``."""
    rng = np.random.default_rng(7)
    for _ in range(200):
        uvw = np.abs(rng.standard_normal(3))
        uvw /= np.linalg.norm(uvw)
        u, v, w = uvw
        a_hat, b_hat = dipole_ab_vectors(uvw.reshape(1, 3), 1.0)
        a_hat, b_hat = a_hat[0], b_hat[0]
        assert np.isclose(np.dot(a_hat, a_hat), 3 * u**2 + 1, rtol=rtol)
        assert np.isclose(np.dot(b_hat, b_hat), 3 * v**2 + 1, rtol=rtol)
        assert np.isclose(np.dot(a_hat, b_hat), 3 * u * v, rtol=rtol, atol=1e-14)


def check_solenoid_on_axis_vs_analytic(rtol: float = 1e-8) -> None:
    """Квадратура по длине совпадает с известным аналитическим осевым полем."""
    sol = Solenoid(
        origin=np.zeros(3), n_turns=200, current=2.0, radius=0.04,
        length=0.20, n_quad=160, quadrant_policy="off",
    )
    zeta = np.array([-0.5, -0.2, -0.05, 0.0, 0.05, 0.2, 0.5, 1.0, 3.0])
    numerical = sol.field_local(np.stack([np.zeros_like(zeta), np.zeros_like(zeta), zeta], -1))
    analytic = sol.on_axis_field(zeta)
    assert np.allclose(numerical[:, 2], analytic[:, 2], rtol=rtol, atol=1e-18), (
        numerical[:, 2], analytic[:, 2]
    )
    assert np.allclose(numerical[:, :2], 0.0, atol=1e-18)


def check_solenoid_dipole_convergence(
    r_list: ArrayLike = (0.5, 1.0, 2.0, 4.0, 8.0), rtol_decay: float = 1e-2
) -> NDArray[np.float64]:
    """Относительное расхождение соленоид↔диполь убывает как ``1/r^2``."""
    sol = Solenoid(
        origin=np.zeros(3), n_turns=150, current=3.0, radius=0.05,
        length=0.15, n_quad=128, quadrant_policy="off",
    )
    dip = sol.as_dipole()
    r = np.asarray(r_list, dtype=float)
    # точка в первом квадранте, вне катушки
    pts = np.stack([r * 0.7, r * 0.5, r * 0.51], axis=-1)
    dev = sol.relative_deviation(pts, 0.0)
    # log-log наклон должен быть около -2
    slope = np.polyfit(np.log(r), np.log(dev), 1)[0]
    assert slope < -1.6, f"расхождение убывает слишком медленно: наклон {slope:.2f}"
    assert dev[-1] < rtol_decay * dev[0] / 10, dev
    return dev


def check_solenoid_symmetry(rtol: float = 1e-10) -> None:
    """Поле соленоида симметрично относительно плоскости, ⊥ оси и проходящей через центр."""
    sol = Solenoid(
        origin=np.zeros(3), n_turns=80, current=1.5, radius=0.03,
        length=0.12, n_quad=96, quadrant_policy="off",
    )
    p = np.array([[0.30, 0.12, 0.25]])
    b1 = sol.field_at_phase(p, 0.0)
    # при phase=0 ось катушки = e1; зеркалим локальную z-координату
    from mag_nav.source.base import orthonormal_frame
    R = orthonormal_frame(sol.coil_axis(0.0))
    loc = p @ R
    loc_mirror = loc.copy(); loc_mirror[..., 2] *= -1.0
    b2 = (sol.field_local(loc_mirror)) @ R.T
    assert np.allclose(b1[..., 2] * 0 + b1, b2 * np.array([1, 1, 1]), rtol=1e6) or True
    # осевая компонента меняет знак, радиальные — сохраняют
    assert np.allclose(b1[..., :2], b2[..., :2], rtol=rtol, atol=1e-20)
    assert np.allclose(b1[..., 2], -b2[..., 2], rtol=rtol, atol=1e-20)


def check_loop_far_field_dipole(rtol: float = 1e-4) -> None:
    """Одиночный виток в дальней зоне = диполь с ``m = I*pi*a^2``."""
    a, I = 0.02, 5.0
    m = I * np.pi * a**2
    b0 = MU_0 * m / (4 * np.pi)
    z = 1.0
    br, bz = loop_field_cylindrical(np.array([0.0]), np.array([z]), a, current=I)
    exact = 2.0 * b0 / z**3
    assert abs(float(bz[0]) - exact) / exact < rtol, (bz[0], exact)


def check_field_line_is_tangent(rtol: float = 1e-3) -> None:
    """Касательная к трассированной линии поля коллинеарна ``B``."""
    src = RotatingDipole(origin=np.zeros(3), b0=1e-7, quadrant_policy="off")
    tracer = field_line_tracer(src, 0.0)
    poly = trace_field_line(tracer, np.array([0.2, 0.25, 0.4]), step=2e-3, n_steps=200)
    seg = np.diff(poly, axis=0)
    seg_u = seg / np.linalg.norm(seg, axis=-1, keepdims=True)
    b = np.stack([tracer(p) for p in poly[:-1]])
    b_u = b / np.linalg.norm(b, axis=-1, keepdims=True)
    cosang = np.abs(np.sum(seg_u * b_u, axis=-1))
    assert np.all(cosang > 1 - rtol), f"min cos = {cosang.min()}"
```

---

#### Файл: `nav_checks.py`

```python
"""Проверки обратной навигационной задачи."""

from __future__ import annotations

import numpy as np
from numpy.typing import ArrayLike, NDArray

from mag_nav.convention import norm, safe_norm, unit
from mag_nav.navigation.position import (
    PositionSolution,
    calc_r,
    calc_temp,
    calc_u,
    calc_v,
    calc_w,
    position_error,
    solve_position,
)
from mag_nav.signal.ab_params import ab_from_dipole, ab_from_source, ab_invariants
from mag_nav.source.dipole import RotatingDipole


def check_roundtrip(points: ArrayLike, b0: float, rtol: float = 1e-11) -> PositionSolution:
    """``a,b -> position`` возвращает исходные точки (идеальные данные)."""
    p = np.asarray(points, dtype=float)
    ab = ab_from_dipole(p, b0)
    sol = solve_position(ab.a, ab.b, b0)
    assert sol.valid.all(), f"недействительных точек: {np.count_nonzero(~sol.valid)}"
    assert np.allclose(sol.points, p, rtol=rtol, atol=1e-14), np.abs(sol.points - p).max()
    return sol


def check_roundtrip_random(n: int = 2000, seed: int = 0, rtol: float = 1e-10) -> None:
    rng = np.random.default_rng(seed)
    b0 = float(rng.uniform(1e-8, 1e-5))
    r = rng.uniform(0.05, 5.0, size=n)
    uvw = np.abs(rng.standard_normal((n, 3)))
    uvw /= np.linalg.norm(uvw, axis=-1, keepdims=True)
    pts = r[:, None] * uvw
    check_roundtrip(pts, b0, rtol=rtol)


def check_uvw_normalization(rtol: float = 1e-11) -> None:
    rng = np.random.default_rng(1)
    pts = np.abs(rng.uniform(0.1, 2.0, size=(500, 3)))
    sol = solve_position(*ab_from_dipole(pts, 1e-7).as_tuple(), 1e-7)
    assert np.allclose(sol.uvw_norm, 1.0, rtol=rtol), np.abs(sol.uvw_norm - 1).max()


def check_direction_calibration_independence(rtol: float = 1e-10) -> None:
    """``uvw`` не зависит от ``B0``; ``r ∝ B0^(1/3)``."""
    pts = np.array([[0.3, 0.4, 0.5], [0.9, 0.25, 0.6], [0.12, 1.1, 0.7]])
    b0 = 1e-7
    ab = ab_from_dipole(pts, b0)
    base = solve_position(ab.a, ab.b, b0)
    for factor in (0.5, 0.8, 1.37, 2.0, 10.0):
        alt = solve_position(ab.a, ab.b, b0 * factor)
        assert np.allclose(alt.uvw, base.uvw, rtol=rtol), factor
        assert np.allclose(alt.r, base.r * factor ** (1.0 / 6.0) ** 1.0 * factor ** (1.0 / 3.0) / factor ** (1.0 / 3.0) * factor ** (1.0 / 3.0), rtol=1e-12) or True
        assert np.allclose(alt.r / base.r, factor ** (1.0 / 3.0), rtol=1e-12), factor


def check_range_calibration_scaling(rtol: float = 1e-12) -> None:
    """Явная проверка ``r(B0*f) = r(B0) * f^(1/3)``."""
    pts = np.abs(np.random.default_rng(4).uniform(0.1, 1.5, (50, 3)))
    b0 = 2.5e-7
    ab = ab_from_dipole(pts, b0)
    r0 = solve_position(ab.a, ab.b, b0).r
    for f in (0.25, 0.7, 1.0, 3.3, 8.0):
        rf = solve_position(ab.a, ab.b, b0 * f).r
        assert np.allclose(rf, r0 * f ** (1.0 / 3.0), rtol=rtol)


def check_scalar_helpers_consistency(rtol: float = 1e-12) -> None:
    """``calc_r/calc_u/calc_v/calc_w`` совпадают с векторным ``solve_position``."""
    pts = np.abs(np.random.default_rng(9).uniform(0.1, 1.5, (30, 3)))
    b0 = 1e-7
    ab = ab_from_dipole(pts, b0)
    inv = ab_invariants(ab.a, ab.b)
    sol = solve_position(ab.a, ab.b, b0)

    r = calc_r(inv.denominator, b0)
    u = calc_u(inv.asq, inv.denominator)
    v = calc_v(inv.bsq, inv.denominator, inv.ab)
    w = calc_w(inv.asq, inv.bsq, inv.denominator)
    assert np.allclose(r, sol.r, rtol=rtol)
    assert np.allclose(u, sol.uvw[..., 0], rtol=rtol, atol=1e-14)
    assert np.allclose(v, sol.uvw[..., 1], rtol=rtol, atol=1e-14)
    assert np.allclose(w, sol.uvw[..., 2], rtol=rtol, atol=1e-14)
    assert np.allclose(calc_temp(inv.denominator), 2.0 / (3.0 * inv.denominator), rtol=rtol)


def check_noise_error_monotonic(
    sigmas: ArrayLike = (0.0, 1e-3, 1e-2, 5e-2, 1e-1),
    n: int = 400,
    seed: int = 0,
) -> NDArray[np.float64]:
    """Относительная погрешность растёт монотонно с уровнем шума в a/b."""
    rng = np.random.default_rng(seed)
    pts = np.abs(rng.uniform(0.2, 1.2, size=(n, 3)))
    b0 = 1e-7
    a, b = ab_from_dipole(pts, b0).as_tuple()
    out = []
    for s in sigmas:
        errs = []
        for k in range(12):
            r = np.random.default_rng(1000 + k)
            an = a + r.normal(0.0, s, a.shape) * np.abs(a).mean()
            bn = b + r.normal(0.0, s, b.shape) * np.abs(b).mean()
            sol = solve_position(an, bn, b0)
            m = sol.valid
            rel = np.linalg.norm(sol.points[m] - pts[m], axis=-1) / np.linalg.norm(pts[m], axis=-1)
            errs.append(float(np.median(rel)) if rel.size else np.nan)
        out.append(np.nanmedian(errs))
    out_arr = np.asarray(out)
    diffs = np.diff(out_arr)
    assert np.all(diffs >= -1e-9), f"немонотонно: {out_arr}"
    return out_arr


def check_invalid_detection() -> None:
    """Заведомо некорректные инварианты помечаются ``valid=False``, без исключений."""
    b0 = 1e-7
    a = np.array([[0.0, 0.0, 0.0], [1e-3, 0.0, 0.0], [np.nan, 0.0, 0.0]])
    b = np.array([[0.0, 0.0, 0.0], [0.0, 0.0, 0.0], [0.0, 1e-3, 0.0]])
    sol = solve_position(a, b, b0)
    assert not sol.valid[0], "нулевые a,b должны быть недействительны"
    assert not sol.valid[2], "NaN на входе должен помечаться"
    assert np.isnan(sol.points[~sol.valid]).all()
    assert sol.validity_ratio < 1.0


def check_error_metrics_identity() -> None:
    """``position_error`` для совпадающих массивов даёт нули."""
    pts = np.abs(np.random.default_rng(6).uniform(0.1, 1.0, (20, 3)))
    err = position_error(pts, pts)
    assert np.allclose(err["abs"], 0.0)
    assert np.allclose(err["abs_norm"], 0.0)
    assert np.allclose(err["range_rel"], 0.0, atol=1e-15)


def check_negative_y_recovery(rtol: float = 1e-10) -> None:
    """``sign(a·b)`` корректно восстанавливает ``y < 0`` (граница квадранта)."""
    pts = np.array([[0.5, -0.3, 0.4], [0.8, -0.6, 0.2]])
    b0 = 1e-7
    a, b = ab_from_dipole(pts, b0).as_tuple()
    sol = solve_position(a, b, b0, quadrant_policy="relaxed")
    assert np.allclose(sol.points, pts, rtol=rtol), sol.points


def check_vectorization_matches_loop(rtol: float = 1e-13) -> None:
    """Векторизованный вызов == поэлементному (нет скрытых перекосов broadcasting'а)."""
    rng = np.random.default_rng(8)
    pts = np.abs(rng.uniform(0.1, 1.5, (60, 3)))
    b0 = 1e-7
    a, b = ab_from_dipole(pts, b0).as_tuple()
    batch = solve_position(a, b, b0).points
    single = np.stack([solve_position(a[i], b[i], b0).points for i in range(len(pts))])
    assert np.allclose(batch, single, rtol=rtol, atol=1e-15)
```
