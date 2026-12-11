raw_text = input("Введите текст: ")
cleaned_text = raw_text.replace(" ", "").lower()
text_length = len(cleaned_text)

if text_length == 0:
    print("Нет текста")
else:
    is_palindrome = True
    for i in range(text_length // 2):
        if cleaned_text[i] != cleaned_text[text_length - 1 - i]:
            is_palindrome = False
            break
    if is_palindrome:
        print("Палиндром")
    else:
        print("Не палиндром")

