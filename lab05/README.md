Запуск программы:
1. Открыть терминал в папке с файлами.
2. Запустить нужный скрипт командой `python normalize.py`, `python palindrome.py`, `python replace.py`, `python variant.py` или `python palindrome_loop.py`.

Выполнены проверки:
1. `normalize.py`:  ввод `"  Один   два  "` и пустой строки `""`.
2. `palindrome.py` и `palindrome_loop.py`: сравнение работы обоих скриптов на одинаковых входах: `"А роза упала на лапу Азора"`, `"а     "`, `"     "` (строка из пробелов), `"Python"`, `"А!"`.
3. `replace.py`:    ввод `"a::b:"` и `"abc"`.
4. `variant.py`:    ввод контрольного текста `"Анна, армия! Я читаю. Книга, край, рама."`, пустого ввода `""` и строки `"!!!"`.

Результаты получены:
1. `normalize.py`:
   - `"  Один   два  "` -> исходная длина `14`, новая длина `8`, текст `"Один два"`, слов `2`.
   - `""` -> исходная длина `0`, новая длина `0`, текст `""`, слов `0`.
2. `palindrome.py` и `palindrome_loop.py`:
   - `"А роза упала на лапу Азора"` -> `Палиндром`
   - `"а     "` -> `Палиндром`
   - `"     "` -> `Нет текста`
   - `"Python"` -> `Не палиндром`
   - `"А!"` -> `Не палиндром`
3. `replace.py`:
   - `"a::b:"` -> количество замен `3`, новая строка `"a--b-"`.
   - `"abc"` -> количество замен `0`, новая строка `"abc"`.
4. `variant.py`:
   - `"Анна, армия! Я читаю. Книга, край, рама."` -> выведены `армия`, `я`, `Количество: 2`.
   - `""` -> выведено `Нет совпадений`, `Количество: 0`.
   - `"!!!"` -> выведено `Нет совпадений`, `Количество: 0`.

Пример работы программы:
1. Пример работы `normalize.py`:
<img width="654" height="131" alt="image" src="https://github.com/user-attachments/assets/8481cf06-7788-4af2-9344-ca7308d7ec02" />

2. Пример работы `palindrome_loop.py`:
<img width="657" height="167" alt="image" src="https://github.com/user-attachments/assets/7721faa0-1f9f-487d-b50c-f6037f1b5996" />

3. Пример работы `palindrome.py`:
<img width="660" height="102" alt="image" src="https://github.com/user-attachments/assets/b38b09d6-6e3c-4ada-92f7-eb306941ded9" />

4. Пример работы `replace.py`:
<img width="652" height="95" alt="image" src="https://github.com/user-attachments/assets/52d63337-07b6-4193-a3df-3ebb13e4159c" />

5. Пример работы `variant.py`:
<img width="659" height="117" alt="image" src="https://github.com/user-attachments/assets/4c82e828-5e94-49d2-8aad-59fc65ba0ad6" />
