import numpy as np
import matplotlib.pyplot as plt

x = np.linspace(-5, 5, 1000)

y = 2.27 * np.exp(x) * np.cos(x)

plt.plot(x, y, color='purple', linestyle='-')

plt.xlabel('x')
plt.ylabel('y')

plt.title('y = 2.27 * e^x * cos(x)')

plt.grid(True)

plt.savefig('cosinus.png')

plt.show()