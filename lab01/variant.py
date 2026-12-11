order_title = input("Введите название заказа: ")
customer_name = input("Введите имя заказчика: ")

first_item_name = input("Введите название первой позиции: ")
first_item_count = int(input("Введите количество первой позиции: "))
first_item_price = float(input("Введите цену первой позиции (руб.): "))

second_item_name = input("Введите название второй позиции: ")
second_item_count = int(input("Введите количество второй позиции: "))
second_item_price = float(input("Введите цену второй позиции (руб.): "))

if first_item_count < 0 or second_item_count < 0:
    print("Ошибка: количество не может быть отрицательным.")
    raise SystemExit

if first_item_price < 0 or second_item_price < 0:
    print("Ошибка: цена не может быть отрицательной.")
    raise SystemExit

delivery_cost = float(input("Введите стоимость доставки (руб.): "))
if delivery_cost < 0:
    print("Ошибка: стоимость доставки не может быть отрицательной.")
    raise SystemExit

first_item_total = first_item_count * first_item_price
second_item_total = second_item_count * second_item_price
items_subtotal = first_item_total + second_item_total
grand_total = items_subtotal + delivery_cost
total_units = first_item_count + second_item_count

paid_amount = float(input("Введите внесённую сумму (руб.): "))
if paid_amount < grand_total:
    print("Ошибка: внесённая сумма меньше общей стоимости заказа.")
    raise SystemExit

change_amount = paid_amount - grand_total

print(f"\nЗаказ: {order_title}")
print(f"Заказчик: {customer_name}")
print(f"{first_item_name} | {first_item_count} | {first_item_price:.2f} | {first_item_total:.2f}")
print(f"{second_item_name} | {second_item_count} | {second_item_price:.2f} | {second_item_total:.2f}")
print(f"Стоимость товаров без доставки: {items_subtotal:.2f} руб.")
print(f"Общая сумма с доставкой: {grand_total:.2f} руб.")
print(f"Общее количество единиц: {total_units}")
print(f"Сдача: {change_amount:.2f} руб.")
