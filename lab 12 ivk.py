def save_keys(input_file, output_file):
    dictionary = {}

    with open(input_file, "r", encoding="utf-8") as file:
        for line in file:
            key, value = line.strip().split(":", 1)
            dictionary[key.strip()] = value.strip()

    keys = list(dictionary.keys())

    with open(output_file, "w", encoding="utf-8") as file:
        for key in keys:
            file.write(key + "\n")

    return dictionary

def print_unique_values(dictionary):
    unique_values = set(dictionary.values())

    print("Унікальні значення:")
    for value in unique_values:
        print(value)

        dictionary = save_keys("input.txt", "keys.txt")

print("Ключі успішно записано у файл keys.txt")

dictionary = save_keys("input.txt", "keys.txt")
print_unique_values(dictionary)