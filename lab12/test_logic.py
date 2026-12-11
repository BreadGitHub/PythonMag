from logic import add_record, delete_record, find_records, set_completed, statistics, validate_records

empty_records = []
validate_records(empty_records)
assert statistics(empty_records) == {
    "total": 0,
    "completed": 0,
    "uncompleted": 0,
    "total_amount": 0,
    "by_category": {},
}
assert set_completed(empty_records, 1, True) is False
assert delete_record(empty_records, 1) is False

books = []
first = add_record(books, "  Python  ", " программирование ", 4)
second = add_record(books, "Python", "алгоритмы", 2)
assert first["id"] == 1
assert first["title"] == "Python"
assert first["category"] == "программирование"
assert first["completed"] is False
assert second["id"] == 2
assert second["title"] == "Python"

assert set_completed(books, 2, True) is True
assert set_completed(books, 999, True) is False

stats = statistics(books)
assert stats == {
    "total": 2,
    "completed": 1,
    "uncompleted": 1,
    "total_amount": 6,
    "by_category": {
        "алгоритмы": 2,
        "программирование": 4,
    },
}

found_upper = find_records(books, "PY")
assert len(found_upper) == 2
assert find_records(books, "java") == []

try:
    find_records(books, "   ")
except ValueError:
    pass
else:
    assert False, "Пустой поисковый запрос должен вызывать ValueError"

assert delete_record(books, 1) is True
assert [item["id"] for item in books] == [2]
third = add_record(books, "Новая книга", "алгоритмы", 150)
assert third["id"] == 3

invalid_samples = [
    {"id": 1},
    [{"id": True, "title": "Книга", "category": "Жанр", "amount": 10, "completed": False}],
    [{"id": 1, "title": "Книга", "category": "Жанр", "amount": True, "completed": False}],
    [{"id": 1, "title": "Книга", "category": "Жанр", "amount": -5, "completed": False}],
    [{"id": 1, "title": "   ", "category": "Жанр", "amount": 10, "completed": False}],
    [{"id": 1, "title": "Книга", "category": "", "amount": 10, "completed": False}],
    [{"id": 1, "title": "Книга", "category": "Жанр", "amount": 10, "completed": "false"}],
    [
        {"id": 1, "title": "Книга 1", "category": "Жанр", "amount": 10, "completed": False},
        {"id": 1, "title": "Книга 2", "category": "Жанр", "amount": 20, "completed": True},
    ],
]

for bad_records in invalid_samples:
    try:
        validate_records(bad_records)
    except ValueError:
        pass
    else:
        assert False, f"Валидация не обнаружила ошибку в: {bad_records}"

extra_field_records = [
    {"id": 1, "title": "Книга", "category": "Жанр", "amount": 100, "completed": True, "author": "Автор"}
]
validate_records(extra_field_records)

print("Все тесты logic.py пройдены")
