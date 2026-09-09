"""
Carrega a imagem
"""
import cv2

imagem = cv2.imread("../imagem.jpg", cv2.IMREAD_COLOR_RGB)

if imagem is None:
    print('Não foi possível carregar a imagem!')
else:
    # Mostrar resultado
    cv2.imshow("Carregar imagem", imagem)
    cv2.waitKey(0)
    cv2.destroyAllWindows()