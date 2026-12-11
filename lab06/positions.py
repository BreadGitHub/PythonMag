raw_parts = input("Введите целые числа через пробел: ").split()
numbers = [int(part) for part in raw_parts]

if len(numbers) == 0:
    print("Нет данных")
else:
    max_value = max(numbers)
    max_indices = []
    for index, value in enumerate(numbers):
        if value == max_value:
            max_indices.append(index)
    print(f"Позиции максимума: {max_indices}")
