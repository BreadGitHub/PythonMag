first_num = int(input("Введите первое целое число: "))
second_num = int(input("Введите второе целое число: "))
third_num = int(input("Введите третье целое число: "))

min_num = first_num
if second_num < min_num:
    min_num = second_num
if third_num < min_num:
    min_num = third_num

print("Минимальное число:", min_num)
