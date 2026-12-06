# Навык: architect:signatures (правая граница)

## Вход

- **Обязательный вход:**
  - `workflow/<id>/SPEC.md`;
  - `target.usage_file`;
  - `architecture/policies.py` и (если создан) `target.arch_test_file`;
  - публичные интерфейсы модулей из `dependencies.allowed_project`;
  - `workflow/<id>/message.md` (`HANDOFF` от `architect:boundaries` на первичном проходе или `REQUEST` на повторном) вместе с `_shared/modes/handle_request.md`.
- **Опциональный вход (на повторном проходе / после чекеров):**
  - текущий `target.file`;
  - `workflow/<id>/check_output.txt` (вывод упавших `pyright`, `pytest architecture/`, `ruff check`).

## Алгоритм работы

### Шаг 1. Диагностика входящих ошибок и сообщений (если это не первичный проход)

- Если передан `check_output.txt`, сгруппируй все падения по причине до начала правок:
  - **Падения `pyright`:** несовпадение имён, аргументов, возвращаемых типов или размерностей `jaxtyping` между `target.usage_file` и `target.file`, либо ошибки в аннотациях/протоколах.
  - **Падения `pytest architecture/`:** нарушение правил `test_doctrine.py` (следуй встроенным блокам `Почему нельзя` и `Как исправить` в выводе ошибки) или локальных свобод из `target.arch_test_file`.
  - **Падения `ruff`:** нарушение доктрины чистоты (`T201`, `NPY002`, `TID251`) или гигиены импортов.
- Определи, где лежит корень каждой ошибки:
  - исправляется внутри `target.file` без нарушения `HANDOFF` и Доктрины → правь `target.file`;
  - требует правки `architecture/policies.py` или `target.arch_test_file` → переходи к самовызову `REQUEST -> architect:boundaries` (Шаг 4);
  - вызвано несовместимым вызовом в `target.usage_file`, который нельзя поддержать без нарушения Доктрины или `SPEC.md` → переходи к `REQUEST -> ergonomist:write_usage` (Шаг 5).
- Если передан `message.md`, выполни правила `_shared/modes/handle_request.md`.

### Шаг 2. Проектирование и запись скелета `target.file`

Собери `target.file` как точное пересечение `HANDOFF`, `target.usage_file` и `SPEC.md`:

1. **Импорты и изоляция зависимостей.**
   - Импортируй только стандартную библиотеку, разрешённые модули из `dependencies.allowed_project` и библиотеки из `dependencies.allowed_external`.
   - Ни один тип из `dependencies.forbidden_public_types` не должен попадать в публичные аннотации, поля DTO, методы `Protocol`, алиасы или константы.
   - Все типы, участвующие в публичных аннотациях, импортируются **обычным верхнеуровневым `import`** (см. соглашения ниже).

2. **Явная граница (`__all__`).**
   - Объяви явный `__all__` (`list[str]` или `tuple[str, ...]`) строго в соответствии с `HANDOFF` и `target.usage_file`, без `_`-имён и без случайных реэкспортов.

3. **Иерархия доменных исключений.**
   - При `doctrine.require_base_error: true` объяви единый корневой класс `<Subsystem>Error(Exception)` в `__all__`. Все остальные публичные исключения подсистемы (если они нужны по `SPEC.md` / `usage_file`) обязаны наследоваться от него.

4. **Носители данных и абстрактные интерфейсы.**
   - Для объектов, чьё внутреннее представление оставлено свободным (`A1..An`, `target.arch_test_file`), объяви `typing.Protocol` с минимально достаточным набором публичных `@property` и методов (тела методов `Protocol` — `...`).
   - Для публичных объектов-переносчиков данных объяви `@dataclass(frozen=True)` с полностью аннотированными полями.

5. **Публичные функции и правая граница (`jaxtyping`, `Annotated`, `@deal.*`).**
   - Воспроизведи все публичные функции и сигнатуры, требуемые `target.usage_file`, `HANDOFF` и `pinned_api`.
   - Переведи математические требования и краевые случаи из `SPEC.md` в проверяемые аксиомы правой границы:
     - размерности и типы массивов — через `jaxtyping`;
     - ограничения скаляров и доменов — через `Annotated` и/или `@deal.pre`, `@deal.post`;
     - чистоту функций верхнего уровня при `doctrine.pure: true` — через `@deal.pure`.
   - **Критерий точности контракта:** контракт должен отсекать заведомо бессмысленные реализации и невалидные входы (неверные размерности, `NaN`/`Inf`, отрицательные физически положительные величины), но **не вписывать** случайные ограничения на алгоритм или порядок, которые противоречат `axes_of_change`.
   - **Тела функций:** каждая публичная функция и каждый конкретный метод (не в `Protocol`) в скелете содержит **только** краткий docstring (что обещано снаружи и какие ошибки возможны, без рецептов реализации) и тело `raise NotImplementedError`.

### Шаг 3. Самопроверка перед выдачей результата

Проверь `target.file` мысленно по всем трём чекерам:
- **Стыковка с `target.usage_file` (`pyright`):** каждый импорт, вызов, имя keyword-аргумента, доступ к атрибуту/свойству, тип результата и класс исключения в `pytest.raises(...)` в `target.usage_file` строго согласуются с `target.file`.
- **Соответствие Доктрине (`pytest architecture/`):**
  - непустой `__all__` без `_`-имён;
  - все типы границы разрешаются при `inspect.signature(fn, eval_str=True)` и `get_type_hints(cls, include_extras=True)` (нет `if TYPE_CHECKING:` для типов границы);
  - у всех публичных функций и открытых методов классов/`Protocol` (`classmethod`, `staticmethod`, `property`, `__call__`) аннотированы все параметры (кроме `self`/`cls`) и возврат;
  - нет `*args`/`**kwargs`, все параметры со значением по умолчанию стоят после `*`;
  - все публичные `@dataclass` имеют `frozen=True`;
  - единый корень `*Error` (при `require_base_error: true`);
  - `@deal.pure` на каждой публичной функции верхнего уровня (при `pure: true`);
  - все импорты укладываются в белый список `allowed_project_imports` / `allowed_external_imports` из `policies.py` (стандартная библиотека разрешена всегда);
  - соблюдены все точечные проверки из `target.arch_test_file`.
- **Чистота (`ruff`):** нет `print`, `open`, глобального `random` и глобального `np.random.<func>`.

### Шаг 4. Самовызов `REQUEST -> architect:boundaries`

Если в ходе типизации выяснилось, что без правки `architecture/` контракт не собрать (например, в `policies.py` с белым списком `allowed_type_prefixes` нужно осознанно разрешить модуль стандартной библиотеки вроде `enum`, либо точечный тест в `target.arch_test_file` конфликтует с законным типом из `SPEC.md`), **не изменяй `architecture/` сам**. Верни `status: REQUEST`, `to: architect:boundaries`, `basis: TECHNICAL` (или `AXIS` / `SPEC`), `refs: [...]` с точной формулировкой необходимого изменения и его обоснованием.

### Шаг 5. Запрос `REQUEST -> ergonomist:write_usage` или `ESCALATE`

- Если вызов в `target.usage_file` невозможно типизировать без нарушения `SPEC.md`, Доктрины (например, позиционная передача опционального параметра, мутация DTO, требование типа бэкенда) или локальной свободы из `target.arch_test_file`, верни `status: REQUEST`, `to: ergonomist:write_usage`, `basis: DOCTRINE | SPEC | AXIS`, `refs: [...]` с проверяемым ограничением и точными строками/тестами в `target.usage_file`.
- Если обнаружено противоречие внутри `SPEC.md` или пустое пересечение требований — верни `status: ESCALATE`, `to: human` с двумя конкретными вариантами размена (`Вариант А` vs `Вариант Б`).

## Соглашения правой границы

- **Никакого `if TYPE_CHECKING:` для типов границы.** `architecture/_helpers.py` интроспектирует сигнатуры и классы в рантайме импорта через `inspect.signature(fn, eval_str=True)` и `get_type_hints(cls, include_extras=True)`. Любой тип, скрытый под `if TYPE_CHECKING:`, вызовет `NameError` в `pytest architecture/`. Импортируй типы границы обычным верхнеуровневым `import`.
- **Открытость сигнатур (Правило 5 Доктрины):**
  - Действует не только на функции модуля, но и на открытые методы публичных классов и `Protocol` (`classmethod`, `staticmethod`, `property`, `__call__`).
  - Обязательные позиционные/именованные аргументы → `*` → все опциональные параметры со значениями по умолчанию (`def build_basis(*, max_degree: int, normalized: bool = True) -> HarmonicBasis:`).
  - `*args` и `**kwargs` запрещены; вариадичность выражается типизированной коллекцией.
- **Особенности `Protocol` и точечных проверок `_helpers.py`:**
  - Методы `Protocol` имеют тело `...`; собственный `__init__` у `Protocol` не объявляется.
  - На функциях, проверяемых точечными тестами `assert_returns_protocol`, `assert_return_not_subtype` и `assert_param_is_abstract`, указывай `Protocol` / абстрактный тип напрямую (допускается обёртка `Annotated[...]` и параметризация вроде `MyProto[float]`), но **не** прячь его за `type Alias = ...` (`TypeAliasType`), `NewType` или `Union` (вида `list[X] | None`), так как текущая интроспекция в `_helpers.py` разворачивает в этих проверках только `Annotated`.
- **Чистота (`@deal.pure`) и контракты (`@deal.pre` / `@deal.post`):**
  - При `doctrine.pure: true` ставь `@deal.pure` на каждую публичную функцию верхнего уровня.
  - На методы `Protocol` декоратор `@deal.pure` не вешай: Правило 8 Доктрины проверяет только функции верхнего уровня, так как методы `Protocol` тел не имеют, а декоратор на методе протокола может нарушить структурную совместимость в `pyright`. Контракт методов `Protocol` выражается сигнатурой (`jaxtyping`, `Annotated`) и docstring.
  - Предикаты `@deal.pre(lambda _: ...)` (аргументы доступны как поля объекта `_`, например `_.max_degree >= 0`) и `@deal.post(lambda result: ...)` обязаны быть чистыми выражениями, понятными `pyright` и не нарушающими `ruff`.
  - Если функция при невалидном входе обязана бросать доменное исключение `<Subsystem>Error` (проверяемое в `usage/`), согласуй это с `@deal.pre` / `@deal.raises(<Subsystem>Error)`: не перехватывай доменную ошибку контрактом `PreContractError` там, где сценарий `kind: error` ожидает именно `<Subsystem>Error` (в таких случаях предусловие `@deal.pre` относится к области валидного исполнения, либо доменная ошибка явно документируется в `@deal.raises` и сигнатуре).
- **Расширенные типы (`jaxtyping` + `Annotated`):**
  - Размерности массивов NumPy записывай единообразно в рамках одной сигнатуры (например, `points: Float[np.ndarray, "n 3"] -> Float[np.ndarray, "n 3"]`).
  - Внутри `jaxtyping` используется только разрешённый носитель (`np.ndarray`): `_helpers.py` проверяет атрибут `array_type` наравне с остальными типами границы.
  - Не используй `Any` и `# type: ignore`.

## Выход

- Созданный или обновлённый файл `target.file` (типизированный скелет без тел алгоритмов).
- В самом конце ответа — ровно один YAML-блок `RESULT` по `_shared/OUTPUT_CONTRACT.md`:
  - **Штатное завершение (готово к запуску чекеров):** `from: architect:signatures`, `status: DONE`, `to: none`, `basis: none`, `refs: [...]`, в `details` — перечень реализованных публичных сущностей, привязка к `R1..Rn` и команды проверки (`pyright`, `pytest architecture/`, `ruff check`).
  - **Самовызов в `boundaries`:** `status: REQUEST`, `to: architect:boundaries`, `basis: TECHNICAL | AXIS | SPEC`, `refs: [...]`.
  - **Запрос эргономисту:** `status: REQUEST`, `to: ergonomist:write_usage`, `basis: DOCTRINE | SPEC | AXIS`, `refs: [...]`.
  - **Эскалация человеку:** `status: ESCALATE`, `to: human`, `basis: SPEC | DOCTRINE | AXIS`, `refs: [...]` с двумя конкретными вариантами размена (`Вариант А` vs `Вариант Б`).
