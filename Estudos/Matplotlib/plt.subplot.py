"""
plt.subplot()

Cria um único eixo dentro de uma grade de subplots.

Sintaxe: plt.subplot(nrows, ncols, index)

nrows: número de linhas da grade.

ncols: número de colunas da grade.

index: posição do subplot (começa em 1).

Aqui você cria cada eixo manualmente, um por vez.
"""

import matplotlib.pyplot as plt

plt.subplot(2, 2, 1)  # 2x2 grade, posição 1
plt.plot([1,2,3],[1,2,3])

plt.subplot(2, 2, 2)  # posição 2
plt.plot([1,2,3],[3,2,1])

plt.subplot(2, 2, 3)  # posição 3
plt.plot([1,2,3],[3,2,1])

plt.show()
