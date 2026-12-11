raw_text = input("Введите текст: ")
cleaned_text = raw_text.replace(" ", "").lower()
# Палиндром это когда читается одинаково с двух сторон
if len(cleaned_text) == 0:
    print("Нет текста")
elif cleaned_text == cleaned_text[::-1]:
    print("Палиндром")
else:
    print("Не палиндром")

