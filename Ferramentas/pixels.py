from bibliotecas import cv2, plt, sns, Button

plt.style.use("seaborn-v0_8")
sns.set_style("whitegrid", {"axes.grid" : False})

imagem = cv2.imread("imagem.jpg", cv2.IMREAD_COLOR_RGB)

plt.title('Minha primeira imagem com MatplotLib')
plt.imshow(imagem)
plt.axis("off") #Remove os eixos da imagem

#Determinando área
area_botao = plt.axes([0.8, 0.02, 0.15, 0.06])

# Criando o botão
botao = Button(area_botao, "Clique aqui")

# Função executada quando clicar
def clicar(event):
    print("Você clicou no botão!")

# Associando a função ao botão
botao.on_clicked(clicar)

plt.show()