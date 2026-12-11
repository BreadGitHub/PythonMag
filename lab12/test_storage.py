import json
from pathlib import Path
from tempfile import TemporaryDirectory
from storage import load_records, save_records

with TemporaryDirectory() as directory:
    base_dir = Path(directory)

    missing_path = base_dir / "absent.json"
    assert load_records(missing_path) == []

    data_path = base_dir / "data.json"
    sample_records = [
        {"id": 1, "title": "Грокаем алгоритмы", "category": "алгоритмы", "amount": 288, "completed": True},
        {"id": 2, "title": "Чистый код", "category": "разработка", "amount": 464, "completed": False},
    ]

    save_records(data_path, sample_records)
    reloaded = load_records(data_path)
    assert reloaded == sample_records

    broken_path = base_dir / "broken.json"
    broken_path.write_text("{not valid json", encoding="utf-8")
    try:
        load_records(broken_path)
    except json.JSONDecodeError:
        pass
    else:
        assert False, "Повреждённый JSON должен вызывать JSONDecodeError"

    duplicate_id_path = base_dir / "duplicate.json"
    duplicate_data = [
        {"id": 5, "title": "Книга 1", "category": "наука", "amount": 100, "completed": False},
        {"id": 5, "title": "Книга 2", "category": "наука", "amount": 200, "completed": True},
    ]
    duplicate_id_path.write_text(json.dumps(duplicate_data, ensure_ascii=False), encoding="utf-8")
    try:
        load_records(duplicate_id_path)
    except ValueError:
        pass
    else:
        assert False, "Дубликат ID должен вызывать ValueError"

print("Все тесты storage.py пройдены")
