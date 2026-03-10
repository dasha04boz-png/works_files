try:
    searchword = input("введите искомое слово: ").strip()

    if not searchword:
        print("ничего не было введено")
    else:
        with open('text.txt', 'r', encoding='utf-8') as file:
            lines = file.readlines()

        foundlines = []
        totalcount = 0

        for num, line in enumerate(lines, 1):
            wordcount = line.lower().count(searchword.lower())

            if wordcount > 0:
                foundlines.append(num)
                totalcount += wordcount

        with open('search_results.txt', 'w', encoding='utf-8') as f:
            f.write(f"инфа о слове '{searchword}' в файле text.txt\n")

            if totalcount > 0:
                f.write("a. слово найдено\n")
                f.write(f"b. слово '{searchword}' в файле встречается {totalcount} раз\n")
                f.write(f"c. строки где встречается: {', '.join(map(str, foundlines))}\n")
            else:
                f.write("слова не найдено\n")

        print("результат сохранён в файле search_results.txt")

except FileNotFoundError:
    print("файла text.txt нету")
except Exception as e:
    print(f"ошибка {e}")