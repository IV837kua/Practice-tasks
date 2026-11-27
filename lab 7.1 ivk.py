z = int(input("Введіть кількість слів: "))
words = []
for i in range(z):
    word = input("Введіть слово: ")
    words.append(word)
    max_len = max(len(word) for word in words)
    print("Результат:")
    for word in words:
        new_word = "&" * (max_len - len(word)) + word
        print(new_word)
        