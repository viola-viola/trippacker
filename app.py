"""TripPacker: Чек-листы для поездок: что взять и что уже собрано."""

from __future__ import annotations

VERSION = "0.1.0"


def main() -> None:
    """Точка входа TripPacker."""
    print(f"TripPacker {VERSION}")


def reset_demo(checklist_id: str = "demo") -> list[dict]:
    """Собрать свежий набор демонстрационных данных для чек-листа поездки.

    Возвращает список слов (словарей), описывающих пункты чек-листа:
    что взять и что уже собрано. Каждая запись содержит поля,
    соответствующие структуре данных проекта.

    Проверка аргументов:
    - ``checklist_id`` должен быть непустой строкой.
    - При некорректных аргументах поднимается ``ValueError``.
    """
    if not isinstance(checklist_id, str) or not checklist_id.strip():
        raise ValueError("checklist_id должен быть непустой строкой")

    items: list[dict] = [
        {"id": 1, "name": "Паспорт", "collected": False},
        {"id": 2, "name": "Билеты", "collected": False},
        {"id": 3, "name": "Зарядка телефона", "collected": True},
        {"id": 4, "name": "Солнцезащитные очки", "collected": False},
        {"id": 5, "name": "Набор одежды", "collected": False},
    ]
    return items


if __name__ == "__main__":
    main()
