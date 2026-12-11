# обработку двумерных списков (матриц) без ввода и вывода в консоль
def row_sums(matrix):
    return [sum(row) for row in matrix]


def column_sums(matrix):
    if len(matrix) == 0:
        return []
    cols_count = len(matrix[0])
    sums = [0] * cols_count
    for row in matrix:
        for col_index in range(cols_count):
            sums[col_index] += row[col_index]
    return sums


def diagonal_pattern(size):
    grid = []
    for row in range(size):
        current_row = []
        for column in range(size):
            if row == column:
                current_row.append(0)
            elif row < column:
                current_row.append(1)
            else:
                current_row.append(2)
        grid.append(current_row)
    return grid

# По варианту 2, возвращает новую матрицу той же формы
def transform(matrix):
    new_matrix = []
    for row in matrix:
        new_row = []
        for value in row:
            if value > 0:
                new_row.append(1)
            else:
                new_row.append(value)
        new_matrix.append(new_row)
    return new_matrix
