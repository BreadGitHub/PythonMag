print("Часть А:")
print("Причина ошибки: значения заданы как строки, поэтому оператор '+' выполняет конкатенацию.")

first_str = "2"
second_str = "3"

print("Типы до преобразования:", type(first_str), type(second_str))

first_num = int(first_str)
second_num = int(second_str)

print("Типы после преобразования:", type(first_num), type(second_num))
print("Исправление: строки преобразованы в целые числа через int().")
print("Сумма чисел:", first_num + second_num)

print("\nФрагмент Б:")
print("Причина ошибки: функция input() возвращает строку, сложение строки и числа вызывает TypeError.")

age_str = input("Возраст: ")
print("Тип до преобразования:", type(age_str))

age_num = int(age_str)
print("Тип после преобразования:", type(age_num))
print("Исправление: стал числом, а не строкой.")

print("Возраст через год:", age_num + 1)

print("\nЧасть В:")
print("Причина ошибки: деление имеет более высокий приоритет, чем сложение, поэтому на 3 делится только third.")

first = 4
second = 7
third = 10
average = (first + second + third) / 3

print("Исправление: сумма переменных заключена в круглые скобки для изменения порядка операций.")
print("Среднее значение:", average)
