def validate_todos(data):
    if not isinstance(data, list):
        raise ValueError("Корень JSON должен быть списком")

    seen_ids = set()
    for index, item in enumerate(data):
        if not isinstance(item, dict):
            raise ValueError(f"Запись с индексом {index} должна быть словарём")

        for required_key in ("id", "userId", "title", "completed"):
            if required_key not in item:
                raise ValueError(f"В записи с индексом {index} отсутствует поле '{required_key}'")

        task_id = item["id"]
        if type(task_id) is not int or task_id <= 0:
            raise ValueError(f"В записи с индексом {index} поле 'id' должно быть положительным целым числом")
        if task_id in seen_ids:
            raise ValueError(f"Повторяющийся идентификатор задачи id={task_id}")
        seen_ids.add(task_id)

        user_id = item["userId"]
        if type(user_id) is not int or user_id <= 0:
            raise ValueError(f"В записи с индексом {index} поле 'userId' должно быть положительным целым числом")

        title = item["title"]
        if type(title) is not str or not title.strip():
            raise ValueError(f"В записи с индексом {index} поле 'title' должно быть непустой строкой")

        completed = item["completed"]
        if type(completed) is not bool:
            raise ValueError(f"В записи с индексом {index} поле 'completed' должно быть логическим значением")


def completion_counts(todos):
    counts = {}
    for task in todos:
        user_id = task["userId"]
        if user_id not in counts:
            counts[user_id] = 0
        if task["completed"]:
            counts[user_id] += 1
    return counts


def top_users(counts):
    if not counts:
        return []
    max_completed = max(counts.values())
    if max_completed == 0:
        return []
    return sorted(user_id for user_id, count in counts.items() if count == max_completed)


def get_leaders_completed_tasks(todos, leaders):
    leaders_set = set(leaders)
    return [task for task in todos if task["userId"] in leaders_set and task["completed"]]


def select_tasks(todos, user_id, parameter=None):
    return [task for task in todos if task["userId"] == user_id and task["completed"]]
