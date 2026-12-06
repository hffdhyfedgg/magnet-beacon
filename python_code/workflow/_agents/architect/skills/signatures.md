# Навык: architect:signatures (правая граница)

## Вход
<!-- TODO: SPEC.md, target.usage_file, policies.py, arch_test_file, allowed_project, message.md (HANDOFF); опционально target.file и check_output.txt -->

## Алгоритм работы
<!-- TODO:
1. Если на входе check_output.txt — разобрать ошибки pyright / pytest architecture/ / ruff
2. Написать скелет target.file: явный __all__, базовое *Error, Protocol, frozen DTO, публичные функции с jaxtyping/Annotated и @deal.pure/@deal.pre/@deal.post, тела — raise NotImplementedError
3. Проверить совместимость с usage_file и Доктриной (без TYPE_CHECKING для типов границы, дефолты после *, без *args/**kwargs)
4. Если требуется правка policies.py или arch_test_file — оформить самовызов REQUEST -> architect:boundaries
5. Если usage_file нестыкуем без нарушения Доктрины/ТЗ — оформить REQUEST -> ergonomist:write_usage
-->

## Соглашения правой границы
<!-- TODO: правила записи jaxtyping, Annotated, @deal.*, Protocol, импортов в рантайме интроспекции -->

## Выход
<!-- TODO: target.file + блок RESULT -->