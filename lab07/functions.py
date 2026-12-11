def sum_digits(number):
    current = abs(number)
    total = 0
    while current > 0:
        total += current % 10
        current //= 10
    return total


def average(numbers):
    if len(numbers) == 0:
        return None
    return sum(numbers) / len(numbers)


def normalize_text(text):
    words = text.split()
    return " ".join(words).lower()


def select_numbers(numbers, threshold):
    selected = []
    for number in numbers:
        if number < threshold:
            selected.append(number)
    return selected


def is_palindrome(text):
    cleaned_text = text.replace(" ", "").lower()
    if len(cleaned_text) == 0:
        return False
    return cleaned_text == cleaned_text[::-1]
