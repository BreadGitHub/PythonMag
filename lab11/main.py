import json
from pathlib import Path
from analysis import (
    completion_counts,
    get_leaders_completed_tasks,
    select_tasks,
    top_users,
    validate_todos,
)


def read_positive_user_id():
    while True:
        raw_value = input("Введите положительный целый user_id: ")
        try:
            user_id = int(raw_value)
        except ValueError:
            print("Ошибка: введено не целое число.")
            continue

        if user_id <= 0:
            print("Ошибка: user_id должен быть больше нуля.")
            continue

        return user_id


def main():
    base_dir = Path(__file__).resolve().parent
    input_path = base_dir / "todos.json"
    leaders_path = base_dir / "leaders.json"
    selected_path = base_dir / "selected.json"

    try:
        with open(input_path, mode="r", encoding="utf-8") as file:
            todos = json.load(file)
        validate_todos(todos)
    except FileNotFoundError:
        print(f"Ошибка доступа: файл '{input_path.name}' не найден.")
        return
    except UnicodeDecodeError:
        print(f"Ошибка кодировки: файл '{input_path.name}' должен быть в UTF-8.")
        return
    except json.JSONDecodeError as error:
        print(f"Ошибка синтаксиса JSON: {error}")
        return
    except ValueError as error:
        print(f"Ошибка структуры данных: {error}")
        return
    except OSError as error:
        print(f"Ошибка файлового доступа при чтении: {error}")
        return

    counts = completion_counts(todos)
    leaders = top_users(counts)
    leaders_tasks = get_leaders_completed_tasks(todos, leaders)

    print("Выполнено задач по пользователям:")
    for uid in sorted(counts):
        print(f"  Пользователь {uid}: {counts[uid]}")
    print("Лидеры:", leaders)
    print("ID завершённых задач лидеров:", [task["id"] for task in leaders_tasks])

    target_user_id = read_positive_user_id()
    selected_tasks = select_tasks(todos, target_user_id)
    print(f"ID завершённых задач пользователя {target_user_id}: {[task['id'] for task in selected_tasks]}")

    try:
        with open(leaders_path, mode="w", encoding="utf-8") as file:
            json.dump(leaders_tasks, file, ensure_ascii=False, indent=2)
        with open(selected_path, mode="w", encoding="utf-8") as file:
            json.dump(selected_tasks, file, ensure_ascii=False, indent=2)
    except OSError as error:
        print(f"Ошибка файлового доступа при сохранении результатов: {error}")
        return

    print(f"Результаты сохранены в '{leaders_path.name}' и '{selected_path.name}'.")


if __name__ == "__main__":
    main()
