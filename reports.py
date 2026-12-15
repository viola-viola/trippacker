from dataclasses import field


def count_by_value(records, field):
    """Считает, сколько раз встречается каждое значение поля в списке записей.

    Аргументы:
        records: список объектов или кортежей, содержащих поле ``field``.
            Каждый элемент должен поддерживать индексацию по ``str``.
        field: имя поля — строка, содержащая индексы, доступные для чтения.

    Возвращает:
        dict, где ключ — значение поля, а значение — количество его вхождений.
        Пустой dict, если ``records`` пуст.

    Пример:
        >>> records = [{"passport": "A"}, {"passport": "B"}, {"passport": "A"}]
        >>> count_by_value(records, "passport")
        {"A": 2, "B": 1}
    """
    if not isinstance(records, (list, tuple)):
        raise TypeError(
            f"records должен быть списком или кортежем, а не {type(records).__name__}"
        )
    if not isinstance(field, str) or not field:
        raise ValueError(
            f"field должен быть непустой строкой, а не {field!r}"
        )

    counts: dict = {}
    for record in records:
        if not isinstance(record, (dict, list, tuple, str)):
            raise TypeError(
                f"запись {record!r} не поддерживает доступ по полю {field!r}"
            )
        try:
            value = record[field]
        except (KeyError, IndexError, TypeError):
            raise KeyError(
                f"запись {record!r} не содержит поля {field!r}"
            ) from None

        counts[value] = counts.get(value, 0) + 1
    return counts
