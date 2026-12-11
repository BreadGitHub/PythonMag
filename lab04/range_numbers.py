a = int(input("Введите первое целое число a: "))
b = int(input("Введите второе целое число b: "))

if a <= b:
    for number in range(a, b + 1):
        print(number)
else:
    for number in range(a, b - 1, -1):
        print(number)
