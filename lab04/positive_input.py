rejected_attempts = 0
number = int(input("Введите положительное целое число: "))

while number <= 0:
    rejected_attempts += 1
    number = int(input("Число не положительное. Повторите ввод: "))

print(f"Квадрат числа: {number ** 2}")
print(f"Количество отклонённых попыток: {rejected_attempts}")
