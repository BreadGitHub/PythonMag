raw_text = input("Введите текст: ")
original_length = len(raw_text)

words = raw_text.split()
normalized_text = " ".join(words)
new_length = len(normalized_text)
word_count = len(words)

print(f"Исходная длина: {original_length}")
print(f"Новая длина: {new_length}")
print(f"Нормализованный текст: {normalized_text}")
print(f"Количество слов: {word_count}")

