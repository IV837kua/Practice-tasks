import tkinter as tk
import string
def remove_punctuation():
    text = entry.get()
    result = ''.join(char for char in text if char not in string.punctuation)
    with open("string.txt", "w", encoding="utf-8") as file:
        file.write(result)
    result_label.config(text="Результат: " + result)
    status_label.config(text="Результат записано у файл string.txt")
window = tk.Tk()
window.title("Видалення розділових знаків")
window.geometry("500x300")
window.resizable(False, False)
frame = tk.Frame(window, padx=20, pady=20)
frame.pack(fill="both", expand=True)
label = tk.Label(
    frame,
    text="Введіть рядок символів:",
    font=("Arial", 12)
)
label.pack(pady=10)
entry = tk.Entry(frame, width=50, font=("Arial", 11))
entry.pack(pady=10)
button = tk.Button(
    frame,
    text="Видалити розділові знаки",
    command=remove_punctuation,
    font=("Arial", 11)
)
button.pack(pady=15)
result_label = tk.Label(
    frame,
    text="Результат:",
    font=("Arial", 11),
    wraplength=450
)
result_label.pack(pady=5)
status_label = tk.Label(
    frame,
    text="",
    font=("Arial", 9),
    fg="green"
)
status_label.pack(pady=5)
window.mainloop()