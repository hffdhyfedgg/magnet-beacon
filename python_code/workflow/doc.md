# Как этим пользоваться из консоли

Вся работа сводится к склейке нужных файлов в один промпт (передаётся в твой CLI-инструмент через stdin или флаг файла) и запуску чекеров между шагами.

**Шаг 1. Первичный проход эргономиста (`write_usage`):**

```bash
cat \
  workflow/_shared/PRINCIPLES.md \
  workflow/_shared/OUTPUT_CONTRACT.md \
  workflow/_agents/ergonomist/ROLE.md \
  workflow/_agents/ergonomist/skills/write_usage.md \
  workflow/001_harmonics/SPEC.md \
  mag_nav/convention.py \
  | your-agent-cli
```

Если `RESULT` вернул `status: DONE` — идёшь к Шагу 2.

**Шаг 2. Архитектор — левая граница (`boundaries`):**

```bash
cat \
  workflow/_shared/PRINCIPLES.md \
  workflow/_shared/OUTPUT_CONTRACT.md \
  workflow/_agents/architect/ROLE.md \
  workflow/_agents/architect/skills/boundaries.md \
  workflow/001_harmonics/SPEC.md \
  usage/symbolic/test_harmonics.py \
  architecture/_helpers.py \
  architecture/policies.py \
  architecture/test_doctrine.py \
  | your-agent-cli
```

Сохраняешь блок `RESULT` в `workflow/001_harmonics/message.md`:

* Если `status: REQUEST` и `to: ergonomist:write_usage` → запускаешь эргономиста в режиме обработки запроса (подклеив `_shared/modes/handle_request.md`, текущий `usage/symbolic/test_harmonics.py` и `workflow/001_harmonics/message.md`), затем повторяешь Шаг 2.
* Если `status: HANDOFF` и `to: architect:signatures` → идёшь к Шагу 3.

**Шаг 3. Архитектор — правая граница (`signatures`):**

```bash
cat \
  workflow/_shared/PRINCIPLES.md \
  workflow/_shared/OUTPUT_CONTRACT.md \
  workflow/_agents/architect/ROLE.md \
  workflow/_agents/architect/skills/signatures.md \
  workflow/_shared/modes/handle_request.md \
  workflow/001_harmonics/SPEC.md \
  usage/symbolic/test_harmonics.py \
  architecture/policies.py \
  architecture/subsystems/test_harmonics.py \
  mag_nav/convention.py \
  workflow/001_harmonics/message.md \
  | your-agent-cli
```

*(Если на Шаге 2 файл `architecture/subsystems/test_harmonics.py` не создавался, просто убери эту строку из команды.)*

* Если `status: REQUEST` и `to: architect:boundaries` (самовызов) → сохраняешь `RESULT` в `message.md` и запускаешь Шаг 2 с добавлением `_shared/modes/handle_request.md` и `message.md`.
* Если `status: DONE` → гоняешь чекеры:

```bash
uv run pyright usage/symbolic/test_harmonics.py mag_nav/symbolic/harmonics.py
uv run pytest architecture/
uv run ruff check mag_nav/symbolic/harmonics.py
```

Если чекер упал — сбрасываешь его вывод в `workflow/001_harmonics/check_output.txt` и доклеиваешь его вместе с текущим `mag_nav/symbolic/harmonics.py` в повторный запуск Шага 3. Когда все три команды вернули код 0 — дизайн подсистемы готов.