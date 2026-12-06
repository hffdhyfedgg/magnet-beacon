"""Самопроверки стандартной библиотеки архитектора: ловушки, которые уже стреляли.

Каждый тест здесь — регрессия на конкретный баг ревью: либо ложно-зелёный проход,
либо ложное падение. Фейковые объекты дешёвые: синтетические модули кладутся
в ``sys.modules``, реальные sympy и jaxtyping не нужны — важны только имена модулей
носителей и форма аннотаций.

Топологические обёртки (``assert_sealed``, ``assert_forbidden_imports``) здесь
не проверяются: они делегируют pytest-archon и работают на настоящем дереве проекта
в ``test_doctrine.py``. Исключение — ``assert_allowed_imports``: он читает исходники
сам, без archon, поэтому проверяется здесь на настоящих временных файлах (синтетический
модуль в ``sys.modules`` для него бесполезен — у него нет ни файла, ни ``__spec__``).
"""

import abc
import importlib
import sys
import types
from collections.abc import Callable, Collection, Iterator, Sequence
from pathlib import Path
from typing import Annotated, NewType, Protocol, TypeVar

import deal
import pytest

from architecture._helpers import (
    assert_allowed_imports,
    assert_boundary_types,
    assert_has_deal_purity,
    assert_open_typed_signature,
    assert_param_is_abstract,
    assert_return_not_subtype,
    assert_returns_protocol,
    assert_sealed,
    iter_public_functions,
    iter_public_objects,
    iter_public_operations,
)

Coefficient = TypeVar("Coefficient")

# Подставной носитель бэкенда: важен только __module__, сам sympy не импортируется.
BackendExpr = type("BackendExpr", (), {"__module__": "sympy.core.expr"})

# Подставная форма jaxtyping: класс из модуля библиотеки, носитель массива в array_type.
ShapedField = type(
    "ShapedField",
    (),
    {"__module__": "jaxtyping._array_types", "array_type": BackendExpr},
)


class SourceProtocol(Protocol):
    """Минимальный интерфейс источника: структурная типизация, без наследования."""

    def moment(self) -> float: ...


class BaseSource(abc.ABC):
    """Абстрактный базовый класс с необреализованным методом."""

    @abc.abstractmethod
    def moment(self) -> float: ...


class Dipole(BaseSource):
    """Конкретная реализация: метакласс ABCMeta унаследован, но абстракцией она не является."""

    def moment(self) -> float:
        return 1.0


class Basis(Protocol[Coefficient]):
    """Параметризованный протокол: проверка должна видеть его сквозь ``[float]``."""

    def evaluate(self, coeffs: Coefficient) -> float: ...


class Widget:
    """Публичный класс с нарушениями в методах: их тоже обязана ловить доктрина."""

    def untyped(self, value): ...  # нет аннотаций

    @classmethod
    def make(cls, *args: int) -> "Widget": ...  # запрещённый *args

    @staticmethod
    def helper(value: int = 1) -> int: ...  # дефолт можно передать позиционно

    @property
    def size(self) -> int: ...  # корректный property: не должен падать

    def __call__(self, value): ...  # публичный, но без типов


class CleanWidget:
    """Та же форма, но без нарушений: страховка от ложных падений на self/cls и дефолтах."""

    def compute(self, value: int, *, scale: float = 1.0) -> float: ...

    @classmethod
    def make(cls, size: int) -> "CleanWidget": ...

    @staticmethod
    def zero() -> int: ...

    @property
    def size(self) -> int: ...

    def __call__(self, value: int) -> int: ...


def accepts_concrete(source: Dipole) -> None: ...


def accepts_abc(source: BaseSource) -> None: ...


def accepts_protocol(source: SourceProtocol) -> None: ...


def accepts_collection(source: Collection[float]) -> None: ...


def returns_annotated_list() -> Annotated[list[int], "мета"]: ...


def returns_annotated_collection() -> Annotated[Collection[int], "мета"]: ...


def returns_annotated_protocol() -> Annotated[Basis[float], "мета"]: ...


def returns_parametrized_protocol() -> Basis[float]: ...


def returns_concrete() -> Dipole: ...


@deal.pure
def pure_increment(value: int) -> int:
    return value + 1


@deal.has()
def effect_free_increment(value: int) -> int:
    return value + 1


@deal.has("io")
def io_bound_increment(value: int) -> int:
    return value + 1


def unmarked_increment(value: int) -> int:
    return value + 1


@pytest.fixture
def make_module() -> Iterator[Callable[..., str]]:
    """Собрать синтетический модуль с явным ``__all__`` и убрать его после теста.

    Имена плоские (без точек), чтобы ``import_module`` не искал родительский пакет.
    Ключевые слова становятся содержимым ``__all__`` в порядке передачи.
    """
    created: list[str] = []

    def _make(name: str, **public: object) -> str:
        module = types.ModuleType(name)
        setattr(module, "__all__", tuple(public))
        for key, value in public.items():
            setattr(module, key, value)
        sys.modules[name] = module
        created.append(name)
        return name

    yield _make
    for name in created:
        sys.modules.pop(name, None)


# --- Блокер 1: конкретный наследник ABC — не интерфейс ------------------------


def test_concrete_abc_subclass_is_not_an_interface() -> None:
    """Dipole(BaseSource) наследует метакласс ABCMeta, но принимать его нельзя."""
    with pytest.raises(AssertionError, match="Приём аргументов"):
        assert_param_is_abstract(accepts_concrete, "source")


@pytest.mark.parametrize(
    "fn",
    [accepts_abc, accepts_protocol, accepts_collection],
    ids=["abc", "protocol", "collections.abc"],
)
def test_abstract_interfaces_are_accepted(fn: Callable[..., None]) -> None:
    """Настоящие абстракции всех трёх видов должны проходить без замечаний."""
    assert_param_is_abstract(fn, "source")


# --- Блокер 2: Annotated и параметризация в точечных проверках ----------------


def test_annotated_list_return_is_caught() -> None:
    """Annotated[list[int], ...] усиливает возврат до Sequence — раньше проходило молча."""
    with pytest.raises(AssertionError, match="Тип возврата"):
        assert_return_not_subtype(returns_annotated_list, (Sequence,))


def test_annotated_collection_return_is_accepted() -> None:
    """Слабая коллекция под Annotated остаётся слакой: ложного падения быть не должно."""
    assert_return_not_subtype(returns_annotated_collection, (Sequence,))


@pytest.mark.parametrize(
    "fn",
    [returns_annotated_protocol, returns_parametrized_protocol],
    ids=["annotated", "parametrized"],
)
def test_protocol_through_wrappers_is_accepted(fn: Callable[..., object]) -> None:
    """Протокол под Annotated и с параметром типа — всё ещё протокол."""
    assert_returns_protocol(fn)


def test_concrete_return_is_not_a_protocol() -> None:
    """Обёртки не должны размывать правило: конкретный класс по-прежнему запрещён."""
    with pytest.raises(AssertionError, match="Представление"):
        assert_returns_protocol(returns_concrete)


# --- Блокер 3: публичные алиасы типов в __all__ -------------------------------


def test_type_aliases_are_not_functions(make_module: Callable[..., str]) -> None:
    """Алиасы вызываемы, но не функции: правило чистоты не должно требовать с них deal."""
    name = make_module(
        "arch_selftest_aliases",
        PositiveFloat=Annotated[float, "gt0"],
        Points=tuple[float, float, float],
        MaybeExpr=BackendExpr | None,
        Identifier=NewType("Identifier", int),
        increment=pure_increment,
    )
    assert list(iter_public_functions(name)) == [(f"{name}.increment", pure_increment)]


@pytest.mark.parametrize(
    "alias",
    [
        BackendExpr | None,
        Annotated[BackendExpr, "мета"],
        NewType("Identifier", BackendExpr),
        tuple[BackendExpr, ...],
    ],
    ids=["union", "annotated", "newtype", "generic_alias"],
)
def test_backend_inside_alias_is_caught(make_module: Callable[..., str], alias: object) -> None:
    """Во всех формах алиаса носитель бэкенда обязан быть найден и запрещён."""
    name = make_module("arch_selftest_alias", Alias=alias)
    with pytest.raises(AssertionError, match="утечка бэкенда"):
        assert_boundary_types(name, forbidden_prefixes=("sympy",))


def test_private_module_type_is_caught(make_module: Callable[..., str]) -> None:
    """Тип из своего приватного модуля не имеет права стоять на границе."""
    private = type("PrivateImpl", (), {"__module__": "arch_selftest_private._backend"})
    name = make_module("arch_selftest_private", Impl=private)
    with pytest.raises(AssertionError, match="приватный тип"):
        assert_boundary_types(name)


def test_jaxtyping_carrier_is_checked(make_module: Callable[..., str]) -> None:
    """Float[MyArray, "n"]: носитель массива лежит в array_type, а не в get_args."""
    name = make_module("arch_selftest_shaped", Field=ShapedField)
    with pytest.raises(AssertionError, match="утечка бэкенда"):
        assert_boundary_types(name, forbidden_prefixes=("sympy",))


def test_missing_all_message_is_module_neutral(make_module: Callable[..., str]) -> None:
    """Подсистема может быть модулем: текст ошибки не должен ссылаться на __init__.py."""
    name = make_module("arch_selftest_no_all")
    delattr(sys.modules[name], "__all__")
    with pytest.raises(AssertionError, match="нет __all__"):
        list(iter_public_objects(name))


# --- Блокер 4: методы публичных классов и Protocol ----------------------------


def test_public_methods_are_visible(make_module: Callable[..., str]) -> None:
    """classmethod, staticmethod, property и __call__ не должны выпадать из обхода."""
    name = make_module("arch_selftest_methods", Widget=Widget)
    operations = dict(iter_public_operations(name))
    for method in ("untyped", "make", "helper", "size", "__call__"):
        assert f"{name}.Widget.{method}" in operations, (
            f"метод {method} не попал в обход публичных операций — слепая зона вернулась"
        )


@pytest.mark.parametrize("method", ["untyped", "make", "helper", "__call__"])
def test_method_violations_are_caught(make_module: Callable[..., str], method: str) -> None:
    """Нарушения в методах ловятся так же, как в функциях верхнего уровня."""
    name = make_module("arch_selftest_methods", Widget=Widget)
    operations = dict(iter_public_operations(name))
    with pytest.raises(AssertionError, match="Сигнатура"):
        assert_open_typed_signature(
            f"{name}.Widget.{method}", operations[f"{name}.Widget.{method}"]
        )


def test_clean_methods_do_not_fail(make_module: Callable[..., str]) -> None:
    """Корректные методы (self/cls, дефолты после '*') не должны давать ложных падений."""
    name = make_module("arch_selftest_clean", CleanWidget=CleanWidget)
    for qualified, operation in iter_public_operations(name):
        assert_open_typed_signature(qualified, operation)


# --- Риск: как версия deal называет контракт чистоты --------------------------


@pytest.mark.parametrize(
    "fn",
    [pure_increment, effect_free_increment],
    ids=["deal.pure", "deal.has()"],
)
def test_purity_marker_is_seen(fn: Callable[[int], int]) -> None:
    """Живая проверка интроспекции deal: маркер чистоты обязан распознаваться."""
    assert_has_deal_purity("arch_selftest.increment", fn)


@pytest.mark.parametrize(
    "fn",
    [io_bound_increment, unmarked_increment],
    ids=["with_effects", "unmarked"],
)
def test_missing_purity_marker_is_caught(fn: Callable[[int], int]) -> None:
    """Функция с эффектами и функция без маркера одинаково не проходят."""
    with pytest.raises(AssertionError, match="Чистота"):
        assert_has_deal_purity("arch_selftest.increment", fn)


# --- ---------------------------------
def test_missing_tool_is_an_instructive_failure(monkeypatch: pytest.MonkeyPatch) -> None:
    """Отсутствие инструмента — внятный отказ проверки, а не ошибка сбора и не пропуск.

    Запись None в sys.modules заставляет import упасть с ImportError — так мы проверяем
    ветку отказа, не удаляя библиотеку из окружения.
    """
    monkeypatch.setitem(sys.modules, "pytest_archon", None)
    with pytest.raises(AssertionError, match="Инструменты"):
        assert_sealed("mag_nav.convention", "mag_nav")


# --- Белый список зависимостей -----------------------------------------------


@pytest.fixture
def source_tree(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> Iterator[Callable[[dict[str, str]], None]]:
    """Разложить настоящие .py-файлы во временном каталоге и сделать их импортируемыми.

    Ключи словаря — пути от корня каталога, значения — содержимое файлов. Файлы не
    исполняются проверкой, поэтому в них можно писать любые несуществующие библиотеки.
    """
    monkeypatch.syspath_prepend(str(tmp_path))
    roots: set[str] = set()

    def _write(files: dict[str, str]) -> None:
        for relative, text in files.items():
            path = tmp_path / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            roots.add(relative.split("/")[0])
        importlib.invalidate_caches()

    yield _write
    for name in list(sys.modules):
        if name.split(".")[0] in roots:
            del sys.modules[name]


@pytest.mark.parametrize(
    ("statement", "culprit"),
    [
        ("import pandas", "pandas"),
        ("from pandas.core.api import DataFrame", "pandas.core.api"),
        ("import numpytools", "numpytools"),
        ("import wl_bad.ml.trainer", "wl_bad.ml.trainer"),
        ("from wl_bad import ml", "wl_bad.ml"),
        ("from wl_bad.convention_extra import X", "wl_bad.convention_extra"),
        ("import wl_bad", "wl_bad"),
        ("from ..other import X", "..other (относительный импорт выше корня дерева)"),
        ("from typing import TYPE_CHECKING\nif TYPE_CHECKING:\n    import pandas", "pandas"),
        ("def build():\n    import pandas", "pandas"),
    ],
    ids=[
        "external",
        "external_submodule",
        "prefix_boundary",
        "project_dotted",
        "project_through_container",
        "project_prefix_boundary",
        "bare_container_import",
        "relative_escape",
        "type_checking",
        "function_local",
    ],
)
def test_foreign_import_is_caught(
    source_tree: Callable[[dict[str, str]], None], statement: str, culprit: str
) -> None:
    """Всё, что вне белого списка, ловится — включая точки, о которые легко споткнуться.

    Префикс ``numpy`` не разрешает ``numpytools``, ``from X import y`` не прячется
    за точками, а импорты внутри функций и под TYPE_CHECKING видны так же, как верхние.
    """
    source_tree({"wl_bad/__init__.py": "", "wl_bad/leaf.py": statement + "\n"})
    with pytest.raises(AssertionError, match="Зависимости") as exc:
        assert_allowed_imports(
            "wl_bad.leaf",
            allowed_project=("wl_bad.convention",),
            allowed_external=("numpy",),
            root="wl_bad",
        )
    assert any(line.endswith(f" — {culprit}") for line in str(exc.value).splitlines()), (
        f"ожидалось нарушение по {culprit!r}, получено:\n{exc.value}"
    )


def test_container_is_not_reported_when_leaf_is_allowed(
    source_tree: Callable[[dict[str, str]], None], tmp_path: Path
) -> None:
    """``from pkg import convention, ml`` — виноват только ml, а не пакет-контейнер.

    Ложное падение на контейнере заставило бы вписать в белый список весь пакет,
    то есть одним движением открыть все соседние слои.
    """
    source_tree(
        {
            "wl_mix/__init__.py": "",
            "wl_mix/convention.py": "",
            "wl_mix/ml.py": "",
            "wl_mix/leaf.py": "from wl_mix import convention, ml\n",
        }
    )
    with pytest.raises(AssertionError, match="Зависимости") as exc:
        assert_allowed_imports(
            "wl_mix.leaf",
            allowed_project=("wl_mix.convention",),
            allowed_external=(),
            root="wl_mix",
        )
    reported = [line for line in str(exc.value).splitlines() if line.startswith("  ")]
    assert reported == [f"  {tmp_path / 'wl_mix' / 'leaf.py'}:1 — wl_mix.ml"]


def test_whitelisted_and_implicit_imports_pass(
    source_tree: Callable[[dict[str, str]], None],
) -> None:
    """Разрешённое и неявно разрешённое не должно давать ложных падений."""
    source_tree(
        {
            "wl_ok/__init__.py": "",
            "wl_ok/convention.py": "SYSTEM = 'right_handed'\n",
            "wl_ok/leaf.py": (
                "from __future__ import annotations\n"
                "import dataclasses\n"
                "from collections.abc import Sequence\n"
                "import numpy.linalg as la\n"
                "from numpy import ndarray\n"
                "import wl_ok.convention\n"
                "from wl_ok import convention\n"
                "from . import convention as local\n"
            ),
        }
    )
    assert_allowed_imports(
        "wl_ok.leaf",
        allowed_project=("wl_ok.convention",),
        allowed_external=("numpy",),
        root="wl_ok",
    )


def test_stdlib_needs_no_declaration(source_tree: Callable[[dict[str, str]], None]) -> None:
    """Стандартная библиотека разрешена и при нулевых списках: SPEC.md её не перечисляет."""
    source_tree(
        {
            "wl_std/__init__.py": "",
            "wl_std/leaf.py": (
                "from __future__ import annotations\n"
                "import dataclasses\n"
                "import enum\n"
                "from collections.abc import Sequence\n"
                "from typing import Annotated\n"
            ),
        }
    )
    assert_allowed_imports(
        "wl_std.leaf", allowed_project=(), allowed_external=(), root="wl_std"
    )


def test_package_internal_relative_imports_are_not_dependencies(
    source_tree: Callable[[dict[str, str]], None],
) -> None:
    """Свои внутренности пакета, в том числе в __init__.py, не считаются зависимостью."""
    source_tree(
        {
            "wl_inner/__init__.py": "from .core import Thing\n",
            "wl_inner/core.py": "from ._backend import Impl\n\nThing = Impl\n",
            "wl_inner/_backend.py": "Impl = object\n",
        }
    )
    assert_allowed_imports(
        "wl_inner", allowed_project=(), allowed_external=(), root="wl_inner"
    )


def test_nested_package_internal_and_parent_relative_imports(
    source_tree: Callable[[dict[str, str]], None],
) -> None:
    """У вложенного пакета (a.b.c) имя модуля сохраняет префикс a.b при обходе."""
    source_tree(
        {
            "wl_nest/__init__.py": "",
            "wl_nest/convention.py": "SYSTEM = 'right_handed'\n",
            "wl_nest/symbolic/__init__.py": "",
            "wl_nest/symbolic/harmonics/__init__.py": "from .core import Thing\n",
            "wl_nest/symbolic/harmonics/core.py": (
                "from ._backend import Impl\n"
                "from ...convention import SYSTEM\n"
                "Thing = (Impl, SYSTEM)\n"
            ),
            "wl_nest/symbolic/harmonics/_backend.py": "Impl = object\n",
        }
    )
    assert_allowed_imports(
        "wl_nest.symbolic.harmonics",
        allowed_project=("wl_nest.convention",),
        allowed_external=(),
        root="wl_nest",
    )


def test_package_subsystem_is_scanned_recursively(
    source_tree: Callable[[dict[str, str]], None],
) -> None:
    """У пакета проверяются все файлы, а не только __init__.py: иначе запрет обходится."""
    source_tree(
        {
            "wl_pkg/__init__.py": "",
            "wl_pkg/core.py": "from ._backend import Impl\n",
            "wl_pkg/_backend.py": "import pandas\n",
        }
    )
    with pytest.raises(AssertionError, match="Зависимости") as exc:
        assert_allowed_imports(
            "wl_pkg", allowed_project=(), allowed_external=(), root="wl_pkg"
        )
    message = str(exc.value)
    assert "_backend.py:1 — pandas" in message
    assert "core.py" not in message, "свой относительный импорт попал в нарушения"


@pytest.mark.parametrize(
    ("statement", "project", "external"),
    [
        ("import numpy", (), ()),
        ("import wl_zero.convention", (), ("numpy",)),
        ("import numpy", ("wl_zero.convention",), ()),
    ],
    ids=["both_empty", "project_empty", "external_empty"],
)
def test_empty_list_means_zero_dependencies(
    source_tree: Callable[[dict[str, str]], None],
    statement: str,
    project: tuple[str, ...],
    external: tuple[str, ...],
) -> None:
    """Пусто — это «ноль зависимостей» по SPEC.md, а не «ограничений нет»."""
    source_tree(
        {
            "wl_zero/__init__.py": "",
            "wl_zero/convention.py": "",
            "wl_zero/leaf.py": statement + "\n",
        }
    )
    with pytest.raises(AssertionError, match="Зависимости"):
        assert_allowed_imports(
            "wl_zero.leaf", allowed_project=project, allowed_external=external, root="wl_zero"
        )


@pytest.mark.parametrize(
    ("statement", "project", "external"),
    [
        ("import wl_swap.convention", (), ("wl_swap.convention",)),
        ("import numpy", ("numpy",), ()),
    ],
    ids=["project_in_external_list", "external_in_project_list"],
)
def test_lists_are_not_interchangeable(
    source_tree: Callable[[dict[str, str]], None],
    statement: str,
    project: tuple[str, ...],
    external: tuple[str, ...],
) -> None:
    """Проектное имя ищется только в проектном списке, стороннее — только в стороннем."""
    source_tree(
        {
            "wl_swap/__init__.py": "",
            "wl_swap/convention.py": "",
            "wl_swap/leaf.py": statement + "\n",
        }
    )
    with pytest.raises(AssertionError, match="Зависимости"):
        assert_allowed_imports(
            "wl_swap.leaf", allowed_project=project, allowed_external=external, root="wl_swap"
        )


def test_undeclared_whitelist_is_skipped(source_tree: Callable[[dict[str, str]], None]) -> None:
    """Оба None — подсистема без SPEC.md, правило не применяется (как pure=False)."""
    source_tree({"wl_skip/__init__.py": "", "wl_skip/leaf.py": "import pandas\n"})
    assert_allowed_imports(
        "wl_skip.leaf", allowed_project=None, allowed_external=None, root="wl_skip"
    )


@pytest.mark.parametrize(
    ("project", "external"),
    [((), None), (None, ())],
    ids=["external_missing", "project_missing"],
)
def test_half_declared_whitelist_is_caught(
    project: tuple[str, ...] | None, external: tuple[str, ...] | None
) -> None:
    """Половина списка — не «частичная проверка», а отказ: иначе дыра молча зелёная."""
    with pytest.raises(AssertionError, match="наполовину"):
        assert_allowed_imports(
            "wl_half.leaf", allowed_project=project, allowed_external=external, root="wl_half"
        )


def test_missing_subsystem_is_an_instructive_failure() -> None:
    """Ненайденная подсистема — внятный отказ с тегом, а не ModuleNotFoundError."""
    with pytest.raises(AssertionError, match="Зависимости"):
        assert_allowed_imports(
            "wl_absent.leaf", allowed_project=(), allowed_external=(), root="wl_absent"
        )
