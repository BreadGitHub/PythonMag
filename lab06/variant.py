raw_parts = input("Введите целые числа через пробел: ").split()
numbers = [int(part) for part in raw_parts]

negative_numbers = []
for number in numbers:
    if number < 0:
        negative_numbers.append(number)

sorted_negatives = sorted(negative_numbers)

print(f"Выборка: {negative_numbers}")
print(f"Количество: {len(negative_numbers)}")
print(f"Сумма: {sum(negative_numbers)}")
print(f"Отсортированная копия: {sorted_negatives}")
