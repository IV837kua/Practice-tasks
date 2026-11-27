websites = (
    "https://www.ukr.net",
    "https://www.youtube.com",
    "https://www.wikipedia.org",
    "https://www.python.org"
)
frequency = {}
for site in websites:
    for char in site.lower():
        if 'a' <= char <= 'z':
            frequency[char] = frequency.get(char, 0) + 1
print("Частота появи англійських літер:")
for letter in sorted(frequency):
    print(f"{letter} : {frequency[letter]}")