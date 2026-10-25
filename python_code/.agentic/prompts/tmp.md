[project]
name = "mag-nav"
version = "0.1.0"
requires-python = ">=3.11"
dependencies = [
    "numpy>=1.26",
    "scipy>=1.12",       # Rotation, quad (интеграл соленоида)
    "matplotlib>=3.8",   # визуализация
]

[project.optional-dependencies]
dev = [
    "pytest>=8.0",
    "pytest-xdist>=3.5",       # параллельный запуск
    "crosshair-tool>=0.0.100", # SDD+TDD контракты
]

[tool.pytest.ini_options]
python_files = ["test_*.py"]
addopts = "--tb=short -q"

[tool.crosshair]
# если нужно глобально задать опции
