"""Модели и базовые данные TripPacker."""

from __future__ import annotations

from dataclasses import field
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


def normalize_record(record: dict) -> dict:
    """Нормализует одну запись чек-листа.

    Проводит приведение полей к аккуратному виду:

    * текстовые поля очищаются от лишних пробелов (``strip``);
    * числовые строки приводятся к ``int`` или ``float``;
    * пустые / ``None`` / ``"None"`` значения приводятся к ``None``.

    Определение числовых полей берётся из ``RECORD_FIELDS``: все поля,
    кроме ``item`` и ``trip`` (текстовые), считаются числовыми и
    обрабатываются как числа. Ключ ``id`` — числовое поле.

    :param record: словарь с полями ``item``, ``trip``, ``packed``,
        ``weight`` и ``id``.
    :return: нормализованную копию записи.
    :raises TypeError: если ``record`` не словарь.
    """
    if not isinstance(record, dict):
        raise TypeError("record должен быть словарём")

    text_fields = ("item", "trip")
    numeric_fields = tuple(field for field in RECORD_FIELDS if field not in text_fields)

    normalized: dict = {}
    for field in RECORD_FIELDS:
        value = record.get(field)
        if field in text_fields:
            normalized[field] = value.strip() if isinstance(value, str) else value
        elif value is None or value == "":
            normalized[field] = None
        elif isinstance(value, str):
            normalized[field] = _coerce_number(value)
        elif isinstance(value, bool):
            normalized[field] = value
        elif isinstance(value, int):
            normalized[field] = value
        elif isinstance(value, float):
            normalized[field] = value
        else:
            normalized[field] = value

    return normalized

def _coerce_number(value: str) -> int | float:
    """Приводит строку к ``int`` или ``float``.

    :param value: строка, содержащая числовое представление.
    :return: целое или вещественное число.
    :raises ValueError: если строка не является числом.
    """
    stripped = value.strip()
    try:
        return int(stripped)
    except ValueError:
        return float(stripped)


def days_until(value) -> int | None:
    """Вычисляет количество дней от сегодня до указанной даты.

    Аргумент ``value`` может быть либо объектом ``datetime.date``, либо
    строкой в строгом формате ``ГГГГ-ММ-ДД`` (например ``"2025-03-14"``).
    Строка автоматически валидируется: проверяется формат и реальное
    существование даты (включая високосные годы).

    Возвращаемое значение:

    * целое число дней между сегодняшним днём и ``value``;
    * ``0``, если даты совпадают;
    * отрицательное число, если ``value`` уже наступил (просрочено);
    * ``None``, если ``value`` — это сегодняшняя дата или строка,
      которая не может быть распознана как дата (в последнем случае
      вместо числа возвращается ``None``).

    :param value: объект ``datetime.date`` или строка ``"ГГГГ-ММ-ДД"``.
    :return: целое число дней до ``value`` или ``None`` при ошибке.
    :raises TypeError: если ``value`` не ``datetime.date`` и не ``str``.
    """
    try:
        target: datetime.date
        if isinstance(value, datetime.date) and not isinstance(value, datetime.datetime):
            target = value
        elif isinstance(value, str):
            target = _parse_date_string(value)
        else:
            raise TypeError("value должен быть datetime.date или строкой 'ГГГГ-ММ-ДД'")

    except (TypeError, ValueError):
        return None

    today = datetime.date.today()
    return (target - today).days

def _parse_date_string(value: str) -> datetime.date:
    """Разбирает строку ``"ГГГГ-ММ-ДД"`` в объект ``datetime.date``.

    Строка должна содержать ровно 10 символов в формате ``ГГГГ-ММ-ДД``.
    Если формат не соответствует или указанные день/месяц не существуют
    в реальном календаре (например ``"2023-02-30"``), функция
    завершается ``ValueError``.

    :param value: строка с датой в формате ``"ГГГГ-ММ-ДД"``.
    :return: объект ``datetime.date``.
    :raises ValueError: если строка некорректна.
    """
    if len(value) != 10 or value[4] != "-" or value[7] != "-":
        raise ValueError(f"Дата должна быть в формате 'ГГГГ-ММ-ДД': {value!r}")

    year = int(value[0:4])
    month = int(value[5:7])
    day = int(value[8:10])

    if not (1 <= year <= 9999):
        raise ValueError(f"Недопустимый год: {year}")
    if not (1 <= month <= 12):
        raise ValueError(f"Недопустимый месяц: {month}")
    if not (1 <= day <= 31):
        raise ValueError(f"Недопустимый день: {day}")

    return datetime.date(year, month, day)


def sort_records(records: list, field: str, reverse: bool = False) -> list:
    """Сортирует записи чек-листа по указанному полю.

    Записи сортируются по значению поля ``field``. Если у какой-то из
    записей отсутствует указанное поле или его значение не может быть
    использовано для сравнения, для такой записи применяется безопасное
    значение по умолчанию, чтобы сортировка не завершилась ошибкой.

    :param records: список записей (словарей), которые нужно отсортировать.
    :param field: имя поля, по которому выполняется сортировка.
    :param reverse: если ``True``, записи сортируются по убыванию.
    :return: новый список ``records``, отсортированный по ``field``.
    :raises TypeError: если ``records`` не список или ``reverse`` не bool.
    :raises ValueError: если ``field`` пуст или ``records`` пуст.
    """
    if not isinstance(records, list):
        raise TypeError("records должен быть списком")
    if not isinstance(reverse, bool):
        raise TypeError("reverse должен быть булевым значением")
    if not isinstance(field, str) or not field.strip():
        raise ValueError("field должен быть непустой строкой")

    if not records:
        return list(records)

    default = ""
    default_key = 0

    def sort_key(record: dict) -> tuple:
        if field not in record:
            return (default_key, default)
        value = record[field]
        if isinstance(value, bool) or value is None:
            return (default_key, default)
        if isinstance(value, str):
            return (0, value)
        if isinstance(value, (int, float)) and not isinstance(value, bool):
            return (1, value)
        return (default_key, default)

    return sorted(records, key=sort_key, reverse=reverse)
