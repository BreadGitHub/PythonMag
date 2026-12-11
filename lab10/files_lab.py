import csv
from pathlib import Path


def read_matrix(path):
    file_path = Path(path)
    content = file_path.read_text(encoding="utf-8")

    if content.endswith("\r\n"):
        content = content[:-2]
    elif content.endswith("\n"):
        content = content[:-1]

    if not content:
        raise ValueError("Ошибка формата: файл пуст.")

    lines = content.split("\n")
    header_parts = lines[0].split()
    if len(header_parts) != 2:
        raise ValueError("Ошибка формата в строке 1: заголовок должен содержать два числа.")

    try:
        rows_count = int(header_parts[0])
        cols_count = int(header_parts[1])
    except ValueError:
        raise ValueError("Ошибка формата в строке 1: размеры матрицы должны быть целыми числами.")

    if rows_count <= 0 or cols_count <= 0:
        raise ValueError("Ошибка формата в строке 1: количество строк и столбцов должно быть больше нуля.")

    actual_data_lines = len(lines) - 1
    if actual_data_lines != rows_count:
        raise ValueError(
            f"Ошибка формата: ожидалось строк данных: {rows_count}, получено: {actual_data_lines}."
        )

    matrix = []
    for line_index in range(1, len(lines)):
        line_number = line_index + 1
        raw_line = lines[line_index]
        if not raw_line.strip():
            raise ValueError(f"Ошибка формата в строке {line_number}: пустая строка данных.")

        parts = raw_line.split()
        if len(parts) != cols_count:
            raise ValueError(
                f"Ошибка формата в строке {line_number}: ожидалось элементов: {cols_count}, получено: {len(parts)}."
            )

        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError(f"Ошибка формата в строке {line_number}: значение '{part}' не является целым числом.")
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    total = 0
    for row in matrix:
        for value in row:
            if value < 0:
                total += value
    return total


def export_matrix_to_csv(matrix, csv_path):
    with open(csv_path, mode="w", encoding="utf-8", newline="") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerows(matrix)

