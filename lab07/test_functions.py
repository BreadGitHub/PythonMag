from functions import average, is_palindrome, normalize_text, select_numbers, sum_digits

assert sum_digits(0) == 0
assert sum_digits(507) == 12
assert sum_digits(-507) == 12
assert average([]) is None
assert average([2, 4, 6]) == 4
assert abs(average([1, 2]) - 1.5) < 1e-9
assert normalize_text("  ПРИВЕТ   Мир  ") == "привет мир"
assert normalize_text("   ") == ""
print("Базовые проверки пройдены")

assert select_numbers([-5, 0, 2, 5], 2) == [-5, 0]
assert select_numbers([], 5) == []
assert select_numbers([1, 2, 3], 2) == [1]
assert select_numbers([-3, 0, -3, 2, 0], 1) == [-3, 0, -3, 0]

original_list = [-5, 0, 2, 5]
list_copy = list(original_list)
_ = select_numbers(original_list, 2)
assert original_list == list_copy
print("Проверки select_numbers (вариант) пройдены")

assert is_palindrome("А роза упала на лапу Азора") is True
assert is_palindrome("а     ") is True
assert is_palindrome("   ") is False
assert is_palindrome("") is False
assert is_palindrome("Python") is False
assert is_palindrome("А!") is False
print("Проверки is_palindrome пройдены")
