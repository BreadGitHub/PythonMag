raw_text = input("Введите текст: ")
colon_count = raw_text.count(":")
updated_text = raw_text.replace(":", "-")

print(f"Количество замен: {colon_count}")
print(f"Новая строка: {updated_text}")

