import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from files_lab import export_matrix_to_csv, read_matrix, selected_sum

with TemporaryDirectory() as directory:
    base_dir = Path(directory)

    path = base_dir / "matrix.txt"
    path.write_text("1 2\n7 -1\n", encoding="utf-8")
    assert read_matrix(path) == [[7, -1]]
    print("Проверка чтения пройдена")

    path.write_text("1 1\n0\n", encoding="utf-8")
    assert read_matrix(path) == [[0]]

    path.write_text("", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена: пустой файл"

    path.write_text("0 3\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена: заголовок 0 3"

    path.write_text("1 2\n1\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError as error:
        assert "строке 2" in str(error)
    else:
        assert False, "Ошибка не обнаружена: строка 1 при заголовке 1 2"

    path.write_text("1 2\n1 x\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError as error:
        assert "строке 2" in str(error)
    else:
        assert False, "Ошибка не обнаружена: строка 1 x при заголовке 1 2"

    path.write_text("1 1\n5\n6\n", encoding="utf-8")
    try:
        read_matrix(path)
    except ValueError:
        pass
    else:
        assert False, "Ошибка не обнаружена: две строки данных при заголовке 1 1"

    missing_path = base_dir / "missing.txt"
    try:
        read_matrix(missing_path)
    except FileNotFoundError:
        pass
    else:
        assert False, "Ошибка не обнаружена: отсутствующий путь"

    assert selected_sum([[1, -2, 3], [4, 0, -6]]) == -8
    assert selected_sum([[0, 5], [2, 8]]) == 0
    assert selected_sum([[-4]]) == -4
    assert selected_sum([[4]]) == 0
    assert selected_sum([]) == 0

    csv_path = base_dir / "export.csv"
    sample_matrix = [[1, -2, 3], [4, 0, -6]]
    export_matrix_to_csv(sample_matrix, csv_path)
    with open(csv_path, mode="r", encoding="utf-8", newline="") as f:
        rows = list(csv.reader(f))
    assert rows == [["1", "-2", "3"], ["4", "0", "-6"]]

print("Все проверки пройдены")

