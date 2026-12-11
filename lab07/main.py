from functions import average, is_palindrome, normalize_text, select_numbers, sum_digits

number = int(input("Введите целое число: "))
raw_numbers = input("Введите целые числа через пробел: ").split()
numbers = [int(item) for item in raw_numbers]
text = input("Введите произвольный текст: ")
threshold = int(input("Введите неотрицательный порог: "))

digits_sum = sum_digits(number)
avg_value = average(numbers)
normalized = normalize_text(text)
selected_numbers = select_numbers(numbers, threshold)
palindrome_flag = is_palindrome(text)

print(f"Сумма цифр модуля: {digits_sum}")
if avg_value is None:
    print("Среднее: Нет данных")
else:
    print(f"Среднее: {avg_value:.2f}")
print(f"Нормализованный текст: {normalized}")
print(f"Числа меньше порога {threshold}: {selected_numbers}")
print(f"Палиндром: {palindrome_flag}")
