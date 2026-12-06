# Навык: architect:boundaries (левая граница)

## Вход

- **Обязательный вход:**
  - `workflow/<id>/SPEC.md` (целевые пути, флаги Доктрины, белый список зависимостей, `axes_of_change`, `checklist` `R1..Rn`);
  - `target.usage_file` (клиентские сценарии эргономиста);
  - `architecture/_helpers.py`, `architecture/policies.py`, `architecture/test_doctrine.py`.
- **Опциональный вход (при повторе / правках):**
  - текущий `target.arch_test_file`;
  - `workflow/<id>/message.md` (вместе с встраиваемым режимом `_shared/modes/handle_request.md`).

## Алгоритм работы

### Шаг 1. Проверка `SPEC.md` и разбор `message.md`

- Сверь YAML-заголовок и текст `SPEC.md` на внутренние противоречия (например, `pinned_api` требует тип из `forbidden_public_types` или нарушает флаги `doctrine`). При противоречии внутри `SPEC.md` торг не ведётся — сразу верни `status: ESCALATE` (`to: human`, `basis: SPEC`) с двумя вариантами размена.
- Если на входе есть `message.md`, обработай его по `_shared/modes/handle_request.md`:
  - **Самовызов `REQUEST` от `architect:signatures` (`basis: TECHNICAL` / `AXIS`):** проверь, что запрашиваемая корректировка `policies.py` (например, расширение `allowed_type_prefixes`) или `target.arch_test_file` не открывает утечку `forbidden_public_types` и не закрывает оси `axes_of_change`. Если безопасно — внеси правку и верни обновлённый `HANDOFF`; иначе эскалируй или сформулируй ограничение.
  - **Запрос `REQUEST` от `ergonomist:write_usage` (`basis: ERGONOMICS`):** проверь, можно ли ослабить ограничение без нарушения `SPEC.md`, Доктрины и осей `A1..An`. Если пересечение пусто — сразу `ESCALATE` человеку.

### Шаг 2. Аудит `target.usage_file` по пяти измерениям (до правок в `architecture/`)

Прежде чем регистрировать политику и писать тесты свобод, проверь сценарии эргономиста как спецификацию клиентского API:

1. **Полнота и соответствие `SPEC.md`:** каждый пункт `R1..Rn` отражён в сценариях; пункты `kind: pinned_api` соблюдены дословно; сценарии не требуют сущностей из запрещённых зависимостей.
2. **Топология и запечатывание:** в `target.usage_file` нет импорта приватных `_`-имён и модулей из `dependencies.forbidden_public_types`.
3. **Носители и словарь границы:** клиентский код не завязывается на типы бэкендов и не мутирует объекты-переносчики данных (Доктрина требует `@dataclass(frozen=True)`).
4. **Сигнатуры и оси изменений (`axes_of_change`):**
   - необязательные параметры передаются по имени (Доктрина требует `KEYWORD_ONLY` после `*`);
   - клиент не опирается на свойства, которые обязаны остаться свободными по `A1..An`: не индексирует коллекцию, если порядок не обещан; не зависит от конкретного класса реализации, если представление должно скрываться за `Protocol`; не лезет в приватные поля/атрибуты бэкенда.
5. **Отказы и эффекты:** при `doctrine.require_base_error: true` сценарии `kind: error` перехватывают доменное исключение подсистемы (`*Error`), а не сырые ошибки сторонних библиотек; при `doctrine.pure: true` клиент не ожидает скрытого IO или глобального RNG.

**Правило ранней остановки:** если обнаружен хотя бы один конфликт, **не подстраивай `architecture/` под некорректный `usage_file`** и не переходи к `HANDOFF`. Остановись и верни `status: REQUEST` в `to: ergonomist:write_usage`, указав точный `basis` (`SPEC` | `DOCTRINE` | `AXIS`), `refs` и проверяемую формулировку ограничения (что именно клиентский код обязан/не имеет права делать).

### Шаг 3. Регистрация политики в `architecture/policies.py` (уровень подсистемы)

90% архитектурных правил подключаются одной записью `SubsystemPolicy` в кортеже `POLICIES` — без написания отдельных тестов:

- Добавь новую запись для `package=target.module` или обнови существующую (дубли `package` запрещены Доктриной; `package` обязан находиться внутри `PROJECT_ROOT = "mag_nav"`).
- Перенеси флаги из `SPEC.md`: `pure=doctrine.pure`, `require_base_error=doctrine.require_base_error`.
- Заполни `forbidden_type_prefixes` из `dependencies.forbidden_public_types` (префиксы `__module__` по границам точек, например `("sympy",)`).
- Заполни `forbid_imports` glob-шаблонами `pytest-archon` (где `*` перекрывает точки), изолируя модуль от вышележащих и посторонних слоёв проекта и запрещённых внешних библиотек, не входящих в `dependencies.allowed_project` / `dependencies.allowed_external` (например, для чистого ядра: `"mag_nav.ml*"`, `"mag_nav.sim*"`, `"matplotlib*"`, `"catboost*"` и неразрешённые соседние подпакеты `mag_nav.*`).
- Задай `allowed_type_prefixes` белым списком (`CORE_VOCABULARY + (target.module, ...)`) для модулей «узкой талии» или когда контракт должен гарантировать строго замкнутый словарь границы. Если `allowed_type_prefixes` задан, включи туда `target.module` и модули из `dependencies.allowed_project`, чьи типы законно участвуют в публичных аннотациях.
- Прямо над записью в `POLICIES` оставь короткий комментарий с идентификаторами `A1..An`, объясняющий, какие оси изменений защищает эта политика.
- Не трогай записи других подсистем и не меняй `CORE_VOCABULARY` без прямой необходимости.

### Шаг 4. Точечные свободы в `target.arch_test_file` (уровень конкретных операций)

Пиши `target.arch_test_file` **только** для свобод конкретных функций/методов, которые нельзя выразить на уровне всего модуля в `policies.py`. Не дублируй 8 автоматических правил из `test_doctrine.py`.

Пройди по публичным операциям, вытекающим из `target.usage_file` и `SPEC.md`, и для каждой оси `A1..An` реши, какой из трёх паттернов левой границы нужен:

1. **Свобода представления (скрыть конкретный класс реализации за абстрактным интерфейсом):** фабрика/конструктор возвращает `Protocol` → `assert_returns_protocol(mod.func)`.
2. **Свобода порядка / слабость возвращаемого типа:** операция намеренно не гарантирует порядок или индексацию → `assert_return_not_subtype(mod.func, forbidden=(Sequence,))`.
3. **Свобода клиента (приём любого совместимого объекта вместо конкретного класса):** параметр принимает `Protocol`, абстрактный `ABC` или интерфейс `collections.abc` → `assert_param_is_abstract(mod.func, param_name="...")`.

**Обязательные правила оформления `target.arch_test_file`:**
- В docstring каждого теста зафиксируй **причину свободы** со ссылкой на ось `A*` из `SPEC.md` (что именно мы оставляем свободным для будущей замены — вместо удалённого `CONTRACT_*.md`).
- Используй только готовые функции из `architecture._helpers` — не пиши кастомные классы-чекеры, самодельный парсинг AST, вызовы функций подсистемы, мок-объекты или хаос-обёртки.
- Если локальных свобод на уровне конкретных операций нет (всех ограничений из `policies.py` достаточно), файл `target.arch_test_file` можно не создавать — явно укажи это в `HANDOFF`.

### Шаг 5. Формирование `HANDOFF` для `architect:signatures`

Зафиксируй в `RESULT.details` исчерпывающую спецификацию публичной границы для следующего навыка:
- полный состав `__all__` (`target.module`): функции, `Protocol`, `@dataclass(frozen=True)`, исключения `*Error`, публичные алиасы типов (если нужны);
- какие операции защищены тестами в `target.arch_test_file` и какими именно свободами (`A1..An`);
- словарь границы (`forbidden_type_prefixes`, `allowed_type_prefixes`) и разрешённые зависимости из `SPEC.md`;
- привязка публичных операций и доменных ошибок к пунктам `R1..Rn` и `pinned_api`.

## Справочник использования `architecture/`

### Реестр `architecture/policies.py`

- `PROJECT_ROOT = "mag_nav"` — корень сканирования графа импортов.
- `CORE_VOCABULARY = ("builtins", "typing", "collections.abc", "numpy", "jaxtyping")` — базовый словарь чистого ядра.
- Поля `SubsystemPolicy` (`@dataclass(frozen=True)`):
  - `package: str` — импортируемое имя модуля/пакета (одиночный `.py`-файл равноправен пакету);
  - `pure: bool = False` — включает Правило 8 (`@deal.pure` на каждой публичной функции верхнего уровня);
  - `require_base_error: bool = False` — включает Правило 7 (единый корень `*Error` в `__all__`);
  - `forbid_imports: tuple[str, ...] = ()` — glob-шаблоны `pytest-archon`, где `*` перекрывает точки (`"mag_nav.ml*"` запрещает весь подпакет);
  - `forbidden_type_prefixes: tuple[str, ...] = ()` — чёрный список префиксов `__module__` по границам точек (`"sympy"` ловит `sympy.core.expr`, но не `sympytools`);
  - `allowed_type_prefixes: tuple[str, ...] = ()` — белый список префиксов `__module__`; пустой кортеж означает «не задан».

### Что уже проверяет `architecture/test_doctrine.py` автоматически (не дублировать в `subsystems/`)

Для каждой записи в `POLICIES` автоматически выполняются 8 правил (плюс проверка целостности самого реестра `POLICIES`):
1. Явный непустой `__all__` без `_`-имён; все объявленные имена существуют в модуле.
2. Запечатывание: никто вне подсистемы не импортирует `package._*` и `package.*._*`.
3. Изоляция слоёв по `forbid_imports`.
4. Чистота словаря границы: рекурсивный обход классов, алиасов типов (`UnionType`, `Annotated`, `NewType`, `TypeAliasType`, `GenericAlias`), полей, методов, сигнатур, констант и `array_type` у `jaxtyping` — запрет приватных `_`-модулей внутри `mag_nav`, `forbidden_type_prefixes` и типов вне `allowed_type_prefixes`.
5. Открытые типизированные сигнатуры для **всех** публичных функций и открытых методов классов/`Protocol` (`classmethod`, `staticmethod`, `property`, `__call__`): аннотированы все параметры (кроме `self`/`cls`) и возврат, запрещены `*args`/`**kwargs`, все параметры с дефолтами — только `KEYWORD_ONLY` (после `*`).
6. Все публичные `@dataclass` обязаны быть `frozen=True`.
7. При `require_base_error=True` — ровно один корневой класс исключения в `__all__`, от которого наследуются все остальные публичные исключения модуля.
8. При `pure=True` — на каждой публичной функции верхнего уровня стоит `@deal.pure` (или `@deal.has()`).

### Функции `architecture/_helpers.py`

**Точечные проверки левой границы (основной инструментарий для `target.arch_test_file`):**
- `assert_returns_protocol(fn: object) -> None` — проверяет, что возврат `fn` (после снятия `Annotated` и `get_origin` для дженерик-протоколов) является `typing.Protocol`.
- `assert_return_not_subtype(fn: object, forbidden: Sequence[type]) -> None` — проверяет, что возврат `fn` (после снятия `Annotated`) не является подклассом ни одного абстрактного класса из `forbidden` (например, `(Sequence,)` из `collections.abc`; `Protocol` в `forbidden` передавать нельзя).
- `assert_param_is_abstract(fn: object, param_name: str) -> None` — проверяет, что параметр `param_name` присутствует в сигнатуре `fn` и аннотирован `Protocol`, абстрактным классом с нереализованными методами (`inspect.isabstract`) или интерфейсом `collections.abc`.

**Функции Доктрины (уже вызываются в `test_doctrine.py`, в `subsystems/` не повторять):**
- `iter_public_objects(package: str)`, `iter_public_functions(package: str)`, `iter_public_operations(package: str)`;
- `assert_sealed(package: str, root: str)`;
- `assert_forbidden_imports(package: str, forbidden: Sequence[str], root: str)`;
- `assert_boundary_types(package: str, forbidden_prefixes: Sequence[str] = (), allowed_prefixes: Sequence[str] = ())`;
- `assert_open_typed_signature(name: str, fn: object)`;
- `assert_has_deal_purity(name: str, fn: object)`.

## Выход

- Обновлённый `architecture/policies.py` и (при наличии локальных свобод) созданный/обновлённый `target.arch_test_file`.
- В самом конце ответа — ровно один YAML-блок `RESULT` по `_shared/OUTPUT_CONTRACT.md`:
  - **Штатная передача:** `from: architect:boundaries`, `status: HANDOFF`, `to: architect:signatures`, `basis: AXIS` (или `SPEC`), `refs: [...]`, в `details` — полная спецификация границы для скелета модуля.
  - **Конфликт с `usage_file`:** `status: REQUEST`, `to: ergonomist:write_usage`, `basis: SPEC | DOCTRINE | AXIS`, `refs: [...]`, в `details` — основание, проверяемое ограничение и затронутые места в `target.usage_file` (файлы в `architecture/` при остановке на конфликте можно не менять или менять только в безусловной части).
  - **Эскалация человеку:** `status: ESCALATE`, `to: human`, `basis: SPEC | AXIS | DOCTRINE`, `refs: [...]`, в `details` — суть конфликта и ровно 2 конкретных варианта размена (`Вариант А` vs `Вариант Б`).
