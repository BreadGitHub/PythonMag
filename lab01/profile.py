last_name = input("Введите фамилию: ")
first_name = input("Введите имя: ")
group = input("Введите группу: ")
city = input("Введите город: ")
age = int(input("Введите возраст (от 1 до 120): "))
if age < 1 or age > 120:
    print("Ошибка: возраст должен быть от 1 до 120.")
    raise SystemExit

favorite_subject = input("Введите любимый предмет: ")
weekly_hours = float(input("Введите количество часов подготовки в неделю: "))
if weekly_hours < 0:
    print("Ошибка: часы подготовки не могут быть отрицательными.")
    raise SystemExit

full_name = f"{first_name} {last_name}"
age_in_four_years = age + 4
four_weeks_hours = weekly_hours * 4
daily_average_hours = weekly_hours / 7

print("\n--- Карточка студента ---")
print(f"Полное имя: {full_name}")
print(f"Группа: {group}")
print(f"Город: {city}")
print(f"Возраст: {age}")
print(f"Возраст через четыре года: {age_in_four_years}")
print(f"Любимый предмет: {favorite_subject}")
print(f"Часов подготовки в неделю: {weekly_hours:.2f}")
print(f"Время подготовки за четыре недели: {four_weeks_hours:.2f}")
print(f"Среднее время подготовки в день: {daily_average_hours:.2f}")
