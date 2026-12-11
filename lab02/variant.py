total_books = int(input("Введите общее количество книг: "))
box_capacity = int(input("Введите вместимость одной коробки: "))

full_boxes = total_books // box_capacity
remaining_books = total_books % box_capacity
min_boxes = (total_books + box_capacity - 1) // box_capacity

print(f"Полностью заполненных коробок: {full_boxes}")
print(f"Остаток книг: {remaining_books}")
print(f"Минимальное количество коробок: {min_boxes}")

