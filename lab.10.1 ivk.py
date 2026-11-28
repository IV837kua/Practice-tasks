import os
import platform
print("Операційна система:", platform.system())
print("\nСписок файлів поточного каталогу:")
files = os.listdir(".")
for file in files:
    if os.path.isfile(file):
        print(file)
print("Список файлів з розширенням .txt:")
txt_files = [file for file in os.listdir(".")
             if os.path.isfile(file) and file.endswith(".txt")]
for file in txt_files:
    print(file)
