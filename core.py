"""Модели и базовые данные TripPacker."""

from __future__ import annotations

from typing import Any

RECORD_FIELDS = ("item", "trip", "packed", "weight")


def demo_records() -> list[dict[str, Any]]:
    """Демонстрационные записи проекта."""
    return [
        {"item": "Пример 1", "trip": "Пример 1", "packed": False, "weight": 1},
        {"item": "Пример 2", "trip": "Пример 2", "packed": False, "weight": 2}
    ]
