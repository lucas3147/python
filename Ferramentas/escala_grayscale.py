"""
Carrega a mesma imagem na escala de cinza pelo botão "Escala de cinza"
"""
# %%
from bibliotecas import cv2, plt, sns, Button

plt.style.use("seaborn-v0_8")
sns.set_style("whitegrid", {"axes.grid" : False})

src = "imagem.jpg"

# Definindo imagem do gráfico
fig, ax = plt.subplots()
imagem = cv2.imread(src)
imagem = cv2.cvtColor(imagem, cv2.COLOR_BGR2RGB)
imgPainel = ax.imshow(imagem)
ax.set_title('Alterando cores')

# Criando botões
ax_button = plt.axes([0.8, 0.02, 0.15, 0.06]) #Área
botao = Button(ax_button, "Escala de Cinza") #descrição

# Função executada quando clicar
def click(event):
    global imgPainel
    imgPainel.remove()
    imagem_gray = cv2.imread(src, cv2.IMREAD_GRAYSCALE)
    imgPainel = ax.imshow(imagem_gray, cmap="gray")
    fig.canvas.draw_idle()

# Associando a função ao botão
botao.on_clicked(click)

plt.show()
# %%
