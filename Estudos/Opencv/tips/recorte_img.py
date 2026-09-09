"""
Para recortar imagens com **OpenCV** em Python, você basicamente trabalha com arrays NumPy, já que o OpenCV carrega a imagem como uma matriz. 
O recorte é feito por **fatiamento** (slicing) das linhas e colunas.
"""
import cv2

# Carregar a imagem
img = cv2.imread("../imagem.jpg")

if img is None:
    print("Erro: não foi possível carregar a imagem.")
else:
    # Definir coordenadas de recorte
    # Sintaxe: img[y_inicial:y_final, x_inicial:x_final]
    recorte = img[50:200, 100:300]

    # Mostrar resultado
    cv2.imshow("Recorte", recorte)
    cv2.waitKey(0)
    cv2.destroyAllWindows()