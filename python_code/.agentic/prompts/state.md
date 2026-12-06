## Состояние репозитория

Структура репозитория:
```
.
├── mag_nav
│   ├── __init__.py
│   ├── convention.py
│   ├── ml
│   ├── navigation
│   ├── noise
│   ├── signal
│   ├── sim
│   ├── source
│   └── symbolic // <- Файл пишем сюда
├── ml_proto
│   └── catboost_info
├── pyproject.toml
├── README.md
├── scripts
│   ├── compare_flights_ml.py
│   ├── console_metrics.py
│   ├── demo.py
│   ├── out
│   ├── simple_nav.py
│   ├── simple_nav_solen.py
│   ├── simple_nav_solen_mc.py
│   ├── train_ml_corrector.py
│   └── visualize_ml_training.py
├── tests
│   ├── __init__.py
│   ├── conftest.py
│   ├── primitives
│   ├── test_ab_params.py
│   ├── test_dipole.py
│   ├── test_ml.py
│   ├── test_ml_parallel.py
│   ├── test_navigation.py
│   ├── test_noise.py
│   ├── test_optimizations.py
│   ├── test_placeholder.py
│   ├── test_recovery.py
│   ├── test_scenario.py
│   ├── test_solenoid.py
│   ├── test_trajectory.py
│   └── test_visualize.py
└── uv.lock
```
```

mag_nav
├── __init__.py
├── convention.py
├── ml
│   ├── __init__.py
│   ├── config.py
│   ├── dataset.py
│   ├── geometry.py
│   ├── metrics.py
│   ├── models.py
│   ├── preprocessing.py
│   ├── source_factory.py
│   ├── splitting.py
│   ├── training.py
│   └── visualize.py
├── navigation
│   ├── __init__.py
│   ├── orientation.py
│   └── position.py
├── noise
│   ├── __init__.py
│   ├── base.py
│   ├── composite.py
│   └── gaussian.py
├── signal
│   ├── __init__.py
│   ├── ab_params.py
│   └── recovery.py
├── sim
│   ├── __init__.py
│   ├── monte_carlo_sim.py
│   ├── scenario.py
│   ├── trajectory.py
│   └── visualize.py
├── source
│   ├── __init__.py
│   ├── base.py
│   ├── dipole.py
│   └── solenoid.py
└── symbolic // Тут пустые директории
    ├── core 
    ├── harmonics
    └── tests
```

Карта:
```

───────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────────
Git repo: ../.git with 69 files
Repo-map: using 4096 tokens, auto refresh
Warning: map-tokens > 2048 is not recommended. Too much irrelevant code can confuse LLMs.
Repo-map can't include /run/media/paoan/Shared/projects/ep/beacon/code/python_code/.agentic/prompts/coder.md
Has it been deleted from the file system but not from git?
Here are summaries of some files present in my git repository.
Do not propose changes to these files, treat them as *read-only*.
If you need to edit any of these files, ask me to *add them to the chat* first.

python_code/mag_nav/convention.py:
⋮
│class QuadrantPolicy(str, Enum):
⋮
│def as_points(points: ArrayLike) -> NDArray[np.float64]:
⋮
│def norm(vec: ArrayLike, *, axis: int = -1, keepdims: bool = False) -> NDArray[np.float64]:
⋮
│def safe_norm(vec: ArrayLike, *, axis: int = -1, keepdims: bool = False) -> NDArray[np.float64]:
⋮
│def unit(vec: ArrayLike, *, axis: int = -1) -> NDArray[np.float64]:
⋮
│def enforce_quadrant(
│    points: ArrayLike,
│    policy: QuadrantPolicy | str = QuadrantPolicy.STRICT,
│    *,
│    tol: float = 0.0,
⋮
│def broadcast_sigma(sigma: ArrayLike, shape: tuple[int, ...]) -> NDArray[np.float64]:
⋮

python_code/mag_nav/ml/config.py:
⋮
│def available_cpu_count() -> int:
⋮
│@dataclass(frozen=True)
│class MLConfig:
│    """Параметры подготовки датасета, признаков и группового разбиения.
│
│    ``n_workers=0`` означает автоматически использовать доступные CPU-ядер
│    для независимых задач генерации траекторий. Значение ``1`` отключает пул.
⋮
│    def __post_init__(self) -> None:
⋮
│@dataclass(frozen=True)
│class TrainingConfig:
│    """Параметры CatBoost и PyTorch.
│
│    ``cpu_threads=0`` оставляет библиотеке выбор по числу доступных ядер.
│    У MLP по умолчанию используется CPU; ``torch_device='cuda'`` доступен
│    без переписывания цикла обучения, если PyTorch собран с поддержкой CUDA.
⋮
│    def __post_init__(self) -> None:
⋮

python_code/mag_nav/ml/dataset.py:
⋮
│def generate_dataset(
│    *,
│    config: MLConfig | None = None,
│    n_trajectories: int = 30,
│    n_points_per_trajectory: int = 64,
│    n_beacons: int = 8,
│    r_min: float = 0.12,
│    r_max: float = 0.9,
│    relative_noise_sigma: float = 0.003,
│    n_harmonic: int = 32,
⋮

python_code/mag_nav/ml/metrics.py:
⋮
│def _summary(error: ArrayLike) -> dict[str, float]:
⋮
│def _section(title: str) -> str:
⋮
│def orientation_metrics(
│    true_moments: ArrayLike,
│    estimated_moments: ArrayLike,
⋮
│def training_diagnostics(history: pd.DataFrame) -> dict[str, Any]:
⋮
│def improvement_stats(
│    baseline_error: ArrayLike,
│    corrected_error: ArrayLike,
│    *,
│    outlier_threshold_m: float = 0.5,
⋮
│def print_report(run_dir: str | Path, *, n_bins: int = 6) -> None:
⋮

python_code/mag_nav/ml/preprocessing.py:
⋮
│def annotate_filtering(
│    frame: pd.DataFrame, config: MLConfig | None = None
│) -> tuple[pd.DataFrame, pd.DataFrame]:
│    """Добавить к каждой точке булевы флаги диагностики и вернуть отчёт.
│
│    Категории причин в отчёте могут перекрываться: один образец способен
│    одновременно содержать невалидный статус солвера и NaN/Inf. ``filter_retained``
│    — итоговая маска, вычисленная объединением всех условий.
⋮
│    def add_report(category: str, mask: np.ndarray, overlap: bool = True) -> None:
⋮

python_code/mag_nav/ml/splitting.py:
⋮
│def split_dataset(
│    aligned_rows: pd.DataFrame,
│    split_mode: str = "by_trajectory",
│    random_seed: int = 42,
⋮

python_code/mag_nav/ml/training.py:
⋮
│def run_training(
│    *,
│    ml_config: MLConfig | None = None,
│    training_config: TrainingConfig | None = None,
│    n_trajectories: int = 30,
│    n_points_per_trajectory: int = 64,
│    n_beacons: int = 8,
│    r_min: float = 0.12,
│    r_max: float = 0.9,
│    relative_noise_sigma: float = 0.003,
⋮

python_code/mag_nav/ml/visualize.py:
⋮
│def visualize_run(run_dir: str | Path) -> list[Path]:
⋮

python_code/mag_nav/navigation/orientation.py:
⋮
│@dataclass(frozen=True)
│class RotationMatrix:
│    """Матрица поворота ``(3, 3)`` (пассивное преобразование координат)."""
│
⋮
│    @classmethod
│    def from_euler(
│        cls, roll: float = 0.0, pitch: float = 0.0, yaw: float = 0.0, *, degrees: bool = False
⋮
│    @classmethod
│    def from_axis_angle(cls, axis: ArrayLike, angle: float) -> "RotationMatrix":
⋮
│    def apply(self, vec: ArrayLike) -> NDArray[np.float64]:
⋮

python_code/mag_nav/navigation/position.py:
⋮
│def calc_temp(denominator: ArrayLike) -> NDArray[np.float64]:
⋮
│def solve_position(
│    a_vec: ArrayLike,
│    b_vec: ArrayLike,
│    b0: float,
│    *,
│    tol: float = _DEFAULT_TOL,
│    uvw_tol: float = 1e-6,
│    quadrant_policy: QuadrantPolicy | str = QuadrantPolicy.RELAXED,
│    return_uvw_norm: bool = True,
⋮
│def position_error(
│    true_points: ArrayLike,
│    estimated_points: ArrayLike,
│    *,
│    relative: bool = True,
⋮

python_code/mag_nav/noise/base.py:
⋮
│class NoiseModel(ABC):
│    """Базовый контракт: ``signal -> noisy_signal``."""
│
⋮
│    def describe(self) -> str:  # pragma: no cover - косметика
⋮
│class AdditiveNoise(NoiseModel):
│    """Аддитивная помеха: ``apply(s) = s + sample(shape(s))``."""
│
│    @abstractmethod
│    def sample(
│        self,
│        shape: tuple[int, ...],
│        rng: np.random.Generator,
│        *,
│        reference: NDArray[np.float64] | None = None,
⋮
│@dataclass(frozen=True)
│class ConstantBias(AdditiveNoise):
│    """Детерминированное смещение (offset АЦП, остаточный фон).
│
│    ``bias`` может быть скаляром или вектором формы ``(3,)`` — тогда
│    смещение применяется покомпонентно к последней оси сигнала.
⋮
│    def sample(
│        self,
│        shape: tuple[int, ...],
│        rng: np.random.Generator,
│        *,
│        reference: NDArray[np.float64] | None = None,
⋮

python_code/mag_nav/noise/composite.py:
⋮
│@dataclass(frozen=True)
│class SumNoise(AdditiveNoise):
│    """Сумма независимых аддитивных помех."""
│
⋮
│    def sample(
│        self,
│        shape: tuple[int, ...],
│        rng: np.random.Generator,
│        *,
│        reference: NDArray[np.float64] | None = None,
⋮

python_code/mag_nav/noise/gaussian.py:
⋮
│@dataclass(frozen=True)
│class GaussianNoise(AdditiveNoise):
│    """Аддитивный гауссов шум.
│
│    Parameters
│    ----------
│    sigma:
│        СКП. Скаляр (одинаков по всем осям), либо массив формы ``(3,)`` /
│        ``(..., 3)`` для покомпонентного задания.
│    relative:
│        Если ``True`` — ``sigma`` трактуется как относительная величина
│        (доля от ``||signal||``).
⋮
│    def sample(
│        self,
│        shape: tuple[int, ...],
│        rng: np.random.Generator,
│        *,
│        reference: NDArray[np.float64] | None = None,
⋮
│    def describe(self) -> str:  # pragma: no cover
⋮

python_code/mag_nav/signal/ab_params.py:
⋮
│@dataclass(frozen=True)
│class ABParams:
│    """Пара векторов a/b (Тл) и служебная информация."""
│
⋮
│    def as_tuple(self) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
⋮
│@dataclass(frozen=True)
│class ABInvariants:
⋮
│def ab_invariants(a_vec: ArrayLike, b_vec: ArrayLike) -> ABInvariants:
⋮
│def ab_from_dipole(
│    rel_points: ArrayLike, b0: float
⋮
│def phase_grid(n_harmonic: int, phase_offset: float = 0.0) -> NDArray[np.float64]:
⋮
│def first_harmonic(
│    samples: ArrayLike, phases: ArrayLike
⋮
│def ab_from_source(
│    source: MagneticSource,
│    points: ArrayLike,
│    *,
│    n_harmonic: int = 64,
│    force_harmonic: bool = False,
⋮

python_code/mag_nav/signal/recovery.py:
⋮
│def make_phase_grid(
│    samples_per_period: int,
│    n_periods: int = 1,
│    phase_offset: float = 0.0,
⋮
│def synthesize_series(
│    a_vec: ArrayLike,
│    b_vec: ArrayLike,
│    phases: ArrayLike,
│    *,
│    cos_sin: tuple[ArrayLike, ArrayLike] | None = None,
⋮
│@dataclass(frozen=True)
│class DemodulationResult:
⋮
│def demodulate(samples: ArrayLike, phases: ArrayLike) -> DemodulationResult:
⋮
│@lru_cache(maxsize=32)
│def _cached_design_and_pinv(
│    phases_bytes: bytes, n_samples: int, with_dc: bool, rcond: float
⋮
│def demodulate_lstsq(
│    samples: ArrayLike,
│    phases: ArrayLike,
│    *,
│    with_dc: bool = True,
│    rcond: float | None = None,
│    compute_residual: bool = True,
⋮

python_code/mag_nav/sim/monte_carlo_sim.py:
⋮
│@dataclass
│class MonteCarloSimulator:
⋮

python_code/mag_nav/sim/scenario.py:
⋮
│@dataclass(frozen=True)
│class SensorConfig:
⋮
│@dataclass(frozen=True)
│class Scenario:
⋮

python_code/mag_nav/sim/trajectory.py:
⋮
│def plane_grid(
│    plane: PlaneName,
│    fixed: float,
│    u_range: tuple[float, float],
│    v_range: tuple[float, float],
│    n: tuple[int, int],
⋮
│def random_first_octant(
│    n: int,
│    r_min: float,
│    r_max: float,
│    *,
│    seed: int | None = None,
│    rng: np.random.Generator | None = None,
│    origin: ArrayLike = (0.0, 0.0, 0.0),
⋮

python_code/mag_nav/sim/visualize.py:
⋮
│def apply_style(style: str = "default") -> None:
⋮

python_code/mag_nav/source/base.py:
⋮
│class MagneticSource(ABC):
│    """Контракт вращающегося магнитного маяка.
│
│    Attributes
│    ----------
│    origin:
│        Положение центра маяка в мировой системе, ``(3,)``, метры.
│    dipole_constant:
│        ``B0 = mu0 * m0 / (4*pi)``, Тл*м^3. Калибровочная константа,
│        используемая обратным решением навигационной задачи.
│    phase_offset:
⋮
│    @abstractmethod
│    def field_at_phase(
│        self, points: ArrayLike, phase: float = 0.0
⋮
│    def relative_points(self, points: ArrayLike) -> NDArray[np.float64]:
⋮
│def orthonormal_frame(axis: ArrayLike) -> NDArray[np.float64]:
⋮

python_code/mag_nav/source/dipole.py:
⋮
│def dipole_field(
│    rel_points: ArrayLike,
│    moment_vec: ArrayLike,
│    b0: float,
⋮
│def dipole_ab_unit_vectors(uvw: ArrayLike) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
⋮
│def dipole_ab_vectors(
│    rel_points: ArrayLike, b0: float
⋮
│def dipole_invariants(
│    rel_points: ArrayLike, b0: float
⋮
│@dataclass(frozen=True)
│class RotatingDipole(MagneticSource):
│    """Точечный диполь с моментом, вращающимся вокруг заданной оси.
│
│    Parameters
│    ----------
│    origin:
│        Центр маяка, ``(3,)``, м.
│    moment_amplitude:
│        ``m0`` [А*м^2]. Альтернатива — задать ``b0`` напрямую.
│    b0:
│        Дипольная константа ``mu0*m0/(4*pi)`` [Тл*м^3]. Если ``None``,
⋮
│    def moment_direction(self, phase: float) -> NDArray[np.float64]:
⋮
│    def field_at_phase(
│        self, points: ArrayLike, phase: float = 0.0
⋮
│    def ab_vectors(
│        self, points: ArrayLike
⋮

python_code/mag_nav/source/solenoid.py:
⋮
│@lru_cache(maxsize=8)
│def gauss_legendre(n: int) -> tuple[NDArray[np.float64], NDArray[np.float64]]:
⋮
│def loop_field_cylindrical(
│    rho: ArrayLike,
│    zeta: ArrayLike,
│    radius: float,
│    current: float = 1.0,
⋮
│@dataclass(frozen=True)
│class Solenoid(MagneticSource):
│    """Тонкостенный соленоид конечной длины, вращающийся вокруг оси Z.
│
│    Parameters
│    ----------
│    origin:
│        Центр катушки, ``(3,)``, м.
│    n_turns:
│        Число витков ``N``.
│    current:
│        Ток ``I``, А.
⋮
│    def coil_axis(self, phase: float) -> NDArray[np.float64]:
⋮
│    def field_local(
│        self, points_local: ArrayLike, *, n_quad: int | None = None
⋮
│    def field_at_phase(self, points: ArrayLike, phase: float = 0.0) -> NDArray[np.float64]:
⋮
│    def field_dipole_approx(self, points: ArrayLike, phase: float = 0.0) -> NDArray[np.float64]:
⋮
│    @classmethod
│    def from_moment(
│        cls,
│        moment: float,
│        radius: float,
│        length: float,
│        *,
│        n_turns: int = 100,
│        **kwargs,
⋮

python_code/scripts/train_ml_corrector.py:
⋮
│def parse_args() -> argparse.Namespace:
⋮

python_code/tests/test_placeholder.py:
⋮
│def test_version():
⋮
│def test_public_api_present():
⋮
│def test_submodules_importable():
⋮

```
