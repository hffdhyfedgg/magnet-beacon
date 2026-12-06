"""Стандартная библиотека архитектора: проверки структуры кода, а не его поведения.

Здесь живут только чистые функции-проверки. Они читают то, что видно без запуска
бизнес-логики: граф импортов, ``__all__``, сигнатуры, аннотации, маркеры контрактов.
Никаких вычислений, эталонных реализаций и мутаций — это правая граница (``api.py``)
и проверка соответствия реализации теории (``tests/``), а не архитектура.

Два способа использования:

* доктрина — правила, слепые к именам функций; вызываются из ``test_doctrine.py``
  для каждой записи ``POLICIES``;
* левая граница — точечные свободы конкретных операций (запрет незаметно усилить
  обещание); вызываются из ``architecture/subsystems/test_<name>.py``.

Соглашения об аргументах и именах:

* ``package`` — полное имя пакета или модуля подсистемы: ``"mag_nav.symbolic.harmonics"``
  и ``"mag_nav.convention"`` равноправны, файл ``convention.py`` тоже подсистема;
* ``root`` — корень дерева, которое сканируется на импорты, например ``"mag_nav"``;
* ``iter_public_objects`` отдаёт имена как в ``__all__``, а ``iter_public_functions``
  и ``iter_public_operations`` — уже квалифицированные, готовые для сообщения;
* префиксы типов — имена модулей или их начала по границам точек: ``"sympy"`` ловит
  ``sympy`` и ``sympy.core.expr``, но не ``sympytools``;
* шаблоны импортов — glob-шаблоны pytest-archon, где ``*`` перекрывает и точки:
  ``"mag_nav.ml*"`` ловит весь подпакет целиком.

Формат любого падения един: ``[ТЕГ] что сломано`` + ``Почему нельзя`` + ``Как исправить``.
Сообщение — готовая инструкция для агента и человека, а не просто факт ошибки.

Регрессии на прошлые баги живут в ``architecture/test_helpers_self.py``: правки здесь
без обновления самопроверок считать законченными нельзя.

Зависимости слоя ``architecture/``: pytest, pytest-archon, deal.
Требуется Python 3.10 и новее (``inspect.signature(eval_str=True)``, ``types.UnionType``).
"""

import importlib
import inspect
import types
import typing
from collections.abc import Iterator, Sequence
from typing import Annotated, NewType, Union, get_args, get_origin, get_type_hints

# Формы, которые выглядят как значения, но являются алиасами типов:
# types.UnionType — запись `X | None`; NewType — обёртка над базовым типом;
# TypeAliasType — запись `type X = ...` (Python 3.12+, поэтому берём через getattr).
_ALIAS_TYPES: tuple[type, ...] = tuple(
    candidate
    for candidate in (types.UnionType, NewType, getattr(typing, "TypeAliasType", None))
    if isinstance(candidate, type)
)

# Имена контрактов deal, которые говорят о побочных эффектах. Пустой набор маркеров
# означает «эффектов нет». Разные версии deal называют контракт чистоты Has или Pure,
# поэтому смотрим на всю цепочку наследования, а не на точное имя класса.
_PURITY_CONTRACTS = frozenset({"Has", "Pure"})

# Сообщения об отсутствии инструмента. Импорт этих библиотек локальный, внутри проверок:
# без pytest-archon должны работать все остальные правила и самопроверки, а падение
# обязано быть готовой инструкцией, а не ошибкой сбора тестов.
_MISSING_ARCHON = (
    "[ДОКТРИНА: Инструменты] не установлен pytest-archon (модуль pytest_archon).\n"
    "Почему нельзя: топология импортов не проверяется, а пропускать проверку нельзя — "
    "молча зелёная доктрина хуже красной.\n"
    "Как исправить: uv add --dev pytest-archon"
)
_MISSING_DEAL = (
    "[ДОКТРИНА: Инструменты] не установлен deal (модуль deal).\n"
    "Почему нельзя: маркеры чистоты не читаются, а пропускать проверку нельзя — "
    "молча зелёная доктрина хуже красной.\n"
    "Как исправить: uv add --dev deal"
)

# --- Служебный доступ к публичной поверхности ---------------------------------


def iter_public_objects(package: str) -> Iterator[tuple[str, object]]:
    """Отдать пары ``(имя, объект)`` для всех имён из ``package.__all__``.

    Единственная точка доступа к публичной поверхности: правила обходят ``__all__``,
    а не список имён функций, поэтому добавления и переименования внутри подсистемы
    не требуют правок в ``architecture/``.

    Непустой ``__all__`` обязателен: необъявленная граница считается отсутствующей.
    Генератор ленивый, поэтому первое падение произойдёт при обходе.
    """
    module = importlib.import_module(package)
    declared = getattr(module, "__all__", None)

    assert declared is not None, (
        f"[ДОКТРИНА: Граница] в модуле {package} нет __all__.\n"
        f"Почему нельзя: без __all__ публичной поверхностью считается всё, что случайно "
        f"попало в пространство имён, включая импорты бэкенда; клиент начнёт на это опираться.\n"
        f"Как исправить: объяви в модуле {package} явный __all__ и реэкспортируй "
        f"только то, что обещаешь клиентам."
    )
    assert isinstance(declared, (list, tuple)), (
        f"[ДОКТРИНА: Граница] {package}.__all__ — {type(declared).__name__} вместо списка имён.\n"
        f"Почему нельзя: границу нельзя надёжно обойти и проверить.\n"
        f"Как исправить: приведи __all__ к list[str] или tuple[str, ...]."
    )
    assert declared, (
        f"[ДОКТРИНА: Граница] {package}.__all__ пуст.\n"
        f"Почему нельзя: пустая граница молча отключает все правила доктрины для подсистемы.\n"
        f"Как исправить: перечисли публичные точки входа; если подсистема ещё не готова — "
        f"убери её запись из POLICIES, а не оставляй пустой __all__."
    )

    for name in declared:
        assert isinstance(name, str), (
            f"[ДОКТРИНА: Граница] {package}.__all__ содержит не-строку: {name!r}.\n"
            f"Как исправить: __all__ — это последовательность имён-строк."
        )
        assert hasattr(module, name), (
            f"[ДОКТРИНА: Граница] {package}.{name} объявлено в __all__, но не определено.\n"
            f"Почему нельзя: клиент получит AttributeError на обещанной точке входа.\n"
            f"Как исправить: поправь реэкспорт в модуле подсистемы или убери имя из __all__."
        )
        yield name, getattr(module, name)


def iter_public_functions(package: str) -> Iterator[tuple[str, object]]:
    """Отдать ``(квалифицированное имя, функция)`` для публичных функций подсистемы.

    Отбор через ``inspect.isroutine``: алиасы типов (``Annotated[float, ...]``,
    ``tuple[float, float, float]``, ``X | None``, ``NewType(...)``) вызываемы, но
    функциями не являются — иначе правило чистоты требовало бы ``@deal.pure`` с алиаса.
    """
    for name, obj in iter_public_objects(package):
        if inspect.isroutine(obj):
            yield f"{package}.{name}", obj


def iter_public_operations(package: str) -> Iterator[tuple[str, object]]:
    """Отдать все публичные операции: функции подсистемы и открытые методы её классов.

    Методы — тоже граница: у Protocol именно они и есть обещание. Берутся собственные
    атрибуты класса (унаследованное проверяется там, где объявлено), включая
    ``classmethod``, ``staticmethod``, ``property`` (только чтение) и ``__call__``.
    Имена уже квалифицированные: ``package.Class.method``.
    """
    for name, obj in iter_public_objects(package):
        where = f"{package}.{name}"
        if _is_type_alias(obj):
            continue  # алиас — не операция; на Python 3.10 он ещё и прикидывается классом
        if inspect.isroutine(obj):
            yield where, obj
        elif isinstance(obj, type):
            for method_name, method in _iter_class_methods(obj):
                yield f"{where}.{method_name}", method


def _iter_class_methods(cls: type) -> Iterator[tuple[str, object]]:
    """Отдать ``(имя, функция)`` для открытых методов класса, включая ``__call__``."""
    for attr_name, attr in vars(cls).items():
        if attr_name.startswith("_") and attr_name != "__call__":
            continue
        member = _unwrap_member(attr)
        if inspect.isroutine(member):
            yield attr_name, member


def _unwrap_member(attr: object) -> object:
    """Достать функцию из ``property`` / ``classmethod`` / ``staticmethod``.

    Без этого дескрипторы не выглядят функциями (``inspect.isfunction`` даёт ложь),
    и их сигнатуры выпадают из проверки.
    """
    if isinstance(attr, property):
        return attr.fget
    if isinstance(attr, (classmethod, staticmethod)):
        return attr.__func__
    return attr


# --- Топология: запечатывание и изоляция слоёв --------------------------------


def assert_sealed(package: str, root: str) -> None:
    """Никто вне ``package`` не импортирует его приватные модули ``package._*``.

    Сканируется всё дерево ``root``; сама подсистема исключена — внутри неё приватные
    модули законны. Проверяются и приватные модули верхнего уровня, и вложенные.
    Для подсистемы-модуля (``mag_nav/convention.py``) правило выполняется пусто.
    """
    try:
        from pytest_archon import archrule
    except ImportError as exc:
        raise AssertionError(_MISSING_ARCHON) from exc

    rule = (
        archrule(f"запечатывание {package}")
        .match("*")
        .exclude(package, f"{package}.*")
        .should_not_import(f"{package}._*", f"{package}.*._*")
    )
    try:
        rule.check(root)
    except AssertionError as exc:
        raise AssertionError(
            f"[ДОКТРИНА: Запечатывание] приватные модули {package} протекают наружу.\n"
            f"Почему нельзя: клиент, дотянувшийся до внутреннего модуля, опирается на то, "
            f"что мы не обещали (структурный закон Хайрума); замена реализации станет ломом.\n"
            f"Как исправить: подними нужное имя в публичную поверхность подсистемы "
            f"(её __all__) и импортируй оттуда; либо отдавай наружу слабый тип (Protocol), "
            f"а не внутренний класс.\n"
            f"Нарушители:\n{exc}"
        ) from exc


def assert_forbidden_imports(package: str, forbidden: Sequence[str], root: str) -> None:
    """Подсистема ``package`` не импортирует запрещённые слои и библиотеки.

    ``forbidden`` — glob-шаблоны pytest-archon (``"mag_nav.ml*"``, ``"matplotlib*"``).
    Пустой набор означает «ограничений нет» и снимает проверку.
    """
    if not forbidden:
        return
    try:
        from pytest_archon import archrule
    except ImportError as exc:
        raise AssertionError(_MISSING_ARCHON) from exc

    rule = (
        archrule(f"изоляция слоёв {package}")
        .match(package, f"{package}.*")
        .should_not_import(*forbidden)
    )
    try:
        rule.check(root)
    except AssertionError as exc:
        raise AssertionError(
            f"[ДОКТРИНА: Слои] {package} импортирует запрещённое: {tuple(forbidden)}.\n"
            f"Почему нельзя: обратная зависимость слоёв делает подсистему нетестируемой "
            f"отдельно и тянет за собой тяжёлые зависимости клиента.\n"
            f"Как исправить: разверни зависимость — принимай данные или протокол параметром, "
            f"а сборку связей вынеси в вышележащий слой. Если запрет устарел, правь "
            f"forbid_imports в policies.py осознанно, с объяснением в CONTRACT_<name>.md.\n"
            f"Нарушители:\n{exc}"
        ) from exc


# --- Словарь границы: какие типы вообще смеют стоять в сигнатурах -------------


def assert_boundary_types(
    package: str,
    forbidden_prefixes: Sequence[str] = (),
    allowed_prefixes: Sequence[str] = (),
) -> None:
    """Словарь публичной границы чист: без приватных, запрещённых и неразрешённых типов.

    Обход рекурсивный: сам публичный класс и алиас типа, поля класса и его открытые
    методы, аннотации параметров и возврата функций, типы публичных констант. Носители
    внутри ``list[...]``, ``X | None``, ``Annotated[...]``, ``NewType(...)`` и форм
    jaxtyping проверяются так же, как на верхнем уровне.

    Три независимых запрета:

    1. приватные модули своего дерева (сегмент, начинающийся с ``_``);
    2. ``forbidden_prefixes`` — чёрный список бэкендов (например, ``sympy``);
    3. ``allowed_prefixes`` — белый список словаря; пустой означает «не задан».

    Приватность проверяется только внутри своего дерева: у сторонних библиотек
    внутренние пути (``numpy.random._generator``, ``jaxtyping._array_types``) — их
    деталь реализации, а не наша утечка; для них работают списки префиксов.
    """
    own_root = package.split(".")[0]
    for name, obj in iter_public_objects(package):
        where = f"{package}.{name}"
        if isinstance(obj, type) and not _is_type_alias(obj):
            # Публичный класс сам является носителем: его __module__ виден клиенту,
            # а у форм jaxtyping внутри лежит ещё и носитель массива.
            for carrier in _iter_carriers(obj):
                _assert_type_allowed(where, carrier, own_root, forbidden_prefixes, allowed_prefixes)
        for location, annotation in _iter_annotations(where, obj):
            for carrier in _iter_carriers(annotation):
                _assert_type_allowed(
                    location, carrier, own_root, forbidden_prefixes, allowed_prefixes
                )


def _assert_type_allowed(
    where: str,
    carrier: type,
    own_root: str,
    forbidden_prefixes: Sequence[str],
    allowed_prefixes: Sequence[str],
) -> None:
    """Проверить один носитель по трём запретам словаря границы."""
    module = getattr(carrier, "__module__", "")
    if not module:
        return  # синтетические формы без модуля атрибутировать нечему
    label = f"{module}.{getattr(carrier, '__qualname__', carrier)}"

    if _module_under(module, own_root) and any(p.startswith("_") for p in module.split(".")):
        raise AssertionError(
            f"[ДОКТРИНА: Словарь границы] {where} — на границе приватный тип {label}.\n"
            f"Почему нельзя: путь типа выдаёт внутреннее устройство подсистемы; клиент "
            f"начнёт импортировать его напрямую, и запечатывание перестанет работать.\n"
            f"Как исправить: определи публичный тип в открытом модуле (например api.py) "
            f"и реэкспортируй его в __all__; либо верни Protocol вместо своего класса."
        )

    for prefix in forbidden_prefixes:
        if _module_under(module, prefix):
            raise AssertionError(
                f"[ДОКТРИНА: Словарь границы] {where} — утечка бэкенда {label} "
                f"(запрещён префикс {prefix!r}).\n"
                f"Почему нельзя: тип бэкенда в сигнатуре обещает клиенту его методы и поля; "
                f"замена бэкенда станет ломом всех клиентов.\n"
                f"Как исправить: заверни результат в свой тип или Protocol, а параметр "
                f"прими в терминах словаря ядра (numpy, collections.abc, свои соглашения)."
            )

    if allowed_prefixes and not any(_module_under(module, p) for p in allowed_prefixes):
        raise AssertionError(
            f"[ДОКТРИНА: Словарь границы] {where} — тип {label} вне белого списка "
            f"{tuple(allowed_prefixes)}.\n"
            f"Почему нельзя: словарь границы — это обещание «на этих терминах и только "
            f"на них»; новый источник типов незаметно расширяет контракт подсистемы.\n"
            f"Как исправить: либо вырази тип через разрешённый словарь, либо добавь "
            f"префикс в allowed_type_prefixes в policies.py — это решение архитектора, "
            f"а не реализатора."
        )


def _module_under(module: str, prefix: str) -> bool:
    """``module`` совпадает с ``prefix`` или лежит внутри него (по границам точек)."""
    return module == prefix or module.startswith(prefix + ".")


def _is_type_alias(obj: object) -> bool:
    """Является ли объект формой типа (алиасом), а не функцией, классом или значением."""
    return get_origin(obj) is not None or isinstance(obj, _ALIAS_TYPES)


def _iter_annotations(where: str, obj: object) -> Iterator[tuple[str, object]]:
    """Отдать ``(место, аннотация)`` для всего, что видно на публичной границе объекта."""
    # Алиасы проверяем первыми: на Python 3.10 isinstance(list[int], type) истинно,
    # и без этого порядка алиас ушёл бы в ветку класса.
    if _is_type_alias(obj):
        yield where, obj
    elif isinstance(obj, type):
        try:
            # include_extras=True сохраняет Annotated: метаданные (например, размерности
            # jaxtyping) не должны считаться типами — их отсекает _iter_carriers.
            hints = get_type_hints(obj, include_extras=True)
        except (NameError, TypeError) as exc:
            raise AssertionError(
                f"[ДОКТРИНА: Словарь границы] {where} — аннотации не разрешаются "
                f"в рантайме: {exc}.\n"
                f"Почему нельзя: тип, существующий только под if TYPE_CHECKING, клиент "
                f"не может ни импортировать, ни проверить; граница становится нечитаемой.\n"
                f"Как исправить: импортируй типы границы обычным import на уровне модуля."
            ) from exc
        for field_name, annotation in hints.items():
            yield f"{where}.{field_name}", annotation
        for method_name, method in _iter_class_methods(obj):
            yield from _iter_signature_annotations(f"{where}.{method_name}", method)
    elif callable(obj):
        yield from _iter_signature_annotations(where, obj)
    else:
        # Публичная константа: тип значения — тоже обещание (иначе бэкенд утечёт через неё).
        yield where, type(obj)


def _iter_signature_annotations(where: str, fn: object) -> Iterator[tuple[str, object]]:
    """Отдать аннотации параметров и возврата, пропуская неаннотированное.

    Отсутствие аннотаций — предмет правила о сигнатурах, а не о словаре; здесь важно
    не подсунуть проверке служебный объект ``inspect.Signature.empty``.
    """
    signature = _signature(fn)
    if signature.return_annotation is not inspect.Signature.empty:
        yield f"{where} -> возврат", signature.return_annotation
    for param_name, param in signature.parameters.items():
        if param.annotation is not inspect.Signature.empty:
            yield f"{where}.{param_name}", param.annotation


def _iter_carriers(annotation: object) -> Iterator[type]:
    """Рекурсивно достать из аннотации настоящие носители (конкретные классы).

    Служебные формы (``Union``, ``Literal``, ``Annotated``, параметры типов) носителями
    не считаются: проверяются только те классы, которые реально окажутся у клиента.
    """
    if annotation is None:
        yield type(None)
        return

    if isinstance(annotation, _ALIAS_TYPES):
        # NewType хранит базовый тип в __supertype__, TypeAliasType — в __value__.
        # У UnionType этих атрибутов нет: он раскроется через get_args ниже.
        for attribute in ("__supertype__", "__value__"):
            target = getattr(annotation, attribute, None)
            if target is not None:
                yield from _iter_carriers(target)
                return

    args = get_args(annotation)
    if not args:
        if isinstance(annotation, type):
            yield annotation
            # jaxtyping синтезирует класс вида Float[MyArray, "n"]: get_args пуст,
            # носитель массива лежит в атрибуте array_type — иначе он ушёл бы мимо фильтра.
            array_type = getattr(annotation, "array_type", None)
            if isinstance(array_type, type):
                yield array_type
        return

    origin = get_origin(annotation)
    if origin is Annotated:
        yield from _iter_carriers(args[0])  # остальное — метаданные, не типы
        return
    if origin in (Union, types.UnionType):
        # `X | None` и Optional[X] — синтаксическая склейка, а не носитель.
        for arg in args:
            yield from _iter_carriers(arg)
        return
    if isinstance(origin, type):
        yield origin  # list[int] -> list, Collection[Hit] -> Collection
    for arg in args:
        if isinstance(arg, (list, tuple)):
            # Callable[[int, str], float]: аргументы приходят вложенным списком.
            for item in arg:
                yield from _iter_carriers(item)
        else:
            yield from _iter_carriers(arg)


# --- Сигнатуры и эффекты ------------------------------------------------------


def assert_open_typed_signature(name: str, fn: object) -> None:
    """Сигнатура полностью типизирована и открыта для совместимых изменений.

    * аннотированы все параметры и возврат (кроме ``self`` / ``cls``);
    * нет ``*args`` / ``**kwargs``;
    * каждый параметр со значением по умолчанию — только по ключу (после ``*``).

    Применяется и к функциям, и к открытым методам публичных классов и Protocol.
    """
    signature = _signature(fn)
    assert signature.return_annotation is not inspect.Signature.empty, (
        f"[ДОКТРИНА: Сигнатура] {name} — нет аннотации возврата.\n"
        f"Почему нельзя: без типа возврата нельзя ни проверить утечку бэкенда, "
        f"ни обещать клиенту слабый интерфейс.\n"
        f"Как исправить: укажи -> Тип; для «ничего не возвращаю» пиши -> None."
    )
    for param_name, param in signature.parameters.items():
        if param_name in ("self", "cls"):
            continue  # служебный первый параметр метода не аннотируется
        assert param.annotation is not inspect.Signature.empty, (
            f"[ДОКТРИНА: Сигнатура] {name}.{param_name} — нет аннотации типа.\n"
            f"Почему нельзя: неизвестно, насколько слаб приём аргумента; операция может "
            f"тайно требовать конкретный класс вместо интерфейса.\n"
            f"Как исправить: аннотируй параметр в терминах словаря границы."
        )
        assert param.kind not in (
            inspect.Parameter.VAR_POSITIONAL,
            inspect.Parameter.VAR_KEYWORD,
        ), (
            f"[ДОКТРИНА: Сигнатура] {name} — запрещены *args/**kwargs в публичном API.\n"
            f"Почему нельзя: они прячут контракт — типы не проверить, а любой вызов "
            f"клиента формально «подходит», включая случайный (закон Хайрума).\n"
            f"Как исправить: перечисли параметры явно; для вариадичности принимай "
            f"коллекцию одним аннотированным параметром."
        )
        if param.default is not inspect.Signature.empty:
            assert param.kind is inspect.Parameter.KEYWORD_ONLY, (
                f"[ДОКТРИНА: Сигнатура] {name}.{param_name} — параметр с дефолтом "
                f"разрешено передавать позиционно.\n"
                f"Почему нельзя: позиция фиксирует порядок аргументов; вставка нового "
                f"параметра в середину сломает существующие вызовы.\n"
                f"Как исправить: поставь '*' перед первым необязательным параметром."
            )


def assert_has_deal_purity(name: str, fn: object) -> None:
    """На функции стоит маркер чистоты deal: ``@deal.pure`` (он же ``@deal.has()``).

    Проверяется только наличие маркера — то, что видно по сигнатуре. Фактическое
    отсутствие побочных эффектов в теле проверяют ``deal lint`` и ``ruff``.
    При падении печатается дамп интроспекции: если версия deal называет контракт
    иначе, это видно сразу и правится одним именем в ``_PURITY_CONTRACTS``.
    """
    try:
        from deal import introspection as deal_introspection
    except ImportError as exc:
        raise AssertionError(_MISSING_DEAL) from exc

    contracts = tuple(deal_introspection.get_contracts(fn))
    purity_markers: list[tuple[str, ...]] = []
    for contract in contracts:
        # Смотрим имена по всей цепочке наследования: Pure может быть как отдельным
        # классом, так и наследником Has. Приватные пути deal не трогаем.
        lineage = {cls.__name__ for cls in type(contract).__mro__}
        if lineage & _PURITY_CONTRACTS:
            purity_markers.append(tuple(getattr(contract, "markers", ()) or ()))

    assert any(not markers for markers in purity_markers), (
        f"[ДОКТРИНА: Чистота] {name} — нет маркера чистоты @deal.pure.\n"
        f"Почему нельзя: подсистема объявлена чистым ядром; без маркера клиент не отличит "
        f"расчёт от ввода-вывода, а deal lint не будет проверять тело функции.\n"
        f"Как исправить: повесь @deal.pure (или @deal.has()). Если функции действительно "
        f"нужны эффекты — она не в ядре: вынеси её в отдельный слой.\n"
        f"Что увидела интроспекция: "
        f"{[(type(c).__name__, getattr(c, 'markers', None)) for c in contracts]}\n"
        f"Если контракт чистоты с пустыми маркерами здесь есть, а тест падает — добавь "
        f"имя его класса в _PURITY_CONTRACTS в architecture/_helpers.py."
    )


def _signature(fn: object) -> inspect.Signature:
    """Сигнатура с аннотациями, разрешёнными в рантайме.

    ``eval_str=True`` вычисляет строковые аннотации (``from __future__ import annotations``).
    Неразрешимое имя — нарушение границы: тип, живущий только под ``if TYPE_CHECKING``,
    клиент в рантайме не получит.
    """
    try:
        return inspect.signature(fn, eval_str=True)
    except (NameError, TypeError, ValueError) as exc:
        raise AssertionError(
            f"[ДОКТРИНА: Сигнатура] {_label(fn)} — сигнатура не читается в рантайме: {exc}.\n"
            f"Почему нельзя: граница обязана быть интроспектируемой — иначе ни архитектор, "
            f"ни клиент не могут проверить, что именно обещано.\n"
            f"Как исправить: импортируй типы границы обычным import; для встроенных "
            f"и вариадичных объектов сделай свою типизированную обёртку."
        ) from exc


def _label(obj: object) -> str:
    """Квалифицированное имя объекта для сообщения об ошибке."""
    return f"{getattr(obj, '__module__', '?')}.{getattr(obj, '__qualname__', repr(obj))}"


# --- Левая граница: точечные свободы конкретных операций ----------------------


def assert_returns_protocol(fn: object) -> None:
    """Фабрика обещает только Protocol, а не конкретный класс (свобода представления).

    Допускаются обёртки ``Annotated[...]`` и параметризация протокола
    (``HarmonicBasis[float]``): свобода касается носителя, а не оформления аннотации.
    """
    returned = _unwrap_annotated(_signature(fn).return_annotation)
    assert returned is not inspect.Signature.empty, (
        f"[СВОБОДА: Представление] {_label(fn)} — нет аннотации возврата.\n"
        f"Как исправить: укажи -> ИмяПротокола."
    )
    origin = get_origin(returned) or returned  # HarmonicBasis[float] -> HarmonicBasis
    assert isinstance(origin, type) and _is_protocol(origin), (
        f"[СВОБОДА: Представление] {_label(fn)} — возврат {returned!r} не Protocol.\n"
        f"Почему нельзя: конкретный класс обещает клиенту все свои поля и методы; "
        f"свобода заменить реализацию исчезает (структурный закон Хайрума).\n"
        f"Как исправить: объяви Protocol с минимальным набором методов и укажи его в ->. "
        f"Реализация может не наследоваться от него — типизация структурная."
    )


def assert_return_not_subtype(fn: object, forbidden: Sequence[type]) -> None:
    """Возврат не усилен до запрещённого интерфейса (например, ``Sequence``).

    ``Annotated`` снимается обязательно: иначе ``Annotated[list[Hit], ...]`` молча
    проходил бы проверку, ведь у обёртки нет носителя-класса.
    ``forbidden`` — абстрактные классы (``collections.abc``), не Protocol: ``issubclass``
    с Protocol требует ``runtime_checkable`` и здесь сознательно не используется.
    """
    returned = _unwrap_annotated(_signature(fn).return_annotation)
    assert returned is not inspect.Signature.empty, (
        f"[СВОБОДА: Тип возврата] {_label(fn)} — нет аннотации возврата.\n"
        f"Как исправить: укажи -> Collection[...] или свой Protocol."
    )
    origin = get_origin(returned) or returned  # list[Hit] -> list, Collection[Hit] -> Collection
    for bad in forbidden:
        assert not (isinstance(origin, type) and issubclass(origin, bad)), (
            f"[СВОБОДА: Тип возврата] {_label(fn)} — возврат усилен до {bad.__name__}.\n"
            f"Почему нельзя: {bad.__name__} обещает порядок и индексы; клиент напишет "
            f"hits[0] и next(iter(...)) и станет зависеть от случайного порядка текущей "
            f"реализации (поведенческий закон Хайрума).\n"
            f"Как исправить: верни Collection[...] / Iterable[...] или свой Protocol "
            f"без порядка. Новый неупорядоченный тип пройдёт правило сам."
        )


def assert_param_is_abstract(fn: object, param_name: str) -> None:
    """Параметр принимает Protocol или абстрактный класс, а не конкретный (свобода клиента)."""
    signature = _signature(fn)
    assert param_name in signature.parameters, (
        f"[СВОБОДА: Приём аргументов] {_label(fn)} — нет параметра {param_name!r}.\n"
        f"Почему нельзя: имя параметра — часть обещания (вызов по ключу); его исчезновение "
        f"ломает клиентов, даже если типы остались прежними.\n"
        f"Как исправить: верни имя параметра либо осознанно обнови правило "
        f"в architecture/subsystems/ вместе с CONTRACT_<name>.md."
    )
    annotation = _unwrap_annotated(signature.parameters[param_name].annotation)
    assert annotation is not inspect.Signature.empty, (
        f"[СВОБОДА: Приём аргументов] {_label(fn)}.{param_name} — нет аннотации типа.\n"
        f"Как исправить: аннотируй параметр протоколом или абстрактным классом."
    )
    origin = get_origin(annotation) or annotation
    assert isinstance(origin, type) and _is_abstract_interface(origin), (
        f"[СВОБОДА: Приём аргументов] {_label(fn)}.{param_name} — принимается конкретный "
        f"тип {annotation!r} вместо интерфейса.\n"
        f"Почему нельзя: операция привязывает клиента к чужому конкретному классу; "
        f"подставить свою реализацию источника данных станет невозможно.\n"
        f"Как исправить: объяви Protocol с нужными методами или прими абстрактный класс "
        f"(abc.ABC с необреализованными методами / collections.abc)."
    )


def _unwrap_annotated(annotation: object) -> object:
    """Снять все слои ``Annotated`` и вернуть сам тип, возможно параметризованный.

    ``Annotated[float, Gt(0)]`` — расширенный тип, а не отдельная сущность: для свободы
    важен носитель внутри. Метаданные (ограничения значений) — правая граница, не наша.
    """
    while get_origin(annotation) is Annotated:
        annotation = get_args(annotation)[0]
    return annotation


def _is_protocol(tp: type) -> bool:
    """Является ли класс Protocol.

    Protocol выставляет классу атрибут ``_is_protocol``; публичного предиката
    (``typing.is_protocol``) до Python 3.13 нет, поэтому читаем атрибут.
    """
    return bool(getattr(tp, "_is_protocol", False))


def _is_abstract_interface(tp: type) -> bool:
    """Protocol, абстрактный класс с необреализованными методами или интерфейс collections.abc.

    Метакласс проверять нельзя (``isinstance(tp, abc.ABCMeta)``): его наследуют и
    конкретные потомки, поэтому ``Dipole(BaseSource)`` молча проходил бы как абстракция.
    """
    return (
        _is_protocol(tp)
        or inspect.isabstract(tp)
        or getattr(tp, "__module__", "") == "collections.abc"
    )
