try:
    #кодировка русского и английского алфавита
    eng_down = ''.join(chr(x) for x in range(97, 123))
    eng_up = ''.join(chr(x) for x in range(65, 91))

    rus_down = ''.join(chr(x) for x in range(1072, 1104))
    rus_down = rus_down[:6] + 'ё' + rus_down[6:]

    rus_up = ''.join(chr(x) for x in range(1040, 1072))
    rus_up = rus_up[:6] + 'Ё' + rus_up[6:]

    with open('secret.txt', 'r', encoding='utf-8') as f:
        text = f.read()

    def charshift(c, alphabet, shift):
        if c in alphabet:
            idx = alphabet.index(c)
            return alphabet[(idx + shift) % len(alphabet)]
        return c

    encrypted = ''
    for char in text:
        if char in eng_down:
            encrypted += charshift(char, eng_down, 3)
        elif char in eng_up:
            encrypted += charshift(char, eng_up, 3)
        elif char in rus_down:
            encrypted += charshift(char, rus_down, 3)
        elif char in rus_up:
            encrypted += charshift(char, rus_up, 3)
        else:
            encrypted += char

    with open('encrypted.txt', 'w', encoding='utf-8') as f:
        f.write(encrypted)

    decrypted = ''
    for char in encrypted:
        if char in eng_down:
            decrypted += charshift(char, eng_down, -3)
        elif char in eng_up:
            decrypted += charshift(char, eng_up, -3)
        elif char in rus_down:
            decrypted += charshift(char, rus_down, -3)
        elif char in rus_up:
            decrypted += charshift(char, rus_up, -3)
        else:
            decrypted += char

    with open('decrypted.txt', 'w', encoding='utf-8') as f:
        f.write(decrypted)

    print("шифр сохранён в файле encrypted.txt")
    print("разшифровка сохранёна в файле decrypted.txt")

except FileNotFoundError:
    print("файла secret.txt нет")