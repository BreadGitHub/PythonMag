n = int(input("Введите количество чисел n (n >= 0): "))
if n < 0:
    print("Ошибка: n не может быть отрицательным.")
    raise SystemExit

negative_count = 0
negative_sum = 0

for i in range(1, n + 1):
    current_number = int(input(f"Введите число {i}: "))
    if current_number < 0:
        negative_count += 1
        negative_sum += current_number

print(f"Количество отрицательных чисел: {negative_count}")
print(f"Сумма отрицательных чисел: {negative_sum}")
