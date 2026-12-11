raw_parts = input("Введите целые числа через пробел: ").split()
original_numbers = [int(part) for part in raw_parts]

transformed_numbers = []
for number in original_numbers:
    transformed_numbers.append(abs(number))

print(f"Исходный список: {original_numbers}")
print(f"Новый список: {transformed_numbers}")
