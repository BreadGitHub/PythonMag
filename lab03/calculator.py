first_num = float(input("Введите первое число: "))
second_num = float(input("Введите второе число: "))
operation = input("Введите операцию (+, -, *, /): ")

if operation == "+":
    print(f"Результат: {first_num + second_num:.2f}")
elif operation == "-":
    print(f"Результат: {first_num - second_num:.2f}")
elif operation == "*":
    print(f"Результат: {first_num * second_num:.2f}")
elif operation == "/":
    if second_num == 0:
        print("Деление на ноль запрещено")
    else:
        print(f"Результат: {first_num / second_num:.2f}")
else:
    print("Неизвестная операция")
