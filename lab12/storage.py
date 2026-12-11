import json
from pathlib import Path
from logic import validate_records


def load_records(path):
    """Загружает и проверяет список записей из JSON-файла в UTF-8.
    Если файл отсутствует, возвращает пустой список [].
    При ошибках декодирования, структуры или доступа выбрасывает соответствующее исключение."""
    file_path = Path(path)
    if not file_path.exists():
        return []

    with open(file_path, mode="r", encoding="utf-8") as file:
        data = json.load(file)

    validate_records(data)
    return data


def save_records(path, records):
    """Проверяет и сохраняет список записей в JSON-файл в UTF-8.
    Не изменяет переданный список. При ошибке валидации или записи выбрасывает исключение."""
    validate_records(records)
    file_path = Path(path)
    with open(file_path, mode="w", encoding="utf-8") as file:
        json.dump(records, file, ensure_ascii=False, indent=2)
