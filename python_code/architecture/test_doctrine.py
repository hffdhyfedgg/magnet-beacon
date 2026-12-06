"""Доктрина проекта: правила, слепые к именам функций.

Всё перечисленное здесь применяется автоматически к каждой подсистеме из ``POLICIES``.
Архитектор не проверяет это руками и не пишет по тесту на функцию: подключение
подсистемы — одна запись в ``policies.py``.

Чего в этом файле нет и быть не должно:

* точечные свободы конкретных операций («build_basis отдаёт Protocol», «list_terms
  не обещает порядок») — это ``architecture/subsystems/test_<name>.py``;
* инварианты значений, размерности, неизменяемость массивов в рантайме, сверка
  с эталоном — правая граница (публичный скелет модуля) и ``tests/``;
* гигиена кода (print, open, глобальный генератор случайных чисел) — ``ruff``
  в ``pyproject.toml``, а не самодельные обходы синтаксического дерева;
* регрессии на баги самих проверок — ``architecture/test_helpers_self.py``.

Каждое сообщение об ошибке — инструкция: что сломано, почему так нельзя, как исправить.
"""

import dataclasses

import pytest

from architecture._helpers import (
    assert_allowed_imports,
    assert_boundary_types,
    assert_forbidden_imports,
    assert_has_deal_purity,
    assert_open_typed_signature,
    assert_sealed,
    iter_public_functions,
    iter_public_objects,
    iter_public_operations,
)
from architecture.policies import POLICIES, PROJECT_ROOT, SubsystemPolicy

# Один и тот же набор параметров для всех правил: имя подсистемы видно в отчёте pytest.
for_each_subsystem = pytest.mark.parametrize("policy", POLICIES, ids=lambda p: p.package)


def test_doctrine_registry_is_alive() -> None:
    """Реестр подсистем не пуст, без дублей и внутри PROJECT_ROOT.

    Страховка от «выключения доктрины»: пустой POLICIES делает все параметризованные
    правила молча зелёными, а опечатка в имени уводит сканирование импортов в чужое дерево.
    """
    assert POLICIES, (
        "[ДОКТРИНА: Реестр] POLICIES пуст.\n"
        "Почему нельзя: без записей ни одно правило не применяется — архитектура "
        "выглядит зелёной, ничего не проверяя.\n"
        "Как исправить: зарегистрируй подсистемы в architecture/policies.py."
    )
    packages = [policy.package for policy in POLICIES]
    duplicates = sorted({name for name in packages if packages.count(name) > 1})
    assert not duplicates, (
        f"[ДОКТРИНА: Реестр] дубли в POLICIES: {duplicates}.\n"
        f"Почему нельзя: две записи об одной подсистеме могут задавать разные запреты, "
        f"и непонятно, какой из них обещан.\n"
        f"Как исправить: оставь одну запись, объединив ограничения."
    )
    for name in packages:
        assert name == PROJECT_ROOT or name.startswith(PROJECT_ROOT + "."), (
            f"[ДОКТРИНА: Реестр] подсистема {name} вне дерева {PROJECT_ROOT}.\n"
            f"Почему нельзя: топология сканируется внутри PROJECT_ROOT, и запреты "
            f"для чужого дерева просто не сработают.\n"
            f"Как исправить: поправь имя подсистемы или PROJECT_ROOT."
        )


@for_each_subsystem
def test_doctrine_boundary_is_explicit(policy: SubsystemPolicy) -> None:
    """Правило 1. Публичная граница объявлена явно: непустой ``__all__`` без приватных имён."""
    # Разворачиваем генератор в список: проверка __all__ живёт внутри iter_public_objects
    # и должна сработать именно здесь.
    objects = list(iter_public_objects(policy.package))
    private_names = [name for name, _ in objects if name.startswith("_")]
    assert not private_names, (
        f"[ДОКТРИНА: Граница] {policy.package}.__all__ содержит приватные имена: {private_names}.\n"
        f"Почему нельзя: подчёркивание и попадание в __all__ противоречат друг другу; "
        f"клиент не понимает, что обещано, а что случайно доступно.\n"
        f"Как исправить: убери имя из __all__ либо сделай его публичным (без подчёркивания) "
        f"и опиши контракт."
    )


@for_each_subsystem
def test_doctrine_subsystem_is_sealed(policy: SubsystemPolicy) -> None:
    """Правило 2. Запечатывание: приватные модули подсистемы никто извне не импортирует."""
    assert_sealed(policy.package, PROJECT_ROOT)


@for_each_subsystem
def test_doctrine_layers_are_isolated(policy: SubsystemPolicy) -> None:
    """Правило 3. Изоляция слоёв: соблюдён ``forbid_imports`` подсистемы."""
    assert_forbidden_imports(policy.package, policy.forbid_imports, PROJECT_ROOT)


@for_each_subsystem
def test_doctrine_boundary_vocabulary_is_clean(policy: SubsystemPolicy) -> None:
    """Правило 4. Словарь границы: ни приватных типов, ни бэкендов, ни лишних источников.

    Проверяются и алиасы типов из ``__all__``: через ``X | None`` или ``NewType``
    бэкенд утекает так же, как через сигнатуру.
    """
    assert_boundary_types(
        policy.package,
        forbidden_prefixes=policy.forbidden_type_prefixes,
        allowed_prefixes=policy.allowed_type_prefixes,
    )


@for_each_subsystem
def test_doctrine_signatures_are_open_and_typed(policy: SubsystemPolicy) -> None:
    """Правило 5. Сигнатуры типизированы, без ``*args``/``**kwargs``, дефолты — по ключу.

    Обходятся не только функции подсистемы, но и открытые методы публичных классов
    и Protocol (включая classmethod, staticmethod, property и __call__): у протокола
    именно методы и есть обещание, слепая зона здесь обесценивала бы правило.
    """
    for name, operation in iter_public_operations(policy.package):
        assert_open_typed_signature(name, operation)


@for_each_subsystem
def test_doctrine_public_dataclasses_are_frozen(policy: SubsystemPolicy) -> None:
    """Правило 6. Неизменяемые объекты-переносчики данных на границе.

    DTO («data transfer object» — объект-переносчик данных), пересекающий границу
    подсистемы, не должен меняться клиентом: иначе он становится скрытым каналом
    связи между слоями.
    """
    for name, obj in iter_public_objects(policy.package):
        if isinstance(obj, type) and dataclasses.is_dataclass(obj):
            assert obj.__dataclass_params__.frozen, (
                f"[ДОКТРИНА: DTO] {policy.package}.{name} — изменяемый dataclass.\n"
                f"Почему нельзя: клиент сможет мутировать объект на границе подсистемы "
                f"и незаметно повлиять на чужое состояние.\n"
                f"Как исправить: замени @dataclass на @dataclass(frozen=True); "
                f"для новых значений делай новый объект (dataclasses.replace)."
            )


@for_each_subsystem
def test_doctrine_single_error_root(policy: SubsystemPolicy) -> None:
    """Правило 7 (``require_base_error=True``). У подсистемы один корень иерархии ошибок.

    Клиент должен уметь поймать любую ошибку подсистемы одним ``except``, не перечисляя
    её внутренние виды и не ловя чужие исключения.
    """
    if not policy.require_base_error:
        return
    exc_types = [
        (name, obj)
        for name, obj in iter_public_objects(policy.package)
        if isinstance(obj, type) and issubclass(obj, Exception)
    ]
    suggested = policy.package.split(".")[-1].title() + "Error"
    assert exc_types, (
        f"[ДОКТРИНА: Ошибки] в {policy.package}.__all__ не объявлено ни одного исключения.\n"
        f"Почему нельзя: подсистема будет бросать чужие ошибки (ValueError, KeyError), "
        f"и клиент не сможет отделить наш отказ от своего бага.\n"
        f"Как исправить: объяви {suggested}(Exception) и добавь его в __all__."
    )
    # Корень — тот класс, от которого наследуются все остальные публичные исключения.
    roots = [t for _, t in exc_types if all(issubclass(other, t) for _, other in exc_types)]
    assert len(roots) == 1, (
        f"[ДОКТРИНА: Ошибки] в {policy.package} нет единого корня иерархии: "
        f"{[n for n, _ in exc_types]}.\n"
        f"Почему нельзя: два независимых корня заставляют клиента писать два except "
        f"и следить за нашим внутренним делением ошибок.\n"
        f"Как исправить: отнаследуй все публичные исключения подсистемы от одного "
        f"базового *Error и оставь его в __all__."
    )


@for_each_subsystem
def test_doctrine_pure_core_is_marked(policy: SubsystemPolicy) -> None:
    """Правило 8 (``pure=True``). Каждая публичная функция ядра помечена ``@deal.pure``.

    Только функции верхнего уровня: объявления Protocol тел не имеют, а маркер чистоты
    ставится на реализацию. Поведение методов проверяется на правой границе и в tests/.
    """
    if not policy.pure:
        return
    for name, fn in iter_public_functions(policy.package):
        assert_has_deal_purity(name, fn)


@for_each_subsystem
def test_doctrine_dependencies_are_whitelisted(policy: SubsystemPolicy) -> None:
    """Правило 9. Белый список зависимостей из ``SPEC.md`` (пара к правилу 3).

    Правило 3 говорит «эти слои нельзя», это — «можно только это»: белый список ловит
    и заранее не названные библиотеки. Списки заполняются вместе и переносятся
    из блока ``dependencies`` неизменяемого SPEC.md; ``None`` в обоих полях означает,
    что у подсистемы нет SPEC.md, и правило не применяется.

    Номер 9, а не 3-bis: нумерация правил уже цитируется в переписке и приёмке,
    перенумеровывать существующие восемь дороже, чем дописать девятую.
    """
    assert_allowed_imports(
        policy.package,
        allowed_project=policy.allowed_project_imports,
        allowed_external=policy.allowed_external_imports,
        root=PROJECT_ROOT,
    )
