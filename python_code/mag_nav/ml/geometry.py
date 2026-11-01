"""Геометрические утилиты для описания источников магнитного поля."""

from __future__ import annotations

import numpy as np


def bounding_radius(source: object) -> float:
    """Радиус описанной сферы источника.

    Для соленоида (атрибуты ``length`` и ``radius``) — половина диагонали
    осевого сечения. Иначе — атрибут ``bounding_radius``, если он задан,
    иначе 0.0.
    """
    if hasattr(source, "length") and hasattr(source, "radius"):
        return float(np.hypot(0.5 * float(source.length), float(source.radius)))
    return float(getattr(source, "bounding_radius", 0.0))
