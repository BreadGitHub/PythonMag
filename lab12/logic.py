def validate_records(records):
    """Проверяет структуру и строгие типы всех записей в списке.
    Не изменяет переданный список. При нарушении правил выбрасывает ValueError."""
    if not isinstance(records, list):
        raise ValueError("Корень JSON должен быть списком.")

    seen_ids = set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise ValueError(f"Запись с индексом {index} должна быть словарём.")

        for key in ("id", "title", "category", "amount", "completed"):
            if key not in record:
                raise ValueError(f"В записи с индексом {index} отсутствует обязательное поле '{key}'.")

        record_id = record["id"]
        if type(record_id) is not int or record_id <= 0:
            raise ValueError(f"В записи с индексом {index} поле 'id' должно быть положительным целым числом.")
        if record_id in seen_ids:
            raise ValueError(f"Обнаружен повторяющийся идентификатор id={record_id}.")
        seen_ids.add(record_id)

        title = record["title"]
        if type(title) is not str or not title.strip():
            raise ValueError(f"В записи с индексом {index} поле 'title' должно быть непустой строкой.")

        category = record["category"]
        if type(category) is not str or not category.strip():
            raise ValueError(f"В записи с индексом {index} поле 'category' должно быть непустой строкой.")

        amount = record["amount"]
        if type(amount) is not int or amount < 0:
            raise ValueError(f"В записи с индексом {index} поле 'amount' должно быть неотрицательным целым числом.")

        completed = record["completed"]
        if type(completed) is not bool:
            raise ValueError(f"В записи с индексом {index} поле 'completed' должно быть логическим значением (bool).")


def get_next_id(records):
    """Вычисляет следующий ID как max(существующих ID) + 1, либо 1 для пустого списка.
    Не изменяет переданный список."""
    if not records:
        return 1
    return max(record["id"] for record in records) + 1


def add_record(records, title, category, amount):
    """Добавляет новую книгу в список records (изменяет список на месте) и возвращает созданную запись.
    Очищает пробелы по краям у title и category, устанавливает completed=False."""
    cleaned_title = title.strip()
    cleaned_category = category.strip()
    if not cleaned_title:
        raise ValueError("Название книги не может быть пустым.")
    if not cleaned_category:
        raise ValueError("Категория книги не может быть пустой.")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество страниц должно быть неотрицательным целым числом.")

    new_record = {
        "id": get_next_id(records),
        "title": cleaned_title,
        "category": cleaned_category,
        "amount": amount,
        "completed": False,
    }
    records.append(new_record)
    return new_record


def find_records(records, query):
    """Возвращает новый список записей, в названии которых встречается непустая подстрока query (без учёта регистра).
    Не изменяет исходный список. При пустом запросе выбрасывает ValueError."""
    cleaned_query = query.strip().lower()
    if not cleaned_query:
        raise ValueError("Поисковый запрос не может быть пустым.")
    return [record for record in records if cleaned_query in record["title"].lower()]


def set_completed(records, record_id, completed):
    """Устанавливает статус completed (bool) для записи с указанным record_id.
    Изменяет найденную запись на месте и возвращает True. Если ID не найден, возвращает False."""
    if type(completed) is not bool:
        raise ValueError("Статус должен быть логическим значением.")
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    """Удаляет запись с указанным record_id из списка records.
    Изменяет список на месте и возвращает True при успехе, иначе False."""
    for index, record in enumerate(records):
        if record["id"] == record_id:
            del records[index]
            return True
    return False


def statistics(records):
    """Подсчитывает статистику по текущему списку книг. Не изменяет исходный список.
    Возвращает словарь с ключами: total, completed, uncompleted, total_amount, by_category (отсортировано по ключу)."""
    total_count = len(records)
    completed_count = 0
    uncompleted_count = 0
    total_pages = 0
    raw_categories = {}

    for record in records:
        if record["completed"]:
            completed_count += 1
        else:
            uncompleted_count += 1

        pages = record["amount"]
        total_pages += pages

        cat_key = record["category"].strip()
        raw_categories[cat_key] = raw_categories.get(cat_key, 0) + pages

    sorted_categories = {cat: raw_categories[cat] for cat in sorted(raw_categories)}

    return {
        "total": total_count,
        "completed": completed_count,
        "uncompleted": uncompleted_count,
        "total_amount": total_pages,
        "by_category": sorted_categories,
    }
