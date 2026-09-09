"""
No OpenCV (Python), o atributo `.shape` não é exatamente um **método**, mas sim uma **propriedade** dos arrays (matrizes) que representam imagens.  

Quando você carrega uma imagem com `cv2.imread()`, o resultado é um **array NumPy**. Esse array tem o atributo `.shape`, que retorna uma tupla descrevendo as dimensões da imagem.

### Estrutura do `.shape`
- Para **imagens coloridas (BGR)**:  
  ```python
  (altura, largura, canais)
  ```
  - **altura** → número de linhas (pixels na vertical)  
  - **largura** → número de colunas (pixels na horizontal)  
  - **canais** → número de canais de cor (3 para BGR, 4 se houver canal alfa)

- Para **imagens em escala de cinza**:  
  ```python
  (altura, largura)
  ```
  (não há a dimensão de canais)

👉 Em resumo:  
O `.shape` no OpenCV (via NumPy) é usado para **descobrir as dimensões da imagem** (altura, largura e número de canais). Isso é essencial para manipulação de imagens, recortes, redimensionamento e processamento em visão computacional.
"""

### Exemplos
import cv2

# Carregar imagem colorida
img_color = cv2.imread("../imagem.jpg")
print(img_color.shape)
# Saída: (480, 640, 3) → 480px de altura, 640px de largura, 3 canais (BGR)

# Carregar imagem em escala de cinza
img_gray = cv2.imread("../imagem.jpg", cv2.IMREAD_GRAYSCALE)
print(img_gray.shape)
# Saída: (480, 640) → 480px de altura, 640px de largura