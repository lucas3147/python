"""
Separa os canais da imagem em RGB e mostra as imagens na escala de cinza e utilizando imagem vazias
"""

from bibliotecas import cv2, plt, sns, Button, np

src = "imagem.jpg"

image = cv2.imread(src)
imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
imagemVazia = np.zeros(imageRGB.shape[:2], dtype=np.uint8)

r,g,b = cv2.split(imageRGB)

plt.figure(figsize=(20,20))

# Composição Vermelha
plt.subplot(2,4,1)
plt.imshow(r, cmap = "gray")
plt.title("Canal Red em escala de cinza")

# Composição Verde
plt.subplot(2,4,2)
plt.imshow(g, cmap = "gray")
plt.title("Canal Green em escala de cinza")

# Composição Azul
plt.subplot(2,4,3)
plt.imshow(b, cmap = "gray")
plt.title("Canal Blue em escala de cinza")

# Composição Vermelha
plt.subplot(2,4,5)
plt.imshow(cv2.merge([r, imagemVazia, imagemVazia]))
plt.title("Imagem com apenas o canal Red")

# Composição Verde
plt.subplot(2,4,6)
plt.imshow(cv2.merge([imagemVazia, g, imagemVazia]))
plt.title("Image com apenas o canal Green")

# Composição Azul
plt.subplot(2,4,7)
plt.imshow(cv2.merge([imagemVazia, imagemVazia, b]))
plt.title("Image com apenas o canal Blue")

# RGB - Resultado
image_merge = cv2.merge([r,g,b])
plt.subplot(2,4,8)
plt.imshow(image_merge)
plt.title("Mesclando canais RGB")

plt.show()