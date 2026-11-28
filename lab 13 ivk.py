class APPLE:
    def __init__(self, sort, color, weight, diameter):
        self.sort = sort
        self.color = color
        self.weight = weight
        self.diameter = diameter

    def change_color(self, new_color):
        self.color = new_color

    def show_info(self):
        print("Сорт:", self.sort)
        print("Колір:", self.color)
        print("Маса:", self.weight, "г")
        print("Діаметр:", self.diameter, "см")
        print("------------------------")

apples = [
    APPLE("Голден", "жовтий", 150, 7),
    APPLE("Гренні Сміт", "зелений", 170, 8),
    APPLE("Фуджі", "червоний", 160, 7.5)
]
print("Інформація про яблука:")
for apple in apples:
    apple.show_info()

print("Зміна кольору першого яблука:")
apples[0].change_color("червоний")
apples[0].show_info()
