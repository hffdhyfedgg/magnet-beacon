"""Декларативный реестр подсистем: единственное место с именами пакетов и модулей.

Одна запись ``SubsystemPolicy`` подключает подсистему ко всем правилам доктрины
из ``test_doctrine.py``. Никакого наследования правил и мутирующих чекеров: плоский
замороженный dataclass плюс функции-проверки. Наследование позволило бы тихо ослабить
родительский запрет, а этого доктрина допускать не должна.

Порядок работы архитектора:

1. добавить запись в ``POLICIES`` (это 90% работы: изоляция слоёв, словарь границы,
   сигнатуры, чистота, ошибки, неизменяемость объектов-переносчиков);
2. если у конкретных операций есть локальные свободы — дописать 10–20 строк
   в ``architecture/subsystems/test_<name>.py``;
3. причины локальных свобод фиксировать прямо в комментариях ``policies.py``
   и docstrings тестов ``architecture/subsystems/test_<name>.py``.

Разница механизмов, о которой легко забыть:

* ``forbid_imports`` — glob-шаблоны pytest-archon, ``*`` перекрывает точки:
  ``"mag_nav.ml*"`` запрещает весь подпакет;
* ``forbidden_type_prefixes`` / ``allowed_type_prefixes`` — префиксы имён модулей
  по границам точек: ``"sympy"`` ловит ``sympy.core.expr``, но не ``sympytools``;
* ``allowed_project_imports`` / ``allowed_external_imports`` — префиксы имён модулей
  по границам точек, но с обратной полярностью пустого значения: ``()`` — «ноль
  зависимостей» (как в SPEC.md), ``None`` — «не объявлено, правило 9 не применяется».
"""

from dataclasses import dataclass

PROJECT_ROOT = "mag_nav"
"""Корень дерева, которое сканируется на импорты (запечатывание и изоляция слоёв)."""

CORE_VOCABULARY = ("builtins", "typing", "collections.abc", "numpy", "jaxtyping")
"""Базовый словарь математического ядра: только эти термины обещаны клиенту.

Расширение — решение архитектора. Если в словаре появился новый модуль стандартной
библиотеки (например, ``enum`` или ``datetime``) или библиотека размерностей, его
добавляют сюда осознанно, а не «чтобы тест позеленел».
"""


@dataclass(frozen=True, kw_only=True)
class SubsystemPolicy:
    """Правила одной подсистемы, применяемые ко всей её публичной границе.

    Атрибуты:
        package: полное имя пакета или модуля подсистемы; в нём обязан быть непустой
            ``__all__``. Подсистема-модуль (``mag_nav/convention.py``) равноправна пакету.
        pure: подсистема — чистое ядро; каждая публичная функция помечена ``@deal.pure``.
        require_base_error: у подсистемы обязан быть единый корень иерархии исключений.
        forbid_imports: glob-шаблоны модулей, которые подсистеме нельзя импортировать.
        forbidden_type_prefixes: чёрный список бэкендов в публичных аннотациях.
        allowed_type_prefixes: белый список словаря границы; пустой — «не задан»,
            работает только чёрный список и запрет приватных модулей.
        allowed_project_imports: белый список проектных модулей — перенос
            ``dependencies.allowed_project`` из SPEC.md. Префиксы по границам точек.
        allowed_external_imports: белый список сторонних библиотек — перенос
            ``dependencies.allowed_external`` из SPEC.md. Стандартная библиотека
            разрешена всегда и в список не входит.

    Чёрный список удобен на старте («не пускать sympy»), белый — для узкой талии
    («только эти термины и ничего больше»). Их можно задавать одновременно.

    Осторожно с полярностью пустого значения: у ``allowed_type_prefixes`` пустой кортеж
    означает «словарь не задан», а у двух списков зависимостей — «ноль зависимостей»,
    как и написано в SPEC.md. Дефолта у списков зависимостей намеренно нет: для новой
    подсистемы их нельзя забыть, а ``None`` проставляется явно только у старых подсистем
    без SPEC.md (половина списка — ошибка правила 9).
    """

    package: str
    allowed_project_imports: tuple[str, ...] | None
    allowed_external_imports: tuple[str, ...] | None
    pure: bool = False
    require_base_error: bool = False
    forbid_imports: tuple[str, ...] = ()
    forbidden_type_prefixes: tuple[str, ...] = ()
    allowed_type_prefixes: tuple[str, ...] = ()


POLICIES: tuple[SubsystemPolicy, ...] = (
    # Узкая талия: общие соглашения (единицы, оси, порядок координат). Это модуль
    # mag_nav/convention.py, нижний слой: не знает ни про кого сверху, а словарь
    # границы задан белым списком.
    SubsystemPolicy(
        package="mag_nav.convention",
        pure=True,
        allowed_type_prefixes=CORE_VOCABULARY + ("mag_nav.convention",),
        forbid_imports=(
            "mag_nav.symbolic*",
            "mag_nav.navigation*",
            "mag_nav.signal*",
            "mag_nav.source*",
            "mag_nav.ml*",
            "mag_nav.sim*",
        ),
        # Подсистема без SPEC.md: правило 9 явно отключено.
        allowed_project_imports=None,
        allowed_external_imports=None,
    ),
    # Символьные гармоники. Ось изменений — способ вычисления: завтра SymPy может
    # быть заменён на численный бэкенд, поэтому его типы не имеют права утечь наружу.
    SubsystemPolicy(
        package="mag_nav.symbolic.harmonics",
        pure=True,
        require_base_error=True,
        forbid_imports=("mag_nav.ml*", "mag_nav.sim*", "matplotlib*", "catboost*"),
        forbidden_type_prefixes=("sympy",),
        # dependencies из workflow/001_harmonics/SPEC.md. Белый список сильнее чёрного
        # выше; чёрный оставлен как явный, читаемый запрет слоёв.
        allowed_project_imports=("mag_nav.convention",),
        allowed_external_imports=("numpy", "jaxtyping", "deal", "sympy"),
    ),
    # Источники поля: слой данных. Не знает про обучение и симуляцию; словарь границы
    # пока держим чёрным списком — белый введём, когда словарь устоится.
    SubsystemPolicy(
        package="mag_nav.source",
        forbid_imports=("mag_nav.ml*", "mag_nav.sim*"),
        # Подсистема без SPEC.md: правило 9 явно отключено.
        allowed_project_imports=None,
        allowed_external_imports=None,
    ),
)
