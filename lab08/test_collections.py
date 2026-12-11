from collections_lab import all_topics, common_topics, word_counts
from variant import sorted_category_totals, titles_in_category, totals_by_category

assert word_counts("Python, python! SQL") == {"python": 2, "sql": 1}
assert word_counts("!!!") == {}
assert word_counts("") == {}

assert common_topics(["python", "sql", "python"], ["sql", "git"]) == ["sql"]
assert all_topics(["python", "sql", "python"], ["sql", "git"]) == ["git", "python", "sql"]
assert common_topics([], ["sql", "git"]) == []
assert all_topics([], ["sql", "git"]) == ["git", "sql"]

sample_records = [
    {"title": "A", "category": "основное", "amount": 4},
    {"title": "B", "category": "дополнительное", "amount": 2},
    {"title": "C", "category": "основное", "amount": 3},
]
records_copy = [record.copy() for record in sample_records]

assert totals_by_category(sample_records) == {"основное": 7, "дополнительное": 2}
assert titles_in_category(sample_records, "основное") == ["A", "C"]
assert titles_in_category(sample_records, "нет") == []
assert totals_by_category([]) == {}
assert sample_records == records_copy

book_catalog = [
    {"title": "Изучаем Python", "category": "программирование", "amount": 5},
    {"title": "Алгоритмы. Построение и анализ", "category": "алгоритмы", "amount": 2},
    {"title": "Чистый код", "category": "программирование", "amount": 3},
    {"title": "SQL. Сборник рецептов", "category": "базы данных", "amount": 4},
    {"title": "Грокаем алгоритмы", "category": "алгоритмы", "amount": 6},
]
catalog_copy = [record.copy() for record in book_catalog]

assert totals_by_category(book_catalog) == {
    "программирование": 8,
    "алгоритмы": 8,
    "базы данных": 4,
}
assert titles_in_category(book_catalog, "программирование") == ["Изучаем Python", "Чистый код"]
assert titles_in_category(book_catalog, "фантастика") == []
assert sorted_category_totals(book_catalog) == [
    ("алгоритмы", 8),
    ("программирование", 8),
    ("базы данных", 4),
]
assert book_catalog == catalog_copy

print("Все проверки пройдены")
