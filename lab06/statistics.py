raw_parts = input("Введите целые числа через пробел: ").split()
numbers = [int(part) for part in raw_parts]

if len(numbers) == 0:
    print("Нет данных")
else:
    count = len(numbers)
    total_sum = sum(numbers)
    min_value = min(numbers)
    max_value = max(numbers)
    average_value = total_sum / count

    print(f"Количество: {count}")
    print(f"Сумма: {total_sum}")
    print(f"Минимум: {min_value}")
    print(f"Максимум: {max_value}")
    print(f"Среднее: {average_value:.2f}")
