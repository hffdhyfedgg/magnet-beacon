---
id: 001_harmonics

# Область работы (все пути относительно корня репозитория)
target:
  module: mag_nav.symbolic.harmonics          # импортируемое имя листа
  file: mag_nav/symbolic/harmonics.py         # целевой python-файл (1 лист)
  usage_file: usage/symbolic/test_harmonics.py
  arch_test_file: architecture/subsystems/test_harmonics.py

# Флаги Доктрины (переносятся архитектором в architecture/policies.py)
doctrine:
  pure: true                                  # требовать @deal.pure + ruff-чистоту
  require_base_error: true                    # единый корень *Error в __all__

# Изоляция подсистемы (решено человеком ДО старта этапа)
dependencies:
  allowed_project:                            # белый список модулей mag_nav (пусто = 0 зависимостей)
    - mag_nav.convention
  allowed_external:                           # белый список сторонних библиотек
    - numpy
    - jaxtyping
    - deal
    - sympy
  forbidden_public_types:                     # бэкенды, которым запрещено утекать в публичный API
    - sympy

# Оси будущих изменений (левая граница — что обязано остаться свободным)
axes_of_change:
  - id: A1
    summary: "Смена SymPy на чистый NumPy/Cython без поломки клиентского кода"

# Чеклист требований ТЗ (каждый пункт обязан быть покрыт в usage/ и/или сигнатурах)
checklist:
  - id: R1
    kind: story                               # story | error | non_functional | pinned_api
    summary: "Построение базиса гармоник заданной степени и расчёт поля в точках (N, 3)"
  - id: R2
    kind: error
    summary: "Отрицательная степень вызывает доменное исключение подсистемы"
  - id: R3
    kind: non_functional
    summary: "Формулы компилируются в быстрые функции, а не вычисляются как SymPy-объекты"
  # - id: R4
  #   kind: pinned_api
  #   summary: "Обязательная сигнатура: build_basis(*, max_degree: int)"
---

## Цель
<1–3 предложения: зачем нужна подсистема в проекте.>

## Математическая постановка и соглашения
<Формулы, системы координат, единицы измерения, краевые случаи, ссылки на mag_nav.convention.>

## Подробности сценариев и допущения
<Уточнения к пунктам R1..Rn: эталонные аналитические случаи для проверок в usage/, требования к точности и производительности.>
