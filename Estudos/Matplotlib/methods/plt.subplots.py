"""
plt.subplots()
Cria uma figura inteira com múltiplos eixos de uma vez.

Retorna dois objetos: fig (a figura) e ax (os eixos).

Sintaxe: fig, ax = plt.subplots(nrows, ncols)

Aqui você recebe todos os eixos organizados em uma matriz (ax), e pode manipular cada um diretamente.

Exemplo:
"""
import matplotlib.pyplot as plt

fig, ax = plt.subplots(2, 2)  # cria 2x2 de eixos

ax[0,0].plot([1,2,3],[1,2,3])
ax[0,1].plot([1,2,3],[3,2,1])
ax[1,0].plot([1,2,3],[2,2,2])
ax[1,1].plot([1,2,3],[1,3,2])

plt.show()
