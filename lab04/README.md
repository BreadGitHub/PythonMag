Запуск программы:
1. Открыть терминал в папке с файлами.
2. Запустить нужный скрипт командой `python range_numbers.py`, `python statistics.py`, `python positive_input.py`, `python variant.py` или `python prime_check.py`.

Выполнены проверки:
1. `range_numbers.py`:  ввод `(3, 7)` (возрастание), `(7, 3)` (убывание), `(5, 5)` (равенство).
2. `statistics.py`:     ввод `n=4` и отрицательных чисел `(-10, -3, -25, -1)`, а также смешанного набора `n=3` (`-5, 12, 0`).
3. `positive_input.py`: ввод `-4`, `0`, затем `6`.
4. `variant.py`:        контрольный набор `n=7` с числами `-12, -3, 0, 2, 10, 15, 20`, а также набор без отрицательных чисел (`n=3`: `0, 5, 10`) и `n=0`.
5. `prime_check.py`:    ввод чисел `2`, `9`, `17`, `49`.

Результаты получены:
1. `range_numbers.py`:  для `(3, 7)` выведены числа `3, 4, 5, 6, 7`; для `(7, 3)` - `7, 6, 5, 4, 3`; для `(5, 5)` - `5`.
2. `statistics.py`:     для `(-10, -3, -25, -1)` сумма `-39`, положительных `0`, максимум `-1` (инициализация первым элементом сработала корректно); для `(-5, 12, 0)` сумма `7`, положительных `1`, максимум `12`.
3. `positive_input.py`: выведено `Квадрат числа: 36` и `Количество отклонённых попыток: 2`.
4. `variant.py`:        на контрольном наборе получено `Количество отрицательных чисел: 2` и `Сумма отрицательных чисел: -15`; при отсутствии отрицательных и при `n=0` оба результата равны `0`.
5. `prime_check.py`:    `2` -> `Простое`, `9` -> `Составное`, `17` -> `Простое`, `49` -> `Составное`.

Пример работы программы:
1. Пример работы `positive_input.py`:
<img width="657" height="148" alt="image" src="https://github.com/user-attachments/assets/e6cfc763-c404-414d-bd63-7d8a6594bcea" />

2. Пример работы `prime_check.py`:
<img width="654" height="168" alt="image" src="https://github.com/user-attachments/assets/6f945439-1fe4-4db5-a6a7-0d4a396a0f5e" />

3. Пример работы `range_numbers.py`:
<img width="653" height="181" alt="image" src="https://github.com/user-attachments/assets/7461272e-e49f-4b39-b1fe-04ec9836c42a" />

4. Пример работы `statistics.py`:
<img width="660" height="184" alt="image" src="https://github.com/user-attachments/assets/b75c3479-80a6-4d54-b825-cdbfa680f5aa" />

5. Пример работы `variant.py`:
<img width="653" height="149" alt="image" src="https://github.com/user-attachments/assets/9a2d4c62-66b4-4a28-9998-59b5eb47c748" />
