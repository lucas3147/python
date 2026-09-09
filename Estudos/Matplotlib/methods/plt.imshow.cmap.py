import matplotlib.pyplot as plt
import numpy as np

# Criando uma matriz com valores de 0 a 9
data = np.arange(100).reshape(10,10)

plt.subplot(1,3,1)
plt.imshow(data, cmap="gray")
plt.title("Gray")

plt.subplot(1,3,2)
plt.imshow(data, cmap="viridis")
plt.title("Viridis")

plt.subplot(1,3,3)
plt.imshow(data, cmap="hot")
plt.title("Hot")

plt.show()
