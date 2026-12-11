import json
from pathlib import Path
from logic import add_record, delete_record, find_records, set_completed, statistics
from storage import load_records, save_records


def read_non_empty_text(prompt):
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Ошибка: значение не может быть пустым.")


def read_non_negative_int(prompt):
    while True:
        raw_value = input(prompt).strip()
        try:
            number = int(raw_value)
        except ValueError:
            print("Ошибка: введите целое число.")
            continue
        if number < 0:
            print("Ошибка: число не может быть отрицательным.")
            continue
        return number


def read_positive_id(prompt):
    while True:
        raw_value = input(prompt).strip()
        try:
            record_id = int(raw_value)
        except ValueError:
            print("Ошибка: ID должен быть целым числом.")
            continue
        if record_id <= 0:
            print("Ошибка: ID должен быть положительным числом.")
            continue
        return record_id


def print_records_list(records):
    if not records:
        print("Нет записей.")
        return
    for record in sorted(records, key=lambda item: item["id"]):
        status_label = "прочитана" if record["completed"] else "не прочитана"
        print(
            f"ID: {record['id']} | Название: {record['title']} | "
            f"Категория: {record['category']} | Страниц: {record['amount']} стр. | Статус: {status_label}"
        )


def handle_save(data_path, records):
    try:
        save_records(data_path, records)
    except (OSError, ValueError) as error:
        print(f"Ошибка при сохранении данных: {error}")
        return False
    print("Данные успешно сохранены.")
    return True


def print_menu():
    print("\n--- Список книг для чтения ---")
    print("1. Показать записи")
    print("2. Добавить запись")
    print("3. Найти записи")
    print("4. Изменить статус")
    print("5. Удалить запись")
    print("6. Показать статистику")
    print("7. Сохранить данные")
    print("8. Выйти")


def main():
    data_path = Path(__file__).resolve().parent / "data.json"

    if not data_path.exists():
        records = []
        print("Файл data.json не найден. Начинаем работу с пустым списком.")
    else:
        try:
            records = load_records(data_path)
        except UnicodeDecodeError:
            print("Критическая ошибка: файл data.json имеет неверную кодировку (ожидается UTF-8).")
            return
        except json.JSONDecodeError as error:
            print(f"Критическая ошибка: повреждённый JSON в data.json ({error}).")
            return
        except ValueError as error:
            print(f"Критическая ошибка структуры данных в data.json: {error}")
            return
        except OSError as error:
            print(f"Критическая ошибка доступа к файлу data.json: {error}")
            return

    while True:
        print_menu()
        choice = input("Выберите пункт меню (1-8): ").strip()

        if choice == "1":
            print_records_list(records)

        elif choice == "2":
            title = read_non_empty_text("Введите название книги: ")
            category = read_non_empty_text("Введите категорию книги: ")
            amount = read_non_negative_int("Введите количество страниц (>= 0): ")
            created = add_record(records, title, category, amount)
            print(f"Добавлена книга с ID {created['id']}: '{created['title']}'.")

        elif choice == "3":
            query = input("Введите подстроку для поиска по названию: ").strip()
            if not query:
                print("Ошибка: поисковый запрос не может быть пустым.")
                continue
            found = find_records(records, query)
            if not found:
                print("Ничего не найдено.")
            else:
                print(f"Найдено записей: {len(found)}")
                print_records_list(found)

        elif choice == "4":
            if not records:
                print("Нет записей.")
                continue
            target_id = read_positive_id("Введите ID книги для изменения статуса: ")
            while True:
                status_choice = input("Выберите новый статус (1 - прочитана, 2 - не прочитана): ").strip()
                if status_choice == "1":
                    new_status = True
                    break
                if status_choice == "2":
                    new_status = False
                    break
                print("Ошибка: введите 1 или 2.")
            if set_completed(records, target_id, new_status):
                print("Статус книги обновлён.")
            else:
                print(f"Запись с ID {target_id} не найдена. Данные не изменены.")

        elif choice == "5":
            if not records:
                print("Нет записей.")
                continue
            target_id = read_positive_id("Введите ID книги для удаления: ")
            exists = any(record["id"] == target_id for record in records)
            if not exists:
                print(f"Запись с ID {target_id} не найдена.")
                continue
            confirmation = input(f"Вы уверены, что хотите удалить запись с ID {target_id}? (да/нет): ").strip().lower()
            if confirmation == "да":
                delete_record(records, target_id)
                print("Запись удалена.")
            else:
                print("Удаление отменено.")

        elif choice == "6":
            stats = statistics(records)
            print(f"Всего книг: {stats['total']}")
            print(f"Прочитано: {stats['completed']}")
            print(f"Не прочитано: {stats['uncompleted']}")
            print(f"Всего страниц: {stats['total_amount']} стр.")
            if not stats["by_category"]:
                print("Страниц по категориям: нет данных.")
            else:
                print("Страниц по категориям:")
                for category, pages in stats["by_category"].items():
                    print(f"  {category}: {pages} стр.")

        elif choice == "7":
            handle_save(data_path, records)

        elif choice == "8":
            while True:
                answer = input("Сохранить текущие данные перед выходом? (да/нет): ").strip().lower()
                if answer == "да":
                    if handle_save(data_path, records):
                        print("Работа завершена.")
                        return
                    break
                if answer == "нет":
                    print("Работа завершена без сохранения.")
                    return
                print("Ошибка: введите 'да' или 'нет'.")

        else:
            print("Неизвестная команда. Выберите номер от 1 до 8.")


if __name__ == "__main__":
    main()
