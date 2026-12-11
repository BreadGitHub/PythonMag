n = int(input("Введите количество чисел n (n >= 1): "))
if n < 1:
    print("Ошибка: не меньше 1.")
    raise SystemExit

first_number = int(input("Введите число 1: "))
total_sum = first_number
positive_count = 1 if first_number > 0 else 0
max_number = first_number

for i in range(2, n + 1):
    current_number = int(input(f"Введите число {i}: "))
    total_sum += current_number
    if current_number > 0:
        positive_count += 1
    if current_number > max_number:
        max_number = current_number

print(f"Сумма: {total_sum}")
print(f"Количество положительных значений: {positive_count}")
print(f"Максимум: {max_number}")
