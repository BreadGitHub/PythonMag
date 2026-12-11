raw_parts = input("Введите целые числа через пробел: ").split()
numbers = [int(part) for part in raw_parts]

unique_numbers = []
for number in numbers:
    if number not in unique_numbers:
        unique_numbers.append(number)

print(f"Без повторов: {unique_numbers}")
