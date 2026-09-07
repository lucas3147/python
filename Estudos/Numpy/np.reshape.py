"""
O método `reshape()` do NumPy serve para **reorganizar a forma (shape) de um array**, sem alterar os dados. Ele permite mudar o número de dimensões e o tamanho de cada dimensão, desde que o número total de elementos continue o mesmo.

### Sintaxe
```python
numpy.reshape(a, newshape)
```

- **a**: array original.
- **newshape**: nova forma desejada (tupla de dimensões).  
  Pode ser, por exemplo, `(linhas, colunas)` ou até mais dimensões.  
  Se você usar `-1` em uma dimensão, o NumPy calcula automaticamente o tamanho necessário.


👉 Em resumo: `reshape()` é usado para **mudar a estrutura do array** sem alterar os valores. Isso é muito útil em manipulação de dados, machine learning e processamento de imagens, onde você precisa reorganizar os dados em diferentes formatos.
"""

### Exemplos
import numpy as np

# Array de 1 dimensão
arr = np.arange(6)
print(arr)
# Saída: [0 1 2 3 4 5]

# Transformando em matriz 2x3
arr2 = arr.reshape(2, 3)
print(arr2)
# Saída:
# [[0 1 2]
#  [3 4 5]]

# Usando -1 para calcular automaticamente
arr3 = arr.reshape(-1, 2)
print(arr3)
# Saída:
# [[0 1]
#  [2 3]
#  [4 5]]

# Transformando em 3 dimensões
arr4 = arr.reshape(2, 1, 3)
print(arr4)
# Saída:
# [[[0 1 2]]
#  [[3 4 5]]]