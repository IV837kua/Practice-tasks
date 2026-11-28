import tkinter as tk
import matplotlib.pyplot as plt

root = tk.Tk()
root.title("Графік сили струму")
root.geometry("200x150")
root.configure(bg="plum")

def build_graph():
    voltage = []
    current = []

    with open("data.txt", "r") as file:
        for line in file:
            values = line.split()
            voltage.append(float(values[0]))
            current.append(float(values[1]))
    
    plt.figure("Залежність сили струму від напруги")
    plt.plot(voltage, current, marker="o", color="blue")
    plt.title("Залежність I від U")
    plt.xlabel("Напруга U (В)")
    plt.ylabel("Сила струму I (А)")
    plt.grid(True)
    plt.show()
button = tk.Button(
    root,
    text="Побудувати графік",
    command = build_graph
)
button.place(x=25, y=55, width=150, height=35)
root.mainloop()
