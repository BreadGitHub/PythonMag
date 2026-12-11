raw_text = input("Введите текст: ")
raw_words = raw_text.split()
matched_count = 0

for raw_word in raw_words:
    cleaned_word = raw_word.strip(".,!?;:").lower()
    if not cleaned_word:
        continue
    if cleaned_word.endswith("я"):
        print(cleaned_word)
        matched_count += 1

if matched_count == 0:
    print("Нет совпадений")

print(f"Количество: {matched_count}")

