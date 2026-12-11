from table import column_sums, diagonal_pattern, row_sums, transform
# Здесь должно быть симметрично, пример:
# 0 1 1
# 2 0 1
# 2 2 0

assert row_sums([[1, 2, 3], [4, 5, 6]]) == [6, 15]
assert column_sums([[1, 2, 3], [4, 5, 6]]) == [5, 7, 9]

assert row_sums([[7]]) == [7]
assert column_sums([[7]]) == [7]
assert diagonal_pattern(1) == [[0]]

assert row_sums([[1], [-1], [0]]) == [1, -1, 0]
assert column_sums([[1], [-1], [0]]) == [0]

assert row_sums([]) == []
assert column_sums([]) == []
assert transform([]) == []

# 
assert diagonal_pattern(3) == [[0, 1, 1], [2, 0, 1], [2, 2, 0] ]

source_matrix = [[-2, 0, 3], [4, -5, 6]]
transformed_matrix = transform(source_matrix)
assert transformed_matrix == [[-2, 0, 1], [1, -5, 1]]

transformed_matrix[0][0] = 999
assert source_matrix == [[-2, 0, 3], [4, -5, 6]]

print("Все проверки пройдены")
