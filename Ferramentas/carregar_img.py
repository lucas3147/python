"""
Mostra a imagem no MatplotLib
"""
from bibliotecas import cv2, plt, sns
import os

plt.style.use("seaborn-v0_8")
sns.set_style("whitegrid", {"axes.grid" : False})

imagem = cv2.imread("imagem.jpg", cv2.IMREAD_COLOR_RGB)

plt.title('Minha primeira imagem com MatplotLib')
plt.imshow(imagem)
plt.axis("off") #Remove os eixos da imagem
# plt.axes()
plt.show()