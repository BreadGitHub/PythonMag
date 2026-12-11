storage_load = int(input("Введите заполненность хранилища (от 0 до 100): "))

if storage_load < 0 or storage_load > 100:
    print("Ошибка диапазона")
elif storage_load <= 49:
    print("Свободно")
elif storage_load <= 89:
    print("Мало места")
else:
    print("Почти заполнено")
