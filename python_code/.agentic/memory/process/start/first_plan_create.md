# Актуализированный план проекта: навигация по магнитному маяку

---

## 0. Что изменилось по сравнению с прошлым планом

| Было | Стало |
|---|---|
| Свободный стиль: «пишу формулу, агент реализует» | **SDD+TDD**: я пишу сигнатуры + контракты CrossHair, агент ищет населённость |
| `mag_beacon/` как корневой пакет | Плоская структура уже создана (см. дерево) |
| Углы: «уточнить конвенцию» | **Решено**: `scipy.spatial.transform.Rotation`, конвенция фиксируется в одной точке |
| Ориентация источника: «уточнить» | **Решено**: произвольная; в симуляциях — частный случай (вращение в XoY) |
| Соленоид: «4 соленоида, суперпозиция» | **Аккуратнее**: протяжённые объекты, много параметров, нужна визуализация |
| Тесты = примитивы + pytest | **Иерархия**: контракты CrossHair (основной TDD) → примитивы (доп. контроль) → pytest-обвязка агента |
| MATLAB cross-check как часть плана агента | Cross-check — **моя** задача; агент не видит MATLAB |

---

## 1. Структура проекта (обновлённая)

Текущее дерево в целом верное. Добавляю/уточняю:

```
.
├── AGENTS.md                  # правила для агента-программиста
├── LICENSE
├── pyproject.toml             # package name, deps, crosshair config
├── README.md
│
├── mag_nav/                   # ← ЕДИНЫЙ пакет (переименовать из плоских папок)
│   ├── __init__.py
│   ├── convention.py          # ★ ЕДИНАЯ ТОЧКА: порядок углов, система координат, единицы
│   │
│   ├── source/
│   │   ├── __init__.py
│   │   ├── base.py            # MagneticSource (Protocol/ABC)
│   │   ├── dipole.py          # IdealDipole
│   │   └── solenoid.py        # SolenoidSegment, SolenoidBeacon (композит)
│   │
│   ├── signal/
│   │   ├── __init__.py
│   │   ├── ab_params.py       # a,b ↔ (A,φ) ↔ sin/cos
│   │   └── recovery.py        # восстановление s_i(t) из a,b
│   │
│   ├── navigation/
│   │   ├── __init__.py
│   │   ├── position.py        # a,b,Bm → (R, x, y, z)
│   │   └── orientation.py     # a,b → Rotation → углы (через convention)
│   │
│   ├── noise/
│   │   ├── __init__.py
│   │   ├── base.py
│   │   ├── gaussian.py
│   │   └── composite.py
│   │
│   └── sim/
│       ├── __init__.py
│       ├── trajectory.py
│       ├── scenario.py
│       └── visualize.py       # вкл. отрисовку соленоидов как отрезков на сцене
│
└── tests/
    ├── __init__.py
    ├── primitives/             # мои чистые функции-примитивы (без pytest)
    │   ├── __init__.py
    │   ├── dipole_checks.py
    │   ├── nav_checks.py
    │   └── ab_checks.py
    ├── test_placeholder.py
    └── conftest.py            # общие фикстуры агента
```

**Ключевое изменение**: всё обёрнуто в пакет `mag_nav/`. Плоские папки `navigation/`, `source/` и т.д. без `__init__.py` — не пакет, а просто директории. Это нужно для импортов и для `pyproject.toml`.

### `convention.py` — единая точка фиксации

```python
# mag_nav/convention.py
"""Единственное место, где зафиксированы конвенции проекта."""
from scipy.spatial.transform import Rotation

# Порядок углов Эйлера: ZYX (внешний → внутренний)
# R = Rz(gamma) @ Ry(beta) @ Rx(alpha)
EULER_SEQ = "ZYX"

def euler_to_rotation(alpha: float, beta: float, gamma: float) -> Rotation:
    """Единственная функция перевода углов в Rotation."""
    return Rotation.from_euler(EULER_SEQ.lower(), [gamma, beta, alpha])

def rotation_to_euler(rot: Rotation) -> tuple[float, float, float]:
    """Единственная функция обратного перевода. Возвращает (alpha, beta, gamma)."""
    angles = rot.as_euler(EULER_SEQ.lower())
    return angles[2], angles[1], angles[0]  # gamma, beta, alpha → alpha, beta, gamma

# Система координат: правосторонняя, X-вперёд, Y-влево, Z-вверх (если не оговорено иное)
# Единицы: метры, Тесла, радианы
```

Все остальные модули импортируют **только** отсюда. Никто не вызывает `Rotation.from_euler` напрямую вне этого файла.

---

## 2. Методология: как работает SDD+TDD+CrossHair в этом проекте

### Роли

| Роль | Что делает | Чего НЕ делает |
|---|---|---|
| **Я (оркестратор)** | Пишу сигнатуры, контракты (pre/post), примитивы, вербальные спецификации. Валидирую результат. Делаю MATLAB cross-check. | Не пишу реализации |
| **Агент-программист** | Реализует тело функции, удовлетворяя контрактам. Подключает примитивы в тесты. | Не видит MATLAB, статью, полную док. CrossHair |

### Контракты CrossHair: формат

Контракты живут **в сигнатурах** как docstring-аннотации:

```python
def calc_r(a_sq: float, b_sq: float, ab_dot: float, Bm: float) -> float:
    """
    pre: a_sq >= 0.0
    pre: b_sq >= 0.0
    pre: Bm > 0.0
    pre: a_sq + b_sq > 0.0
    post: __return__ > 0.0
    """
    ...
```

Правила:
- **≤ 5 атомарных условий** на контракт. Больше → декомпозиция.
- Предусловия описывают **допустимый вход**.
- Постусловия описывают **инвариант выхода**.
- Если постусловие не проходит → сначала проверить, верно ли оно задано.

### Примитивы: формат

```python
# tests/primitives/dipole_checks.py
def check_unit_normalization(u: float, v: float, w: float) -> bool:
    """u² + v² + w² == 1 (с точностью 1e-10)"""
    return abs(u*u + v*v + w*w - 1.0) < 1e-10
```

Агент оборачивает их в `test_*.py`:
```python
from tests.primitives.dipole_checks import check_unit_normalization
def test_nav_returns_unit_direction():
    result = navigate(a, b, Bm)
    assert check_unit_normalization(result.u, result.v, result.w)
```

---

## 3. Этапы и атомарные задачи (обновлённые)

### Этап 1: Фундамент — типы, конвенции, ab-параметры

| # | Задача для агента | Контракт / примитив | Что проверяю я |
|---|---|---|---|
| 1.1 | `convention.py`: реализовать `euler_to_rotation`, `rotation_to_euler` | post: roundtrip = identity | Примитив: `R(α,β,γ) → углы → R' ≈ R` |
| 1.2 | `ab_params.py`: `ab_from_amplitude_phase(A, phi) → (a, b)` | post: `a² + b² == A²` | Примитив: подстановка 3–4 значений |
| 1.3 | `ab_params.py`: `amplitude_phase_from_ab(a, b) → (A, phi)` | post: обратимость с 1.2 | Примитив: цикл туда-обратно |
| 1.4 | `recovery.py`: `signal_from_ab(a, b, omega, t) → s(t)` | post: `s(t) = a·cos(ωt) + b·sin(ωt)` | Примитив: подстановка в 3 точках |

### Этап 2: Поле идеального диполя

| # | Задача | Контракт | Примитив |
|---|---|---|---|
| 2.1 | `dipole.py`: `field_at(sensor_pos, moment_vec, m) → B(3,)` | post: `|B| = μ₀m/(4πr³)·√(1+3cos²θ)` | `check_dipole_magnitude` |
| 2.2 | `base.py`: `MagneticSource` Protocol/ABC с `field_at` | — | — |
| 2.3 | `dipole.py`: `get_ab(sensor_pos, sensor_rot, omega) → (a(3,), b(3,))` | post: `∀i: a_i²+b_i² = A_i²` | `check_ab_consistency` |

### Этап 3: Навигация — позиция

| # | Задача | Контракт | Примитив |
|---|---|---|---|
| 3.1 | `position.py`: `calc_r(a_sq_sum, b_sq_sum, ab_dot, Bm) → r` | post: `r > 0`; pre: знаменатель > 0 | Подстановка из `CalcAll.m` |
| 3.2 | `position.py`: `calc_direction(a, b, r) → (u, v, w)` | post: `u²+v²+w² == 1` | `check_unit_normalization` |
| 3.3 | `position.py`: `navigate(a, b, Bm) → NavResult(r, x, y, z)` | post: roundtrip с `get_ab` | `check_nav_roundtrip` |

### Этап 4: Навигация — ориентация

| # | Задача | Контракт | Примитив |
|---|---|---|---|
| 4.1 | `orientation.py`: `rotation_from_ab(a, b) → Rotation` | post: `det(R) == 1`, `R @ R.T == I` | `check_rotation_validity` |
| 4.2 | `orientation.py`: `angles_from_rotation(rot) → (α, β, γ)` | Использует **только** `convention.rotation_to_euler` | Roundtrip с 1.1 |

### Этап 5: Модель соленоида

| # | Задача | Контракт | Примитив |
|---|---|---|---|
| 5.1 | `solenoid.py`: `SolenoidSegment` — параметры: начало, конец, плотность момента, фаза | — | — |
| 5.2 | `solenoid.py`: `field_at()` — интеграл по отрезку | post: на дальней зоне ≈ диполь (rtol < 1%) | `check_far_field_convergence` |
| 5.3 | `solenoid.py`: `SolenoidBeacon` — композит N соленоидов | — | — |
| 5.4 | `sim/visualize.py`: отрисовка соленоидов как отрезков на 3D-сцене | — | Визуальный контроль |

### Этап 6: Шум

| # | Задача | Контракт | Примитив |
|---|---|---|---|
| 6.1 | `gaussian.py`: `apply(signal, sigma, rng) → noisy` | post: `mean(noise) ≈ 0`, `std ≈ σ` | Статистический тест на 10⁴+ |
| 6.2 | `composite.py`: композиция шумов | post: дисперсии складываются | Примитив |

### Этап 7: Симуляция и визуализация

| # | Задача |
|---|---|
| 7.1 | `trajectory.py`: прямая, окружность, спираль |
| 7.2 | `scenario.py`: источник + траектория + шум → навигация → ошибка |
| 7.3 | `visualize.py`: траектория vs оценка, ошибка от расстояния |

---

## 4. Протокол работы с агентом

Для каждой атомарной задачи я формирую **промпт агента**:

```
## Задача [номер]
### Что сделать
[Вербальное описание, 2–4 предложения]

### Сигнатура
[Код с контрактами]

### Входы и выходы
[Типы, размерности, единицы]

### Ограничения
[Что нельзя, что обязательно]

### Примитивы для самопроверки
[Имена функций из tests/primitives/]
```

Агент получает **только этот промпт**. Без контекста других задач (память плохая). Без MATLAB. Без статьи.

---

## 5. Зависимости

### `pyproject.toml` — секция зависимостей:

```toml
[project]
name = "mag-nav"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    "numpy>=1.26",
    "scipy>=1.12",       # Rotation, quad (интеграл соленоида)
    "matplotlib>=3.8",   # визуализация
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-xdist>=3.5",       # параллельный запуск
    "crosshair-tool>=0.0.100", # SDD+TDD контракты
]

[tool.pytest.ini_options]
python_files = ["test_*.py"]
addopts = "--tb=short -q"

[tool.crosshair]
# если нужно глобально задать опции
```

### Итого, что поставить:

```
numpy
scipy
matplotlib
pytest
pytest-xdist
crosshair-tool
```

Всё остальное (`typing`, `dataclasses`, `math`, `abc`, `enum`) — стандартная библиотека.

Никаких `pandas`, `sympy`, `torch` и подобного не нужно. Интеграл соленоида считается через `scipy.integrate.quad` или аналитически. Визуализация — только `matplotlib`.

---

## 6. Что я делаю прямо сейчас

1. **Ты** добавляешь зависимости из п.5 и переименовываешь плоские папки в `mag_nav/` с `__init__.py`.
2. **Я** пишу спецификацию + контракты для **Этапа 1, задача 1.1** (`convention.py`) и **1.2** (`ab_params.py`).
3. **Я** пишу 2–3 примитива в `tests/primitives/ab_checks.py`.
4. **Я** формулирую промпт для агента на задачу 1.1–1.3 (один атомарный блок: ab-параметры).

Жду подтверждения по структуре (`mag_nav/` как имя пакета устраивает?) и по зависимостям — и начинаю.
