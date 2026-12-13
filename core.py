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


def bulk_update(records: list, ids: list, changes: dict) -> list:
    """Применяет изменения к нескольким записям по их идентификаторам.

    Функция ищет в ``records`` все записи, у которых ``id`` содержится в
    ``ids``, и для каждой из них применяет ``changes``. Ключ ``id`` не
    изменяется — он остаётся маркером записи.

    :param records: список записей, содержащих поля ``id`` и ``item``.
    :param ids: список идентификаторов записей, к которым применяются изменения.
    :param changes: словарь полей, которые нужно обновить в каждой записи.
    :return: обновлённый список ``records``.
    :raises TypeError: если переданы не списки или ``changes`` не словарь.
    :raises ValueError: если ``records`` пуст, ``ids`` пуст или ``changes`` пуст.
    :raises KeyError: если ``id`` отсутствует в записях.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if not isinstance(ids, list):
        raise TypeError("ids должен быть списком")
    if not isinstance(changes, dict):
        raise TypeError("changes должен быть словарём")
    if not records or not ids or not changes:
        raise ValueError("records, ids и changes не могут быть пустыми")

    ids_set = set(ids)
    result: list = []
    for record in records:
        if not isinstance(record, dict) or "id" not in record:
            raise KeyError(f"в записи отсутствует поле 'id': {record!r}")
        record_id = record["id"]
        if record_id in ids_set:
            record.update(changes)
        result.append(record)
    return result
