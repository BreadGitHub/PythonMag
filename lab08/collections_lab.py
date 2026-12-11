def word_counts(text):
    counts = {}
    for raw_word in text.lower().split():
        cleaned_word = raw_word.strip(".,!?;:")
        if not cleaned_word:
            continue
        counts[cleaned_word] = counts.get(cleaned_word, 0) + 1
    return counts

def print_word_counts_sorted(counts):
    for word in sorted(counts):
        print(f"{word} -> {counts[word]}")

def common_topics(first, second):
    return sorted(set(first) & set(second))

def all_topics(first, second):
    return sorted(set(first) | set(second))

def demo_record_and_pair():
    record = {"title": "Основы Python", "hours": 10}
    record["hours"] = 12
    record["completed"] = False

    record_pair = (record["title"], record["hours"])
    title, hours = record_pair
    print(f"Название: {title}, часы: {hours}, завершено: {record['completed']}")

if __name__ == "__main__":
    sample_text = input("Введите текст для подсчёта слов: ")
    counts = word_counts(sample_text)
    print("Частоты слов по алфавиту:")
    print_word_counts_sorted(counts)

    print("\nУчебные интересы:")
    first_topics = ["python", "sql", "python"]
    second_topics = ["sql", "git"]
    print("Общие темы:", common_topics(first_topics, second_topics))
    print("Все темы:", all_topics(first_topics, second_topics))

    print("\nЗапись и пара:")
    demo_record_and_pair()
