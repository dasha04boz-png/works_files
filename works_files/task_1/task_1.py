try:
    with open('input.txt', 'r', encoding='utf-8') as file:
        lines = file.readlines()

    linecount = len(lines)

    wordcount = 0
    for line in lines:
        words = line.split()
        wordcount += len(words)

    with open('statistics.txt', 'w', encoding='utf-8') as outputfile:
        outputfile.write(f"строки: {linecount}\n")
        outputfile.write(f"слов: {wordcount}\n")

    print("результат сохранён в файле statistics.txt")

except FileNotFoundError:
    print("файла input.txt нету")
except Exception as e:
    print(f"ошибка {e}")