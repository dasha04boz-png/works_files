try:
    files = ['file1.txt', 'file2.txt', 'file3.txt']

    with open('combined.txt', 'w', encoding='utf-8') as combo:

        for filename in files:
            with open(filename, 'r', encoding='utf-8') as f:
                content = f.read()

            combo.write(f"=== Содержание {filename} ===\n")
            combo.write(content if content else "файл пустой\n")
            combo.write("\n\n")

    print("результат сохранён в файле combined.txt")

except FileNotFoundError as e:
    print(f"файла {e.filename} нету")
except Exception as e:
    print(f"ошбка {e}")