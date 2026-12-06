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
3. объяснить оси будущих изменений в ``architecture/CONTRACT_<name>.md``.

Разница механизмов, о которой легко забыть:

* ``forbid_imports`` — glob-шаблоны pytest-archon, ``*`` перекрывает точки:
  ``"mag_nav.ml*"`` запрещает весь подпакет;
* ``forbidden_type_prefixes`` / ``allowed_type_prefixes`` — префиксы имён модулей
  по границам точек: ``"sympy"`` ловит ``sympy.core.expr``, но не ``sympytools``.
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


@dataclass(frozen=True)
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

    Чёрный список удобен на старте («не пускать sympy»), белый — для узкой талии
    («только эти термины и ничего больше»). Их можно задавать одновременно.
    """

    package: str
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
    ),
    # Символьные гармоники. Ось изменений — способ вычисления: завтра SymPy может
    # быть заменён на численный бэкенд, поэтому его типы не имеют права утечь наружу.
    SubsystemPolicy(
        package="mag_nav.symbolic.harmonics",
        pure=True,
        require_base_error=True,
        forbid_imports=("mag_nav.ml*", "mag_nav.sim*", "matplotlib*", "catboost*"),
        forbidden_type_prefixes=("sympy",),
    ),
    # Источники поля: слой данных. Не знает про обучение и симуляцию; словарь границы
    # пока держим чёрным списком — белый введём, когда словарь устоится.
    SubsystemPolicy(
        package="mag_nav.source",
        forbid_imports=("mag_nav.ml*", "mag_nav.sim*"),
    ),
)
