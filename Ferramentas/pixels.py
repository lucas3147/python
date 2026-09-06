# Manipulação de Imagens por pixels
# %%
from bibliotecas import cv2, plt, sns, Button

plt.style.use("seaborn-v0_8")
sns.set_style("whitegrid", {"axes.grid" : False})

src = "imagem.jpg"

# Definindo imagem do gráfico
fig, ax = plt.subplots()
imagem = cv2.imread(src, cv2.IMREAD_COLOR_RGB)
imgPainel = ax.imshow(imagem)
ax.set_title('Alterando cores')

# Criando botões
ax_button = plt.axes([0.8, -0.02, 0.15, 0.06]) #Área
botaoGray = Button(ax_button, "Escala de Cinza") #descrição

# Função executada quando clicar
def mudarCorParaCinza(event):
    global imgPainel
    imgPainel.remove()
    imagem_gray = cv2.imread(src, cv2.IMREAD_GRAYSCALE)
    imgPainel = ax.imshow(imagem_gray, cmap="gray")
    fig.canvas.draw_idle()

# Associando a função ao botão
botaoGray.on_clicked(mudarCorParaCinza)

plt.show()
# %%
