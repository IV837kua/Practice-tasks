s = input("Введіть слова через пробіл: ")
words = s.split()
max_word = words[0]
max_count = words[0].count("а")
for word in words:
    count = word.count("а")
    if count > max_count:
        max_count = count
        max_word = word
print("Шукане слово", max_word)
print("Кількість літер а:", max_count)