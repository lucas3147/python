import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
import numpy as np

# Criando figura e eixo principal
fig, ax = plt.subplots()
plt.subplots_adjust(bottom=0.25)  # espaço para o slider

# Dados iniciais
x = np.linspace(0, 10, 100)
amplitude_inicial = 50
linha, = ax.plot(x, amplitude_inicial * np.sin(x))

# Criando eixo para o slider
ax_slider = plt.axes([0.25, 0.1, 0.65, 0.03])  # [esquerda, baixo, largura, altura]
slider = Slider(ax_slider, "Amplitude", 0, 100, valinit=amplitude_inicial)

# Função chamada quando o slider muda
def atualizar(val):
    amplitude = slider.val
    linha.set_ydata(amplitude * np.sin(x))
    fig.canvas.draw_idle()

# Associando função ao slider
slider.on_changed(atualizar)

plt.show()
