# Симулятор навигации по магнитному маяку

Проект исследования и навигации по магнитному полю вращающегося диполя (магнитного маяка).

---

## Пример

Для запуска простейшего примера понадобиться uv. Запуск пример:
```sh
uv run scripts/simple_nav.py
```

---

## ML-компенсатор ошибки ближнего поля

ML-модуль использует существующие `Scenario`, `SimResult`, `MagneticSource`, `ABParams` и дипольный солвер. Физическая модель `Solenoid` не изменяется. Остаток всегда считается в координатах относительно центра маяка:

```text
Delta_p = true_positions - estimated_positions
p_corrected = estimated_positions + model.predict_delta(X)
```

### Установка дополнительных зависимостей

```sh
pip install -e '.[ml]'
```

### Запуск обучения

Базовая MLP-модель, групповой сплит по траекториям и фиксированный маяк:

```sh
python scripts/train_ml_corrector.py --model mlp
```

CatBoost с `MultiRMSE`, внешним `eval_set` и early stopping:

```sh
python scripts/train_ml_corrector.py --model catboost --split-mode by_trajectory
```

Проверка обобщения на полностью новые конфигурации маяков (`beacon_id` не пересекаются между Train/Val/Test):

```sh
python scripts/train_ml_corrector.py --model mlp --split-mode by_beacon --beacons 10
```

Для быстрой проверки кода на маленьком наборе:

```sh
python scripts/train_ml_corrector.py --trajectories 6 --points 16 --epochs 3 --patience 2 --quiet --run-name smoke
```

Полезные параметры эксперимента: `--window-size`, `--padding repeat_first|drop`, `--target-mode meters|relative`, `--use-raw-ab`, `--no-invariants`, `--tau`, `--weight-alpha`, `--noise-sigma`, `--r-min` и `--r-max`. Seed разбиения, генераторов и обучения по умолчанию фиксирован на `42`.

### Выбор источника в одну строку

В `mag_nav/ml/source_factory.py` есть единственная точка выбора источника:

```python
SOURCE_FACTORY: SourceFactory | str = _default_solenoid_factory
```

Чтобы позже переключиться на новую физическую модель, замените только присваивание, например:

```python
SOURCE_FACTORY = "my_project.beacon_models:make_source"
```

Указанная фабрика должна принимать `(beacon_id: int, rng: numpy.random.Generator)` и возвращать объект, реализующий контракт `MagneticSource`. Вся генерация датасета, признаки, фильтрация, обучение и отчёты останутся независимыми от конкретного класса источника. В одном запуске режим `by_beacon` должен возвращать объекты одного класса с одинаковой схемой числовых параметров.

В режиме `by_trajectory` параметры фиксированного маяка автоматически исключаются из признаков. В режиме `by_beacon` они принудительно включаются, чтобы модель могла учиться на конфигурациях источника и тестироваться на новых конфигурациях.

### Артефакты каждого запуска

Результаты создаются в `runs/<run_id>/`. Среди артефактов:

- `config.json`, `raw_dataset.csv`, `filtered_dataset.csv`, `aligned_dataset.csv`, `beacon_parameters.csv`;
- `filter_report.csv`, `split_summary.csv`, `feature_columns.json`;
- `training_history.csv`, `training.log`, `model_metadata.json`, `model.cbm` или `model.pt` (для MLP также `scalers.joblib`);
- `test_predictions.csv`, `test_metrics.csv`, `distance_bins.csv`, `run_summary.json`;
- `plots/training_loss.png`, `plots/validation_metrics.png`, `plots/error_distribution.png`, `plots/error_vs_distance.png`, `plots/distance_bins.png`.

Визуализацию можно повторно построить по сохранённым CSV без повторного обучения:

```sh
python scripts/visualize_ml_training.py runs/<run_id>
```

`filter_report.csv` специально показывает перекрывающиеся диагностические категории отдельно: `solver_invalid`, `nan_or_inf`, `octant_mismatch` и `residual_outlier`; поэтому их проценты не обязаны суммироваться в 100%. `retained` и `excluded_union` взаимоисключающие и дают фактическое распределение по итоговому фильтру.
