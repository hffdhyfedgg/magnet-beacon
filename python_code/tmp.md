Пока что ML корректор только всё портит. Лог консоли:
```
❯ uv run scripts/train_ml_corrector.py
2026-10-25 19:29:43,452 INFO mag_nav.ml.training: by_trajectory: отключаю include_beacon_params для фиксированного маяка
2026-10-25 19:29:43,452 INFO mag_nav.ml.training: Запуск ML: runs/20261025_192943_by_trajectory_mlp
2026-10-25 19:29:43,453 INFO mag_nav.ml.training: Available CPU count=24; generation workers requested=0
2026-10-25 19:29:43,453 INFO mag_nav.ml.training: MLConfig=MLConfig(window_size=1, use_raw_ab=False, use_invariants=True, include_beacon_params=False, target_mode='meters', padding='repeat_first', split_mode='by_trajectory', random_seed=42, octant_outlier_tau=0.8, coordinate_zero_tol_m=0.0001, eps=1e-06, sample_weight_alpha=0.0, n_workers=0)
2026-10-25 19:29:43,453 INFO mag_nav.ml.training: TrainingConfig=TrainingConfig(model_type='mlp', random_seed=42, learning_rate=0.001, epochs=300, batch_size=256, patience=30, min_delta=1e-08, hidden_layers=(128, 128, 64), activation='relu', cpu_threads=0, dataloader_num_workers=0, torch_device='cpu', catboost_iterations=1500, catboost_learning_rate=0.05, catboost_depth=6, catboost_early_stopping_rounds=100, catboost_task_type='CPU', catboost_devices=None, verbose=True)
2026-10-25 19:29:43,453 INFO mag_nav.ml.dataset: Генерация датасета: trajectories=50, beacons=1, workers=24 (requested=0)
2026-10-25 19:29:47,863 INFO mag_nav.ml.training: Сгенерировано точек: 3200; траекторий=50; маяков=1
2026-10-25 19:29:47,865 INFO mag_nav.ml.preprocessing: ML filtering: total=3200, retained=2755 (86.1%), NaN/Inf=1.3%, invalid_solver=1.3%, octant/outlier=12.6%
2026-10-25 19:29:48,039 INFO mag_nav.ml.training: После фильтрации осталось точек: 2755 (86.1%)
2026-10-25 19:29:49,078 INFO mag_nav.ml.training: train: n=1834, trajectories=34, beacons=1
2026-10-25 19:29:49,079 INFO mag_nav.ml.training: val: n=467, trajectories=8, beacons=1
2026-10-25 19:29:49,079 INFO mag_nav.ml.training: test: n=454, trajectories=8, beacons=1
2026-10-25 19:29:51,332 INFO mag_nav.ml.models: PyTorch MLP: device=cpu, torch_threads=24, dataloader_workers=0
2026-10-25 19:29:51,734 INFO mag_nav.ml.models: MLP epoch 1/300 train_RMSE=0.26226 val_RMSE=0.194329
2026-10-25 19:29:51,934 INFO mag_nav.ml.models: MLP epoch 10/300 train_RMSE=0.0177259 val_RMSE=0.0198121
2026-10-25 19:29:52,119 INFO mag_nav.ml.models: MLP epoch 20/300 train_RMSE=0.0145452 val_RMSE=0.0162151
2026-10-25 19:29:52,301 INFO mag_nav.ml.models: MLP epoch 30/300 train_RMSE=0.015197 val_RMSE=0.0173705
2026-10-25 19:29:52,487 INFO mag_nav.ml.models: MLP epoch 40/300 train_RMSE=0.0139117 val_RMSE=0.0152391
2026-10-25 19:29:52,700 INFO mag_nav.ml.models: MLP epoch 50/300 train_RMSE=0.0150292 val_RMSE=0.0157435
2026-10-25 19:29:52,957 INFO mag_nav.ml.models: MLP epoch 60/300 train_RMSE=0.0140966 val_RMSE=0.0167067
2026-10-25 19:29:53,141 INFO mag_nav.ml.models: MLP epoch 70/300 train_RMSE=0.0159874 val_RMSE=0.0169469
2026-10-25 19:29:53,324 INFO mag_nav.ml.models: MLP epoch 80/300 train_RMSE=0.0139215 val_RMSE=0.0203533
2026-10-25 19:29:53,580 INFO mag_nav.ml.models: MLP epoch 90/300 train_RMSE=0.0137829 val_RMSE=0.0163251
2026-10-25 19:29:53,713 INFO mag_nav.ml.models: Early stopping на эпохе 97; лучшая эпоха=67
2026-10-25 19:29:53,719 INFO mag_nav.ml.training: Лучшая эпоха/итерация (нумерация с 1): 67
2026-10-25 19:29:53,767 INFO mag_nav.ml.training: Test metrics:
              estimator   n   mean_m  median_m  rmse_m    p95_m    max_m
      Baseline (Dipole) 454 0.230801  0.204231 0.27057 0.514086 0.550444
Corrected (Dipole + ML) 454 0.012822  0.009783 0.01591 0.031317 0.076175
2026-10-25 19:29:54,582 INFO mag_nav.ml.training: Сохранено графиков: 5

Эксперимент сохранён: /run/media/paoan/Shared/projects/ep/beacon/code/python_code/runs/20261025_192943_by_trajectory_mlp
Метрики: /run/media/paoan/Shared/projects/ep/beacon/code/python_code/runs/20261025_192943_by_trajectory_mlp/test_metrics.csv
История обучения: /run/media/paoan/Shared/projects/ep/beacon/code/python_code/runs/20261025_192943_by_trajectory_mlp/training_history.csv
Графики: /run/media/paoan/Shared/projects/ep/beacon/code/python_code/runs/20261025_192943_by_trajectory_mlp/plots
❯ uv run scripts/compare_flights_ml.py                                                                                                                                                                          7s
1. Без ML-корректора: mean=0.0157 м, median=0.0091 м, P95=0.0534 м
2. С ML-корректором: mean=0.0246 м, median=0.0106 м, P95=0.0857 м
Модель: /run/media/paoan/Shared/projects/ep/beacon/code/python_code/runs/20261025_192943_by_trajectory_mlp | источник: Solenoid | шум: 0.003
```

Хотя графики показывают что ML вообще очень хорошо исправляет проблему. В чём дело? Почему так? Python код прилагаю в code.md, графики как файлы.
