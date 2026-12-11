n = int(input("Введите целое число n (n >= 2): "))
if n < 2:
    print("Ошибка: n должно быть не меньше 2.")
    raise SystemExit

is_prime = True
divisor = 2

while divisor * divisor <= n:
    if n % divisor == 0:
        is_prime = False
        break
    divisor += 1

if is_prime:
    print("Простое")
else:
    print("Составное")
