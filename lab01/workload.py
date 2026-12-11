first_subject = input("Введите название первого предмета: ")
first_count = int(input("Введите количество занятий в неделю по первому предмету: "))
first_duration = int(input("Введите продолжительность одного занятия по первому предмету (мин): "))

second_subject = input("Введите название второго предмета: ")
second_count = int(input("Введите количество занятий в неделю по второму предмету: "))
second_duration = int(input("Введите продолжительность одного занятия по второму предмету (мин): "))

if first_count < 0 or second_count < 0:
    print("Ошибка: количество занятий не может быть отрицательным.")
    raise SystemExit

if first_duration <= 0 or second_duration <= 0:
    print("Ошибка: продолжительность занятия должна быть положительной.")
    raise SystemExit

first_total_minutes = first_count * first_duration
second_total_minutes = second_count * second_duration
total_minutes = first_total_minutes + second_total_minutes
total_hours = total_minutes / 60

available_hours = float(input("Введите доступное время на неделю (часы): "))
if available_hours < total_hours:
    print("Ошибка: доступное время не может быть меньше суммарной нагрузки.")
    raise SystemExit

remaining_hours = available_hours - total_hours
four_weeks_hours = total_hours * 4

print(f"\nВремя на {first_subject}: {first_total_minutes} мин")
print(f"Время на {second_subject}: {second_total_minutes} мин")
print(f"Общая нагрузка: {total_minutes} мин ({total_hours:.2f} ч)")
print(f"Остаток свободного времени: {remaining_hours:.2f} ч")
print(f"Нагрузка за четыре недели: {four_weeks_hours:.2f} ч")
