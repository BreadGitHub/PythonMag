first_room = input("Введите название первой аудитории: ")
second_room = input("Введите название второй аудитории: ")

print("Исходные значения:")
print("first_room:", first_room)
print("second_room:", second_room)

temp_room = first_room
first_room = second_room
second_room = temp_room

print("Значения после обмена:")
print("first_room:", first_room)
print("second_room:", second_room)
