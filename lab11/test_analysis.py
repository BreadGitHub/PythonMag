import json
from pathlib import Path
from tempfile import TemporaryDirectory
from analysis import (
    completion_counts,
    get_leaders_completed_tasks,
    select_tasks,
    top_users,
    validate_todos,
)

sample_todos = [
    {"id": 1, "userId": 5, "title": "Ввод", "completed": True},
    {"id": 2, "userId": 5, "title": "Циклы", "completed": False},
    {"id": 3, "userId": 10, "title": "Строки", "completed": True},
    {"id": 4, "userId": 10, "title": "Файлы", "completed": True},
    {"id": 5, "userId": 5, "title": "Списки", "completed": True},
]

validate_todos(sample_todos)
counts = completion_counts(sample_todos)
assert counts == {5: 2, 10: 2}
leaders = top_users(counts)
assert leaders == [5, 10]
leaders_tasks = get_leaders_completed_tasks(sample_todos, leaders)
assert [task["id"] for task in leaders_tasks] == [1, 3, 4, 5]

assert completion_counts([]) == {}
assert top_users({}) == []
assert get_leaders_completed_tasks([], []) == []

all_false_todos = [
    {"id": 1, "userId": 2, "title": "Тест 1", "completed": False},
    {"id": 2, "userId": 3, "title": "Тест 2", "completed": False},
]
false_counts = completion_counts(all_false_todos)
assert false_counts == {2: 0, 3: 0}
assert top_users(false_counts) == []
assert get_leaders_completed_tasks(all_false_todos, []) == []

assert top_users({1: 3, 2: 1}) == [1]
assert top_users({10: 4, 2: 4, 7: 1}) == [2, 10]

assert [task["id"] for task in select_tasks(sample_todos, 5)] == [1, 5]
assert select_tasks(sample_todos, 999) == []
assert select_tasks(all_false_todos, 2) == []

invalid_cases = [
    {"id": 1},
    [
        {"id": 1, "userId": 5, "title": "А", "completed": True},
        {"id": 1, "userId": 6, "title": "Б", "completed": False},
    ],
    [{"id": 1, "title": "Без userId", "completed": True}],
    [{"id": 1, "userId": 5, "title": "Строка вместо bool", "completed": "false"}],
    [{"id": True, "userId": 5, "title": "Bool вместо id", "completed": True}],
]

for bad_data in invalid_cases:
    try:
        validate_todos(bad_data)
    except ValueError:
        pass
    else:
        assert False, f"Ошибка валидации не обнаружена для: {bad_data}"

with TemporaryDirectory() as directory:
    temp_file = Path(directory) / "selected.json"
    selected_sample = select_tasks(sample_todos, 5)
    with open(temp_file, mode="w", encoding="utf-8") as file:
        json.dump(selected_sample, file, ensure_ascii=False, indent=2)
    with open(temp_file, mode="r", encoding="utf-8") as file:
        loaded_back = json.load(file)
    assert loaded_back == selected_sample

print("Все проверки пройдены")
