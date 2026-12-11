from pathlib import Path
from files_lab import export_matrix_to_csv, read_matrix, selected_sum
from table import column_sums, row_sums


def read_positive_integer():
    while True:
        raw_value = input("Введите целое число больше нуля: ")
        try:
            number = int(raw_value)
        except ValueError:
            print("Ошибка: введено не целое число.")
            continue

        if number <= 0:
            print("Ошибка: число должно быть больше нуля.")
            continue

        return number


if __name__ == "__main__":
    valid_size = read_positive_integer()
    print(f"Принято корректное число: {valid_size}")

    base_dir = Path(__file__).resolve().parent
    input_path = base_dir / "matrix.txt"
    report_path = base_dir / "report.txt"
    csv_path = base_dir / "matrix.csv"

    try:
        matrix = read_matrix(input_path)
    except FileNotFoundError:
        print(f"Ошибка доступа: файл '{input_path.name}' не найден.")
        raise SystemExit
    except UnicodeDecodeError:
        print(f"Ошибка кодировки: файл '{input_path.name}' должен быть в кодировке UTF-8.")
        raise SystemExit
    except PermissionError:
        print(f"Ошибка доступа: нет прав на чтение файла '{input_path.name}'.")
        raise SystemExit
    except OSError as error:
        print(f"Ошибка файловой системы при чтении '{input_path.name}': {error}")
        raise SystemExit
    except ValueError as error:
        print(error)
        raise SystemExit

    rows_result = row_sums(matrix)
    cols_result = column_sums(matrix)
    variant_result = selected_sum(matrix)

    rows_line = " ".join(str(value) for value in rows_result)
    cols_line = " ".join(str(value) for value in cols_result)
    report_text = (
        f"Суммы строк: {rows_line}\n"
        f"Суммы столбцов: {cols_line}\n"
        f"Результат варианта: {variant_result}\n"
    )

    try:
        with open(report_path, mode="w", encoding="utf-8") as report_file:
            report_file.write(report_text)
        export_matrix_to_csv(matrix, csv_path)
    except PermissionError:
        print(f"Ошибка доступа: нет прав на запись в '{report_path.name}' или '{csv_path.name}'.")
        raise SystemExit
    except OSError as error:
        print(f"Ошибка файловой системы при записи отчёта: {error}")
        raise SystemExit

    print(f"Отчёт успешно записан в '{report_path.name}', таблица экспортирована в '{csv_path.name}'.")
