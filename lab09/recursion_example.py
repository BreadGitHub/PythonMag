def factorial(number):
    if number == 0:
        return 1
    return number * factorial(number - 1)


def factorial_iterative(number):
    result = 1
    for i in range(2, number + 1):
        result *= i
    return result


assert factorial(0) == 1
assert factorial(5) == 120

for n in range(21):
    assert factorial(n) == factorial_iterative(n)

print("Рекурсивный и итеративный факториал совпадают для всех чисел от 0 до 20")
