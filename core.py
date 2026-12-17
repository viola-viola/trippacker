"""Модели и базовые данные TripPacker."""

from __future__ import annotations

from datetime import date
from typing import Any
import datetime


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


def validate_dates(records: list) -> list[str]:
    """Проверяет даты в записях и возвращает список сообщений об ошибках.

    В каждой записи ищется поле ``date``. Если в ``records`` нет ни одной
    записи с полем ``date``, проверка завершается пустым списком — дат для
    проверки не существует, а значит ошибок нет.

    Для каждой записи с полем ``date`` выполняются проверки:

    * ``date`` должно быть строкой;
    * строка должна содержать ровно 10 символов в формате ``ГГГГ-ММ-ДД``;
    * год, месяц и день должны соответствовать реальному календарю;
    * месяц должен быть в диапазоне ``1..12``;
    * день должен быть в диапазоне ``1..31``;
    * дата не должна быть в прошлом (раньше сегодняшнего дня).

    Каждое нарушение добавляет в результат одно сообщение вида
    ``f"Некорректная дата у {item!r}: {date!r}"``, где ``item`` — значение
    поля ``item`` из той же записи, либо ``"<без имени>"``, если поле
    ``item`` отсутствует или не строка.

    :param records: список записей, содержащих поля ``date`` и ``item``.
    :return: список сообщений об ошибках; пуст, если дат не найдено или все
        даты корректны.
    :raises TypeError: если ``records`` не список.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")

    errors: list[str] = []
    found_any = False

    for record in records:
        if not isinstance(record, dict) or "date" not in record:
            continue

        found_any = True
        date = record["date"]
        item = record.get("item", "<без имени>")
        if not isinstance(item, str):
            item = "<без имени>"

        if not isinstance(date, str):
            errors.append(f"Некорректная дата у {item!r}: {date!r}")
            continue

        if len(date) != 10 or date[4] != "-" or date[7] != "-":
            errors.append(f"Некорректная дата у {item!r}: {date!r}")
            continue

        try:
            year = int(date[0:4])
            month = int(date[5:7])
            day = int(date[8:10])
        except ValueError:
            errors.append(f"Некорректная дата у {item!r}: {date!r}")
            continue

        if not (1 <= year <= 9999):
            errors.append(f"Некорректная дата у {item!r}: {date!r}")
            continue
        if not (1 <= month <= 12):
            errors.append(f"Некорректная дата у {item!r}: {date!r}")
            continue
        if not (1 <= day <= 31):
            errors.append(f"Некорректная дата у {item!r}: {date!r}")
            continue

        # Точная валидация дня в месяце, включая високосные годы.
        import datetime

        try:
            datetime.date(year, month, day)
        except ValueError:
            errors.append(f"Некорректная дата у {item!r}: {date!r}")
            continue

        today = datetime.date.today()
        if datetime.date(year, month, day) < today:
            errors.append(f"Некорректная дата у {item!r}: {date!r}")

    return errors
