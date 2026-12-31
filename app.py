"""TripPacker: Чек-листы для поездок: что взять и что уже собрано."""

from __future__ import annotations

from core import bulk_update, days_until, normalize_record, validate_dates
from reports import count_by_value


VERSION = "0.1.0"


def main() -> None:
    """Точка входа TripPacker."""
    print(f"TripPacker {VERSION}")

    records = reset_demo("demo")

    print("Нормализованный пункт:", normalize_record(records[0]))

    print("Дней до даты вылета:", days_until("2025-08-20"))

    updated = bulk_update(
        records,
        ids=[1],
        changes={"collected": True},
    )
    print("После bulk_update:", updated[0]["name"], updated[0]["collected"])

    print("Некорректные даты:", validate_dates(["2025-13-01", "not-a-date"]))

    print("Собрано пунктов:", count_by_value(updated, "collected"))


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


def version_info(checklist_id: str = "demo") -> str:
    """Версия проекта и короткий список изменений.

    Формирует строку, содержащую версию проекта (см. ``VERSION`` в
    ``app.py``) и краткое описание изменений, привязанное к чек-листу.
    Список изменений описывает, что умеет TripPacker: нормализацию пунктов,
    работу с датами, пакетное обновление и сводку по статусу собрано.

    Проверка аргументов:
    - ``checklist_id`` должен быть непустой строкой.
    - При некорректных аргументах поднимается ``ValueError``.
    """
    if not isinstance(checklist_id, str) or not checklist_id.strip():
        raise ValueError("checklist_id должен быть непустой строкой")

    changes = (
        "нормализация пунктов чек-листа",
        "расчёт дней до даты вылета",
        "пакетное обновление статуса собрано",
        "валидация дат",
        "сводка по статусам",
    )
    return f"TripPacker {VERSION}: {'; '.join(changes)}"


if __name__ == "__main__":
    main()
