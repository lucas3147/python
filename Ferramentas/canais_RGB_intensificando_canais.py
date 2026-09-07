"""
Intensifica os canais RGB da imagem com um slider
"""

from bibliotecas import cv2, plt, Slider, np

# Caminho da imagem
src = "imagem.jpg"

# Valores do slider para os canais red, green e blue
red, green, blue = 0, 0, 0

# Carregando imagem
image = cv2.imread(src)
imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
r, g, b = cv2.split(imageRGB)
r_mod, g_mod, b_mod = 0,0,0

# Figura e Eixo
fig, ax = plt.subplots()
imgPainel = ax.imshow(imageRGB)
plt.subplots_adjust(bottom=0.40)

# Sliders
ax_slider_r = plt.axes([0.25, 0.3, 0.65, 0.03])  
ax_slider_g = plt.axes([0.25, 0.2, 0.65, 0.03])  
ax_slider_b = plt.axes([0.25, 0.1, 0.65, 0.03])  


sliderRed = Slider(ax_slider_r, "Intensificar vermelho", 0, 100, valinit=red)
sliderGreen = Slider(ax_slider_g, "Intensificar Verde", 0, 100, valinit=green)
sliderBlue = Slider(ax_slider_b, "Intensificar Azul", 0, 100, valinit=blue)

def atualiza(val):
    redSlider = sliderRed.val
    greenSlider = sliderGreen.val
    blueSlider = sliderBlue.val

    r_mod = np.clip(r + redSlider, 0, 255).astype(np.uint8)
    g_mod = np.clip(g + greenSlider, 0, 255).astype(np.uint8)
    b_mod = np.clip(b + blueSlider, 0, 255).astype(np.uint8)

    imgPainel.set_data(cv2.merge([r_mod, g_mod, b_mod]))
    fig.canvas.draw_idle()

sliderRed.on_changed(atualiza)
sliderGreen.on_changed(atualiza)
sliderBlue.on_changed(atualiza)

plt.show()