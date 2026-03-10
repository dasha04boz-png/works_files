try:
    words = []

    with open('words.txt', 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                words.append(line.strip())

    if not words:
        print("файл пуст")
    else:
        sortalfa = sorted(words)
        sortlength = sorted(words, key=len)
        sortrevalfa = sorted(words, reverse=True)

        with open('sorted_alphabetically.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(sortalfa))

        with open('sorted_by_length.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(sortlength))

        with open('sorted_reverse.txt', 'w', encoding='utf-8') as f:
            f.write('\n'.join(sortrevalfa))

        print("результаты разсортированы и сохранены по файлам")

except FileNotFoundError:
    print("файла words.txt нет")