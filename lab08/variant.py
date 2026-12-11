def totals_by_category(records):
    totals = {}
    for record in records:
        category = record["category"]
        totals[category] = totals.get(category, 0) + record["amount"]
    return totals

def titles_in_category(records, category):
    titles = []
    for record in records:
        if record["category"] == category:
            titles.append(record["title"])
    return titles

def sorted_category_totals(records):
    totals = totals_by_category(records)
    return sorted(totals.items(), key=lambda item: (-item[1], item[0]))

if __name__ == "__main__":
    book_catalog = [
        {"title": "Изучаем Python", "category": "программирование", "amount": 5},
        {"title": "Алгоритмы. Построение и анализ", "category": "алгоритмы", "amount": 2},
        {"title": "Чистый код", "category": "программирование", "amount": 3},
        {"title": "SQL. Сборник рецептов", "category": "базы данных", "amount": 4},
        {"title": "Грокаем алгоритмы", "category": "алгоритмы", "amount": 6},
    ]

    print("Сводка по категориям (по алфавиту):")
    category_totals = totals_by_category(book_catalog)
    for category in sorted(category_totals):
        print(f"{category}: {category_totals[category]}")

    print("Сводка (по убыванию суммы, затем по названию):", sorted_category_totals(book_catalog))

    search_category = input("Введите категорию книг для поиска: ")
    found_titles = titles_in_category(book_catalog, search_category)
    print(f"Книги в категории '{search_category}': {found_titles}")
