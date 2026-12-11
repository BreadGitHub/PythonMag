from table import column_sums, diagonal_pattern, row_sums, transform


def print_matrix(matrix):
    if len(matrix) == 0:
        print("[]")
        return
    for row in matrix:
        print(" ".join(str(item) for item in row))


rows_count = int(input("Введите количество строк матрицы: "))
matrix = []

if rows_count > 0:
    expected_length = None
    for row_num in range(1, rows_count + 1):
        while True:
            raw_parts = input(f"Введите элементы строки {row_num} через пробел: ").split()
            row = [int(part) for part in raw_parts]
            if len(row) == 0:
                print("Ошибка: строка не должна быть пустой.")
                continue
            if expected_length is None:
                expected_length = len(row)
                matrix.append(row)
                break
            if len(row) != expected_length:
                print(f"Ошибка: ожидается {expected_length} элементов в строке.")
                continue
            matrix.append(row)
            break

print("\nВведённая матрица:")
print_matrix(matrix)
print("Суммы строк:", row_sums(matrix))
print("Суммы столбцов:", column_sums(matrix))

transformed = transform(matrix)
print("\nПреобразованная матрица (положительные заменены на 1):")
print_matrix(transformed)

pattern_size = int(input("\nВведите размер квадратного узора (>= 1): "))
while pattern_size < 1:
    pattern_size = int(input("Ошибка: размер должен быть >= 1. Повторите ввод: "))

print("Диагональный узор:")
print_matrix(diagonal_pattern(pattern_size))
