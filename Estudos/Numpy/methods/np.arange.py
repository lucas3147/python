"""
O método `np.arange()` do NumPy é usado para criar arrays numéricos com valores igualmente espaçados dentro de um intervalo. Ele funciona de forma semelhante ao `range()` do Python, mas retorna um **array NumPy** em vez de uma lista.

### Sintaxe
```python
numpy.arange([start, ]stop, [step], dtype=None)
```

### Parâmetros
- **start** (opcional): valor inicial (inclusivo). Se não for especificado, começa em 0.
- **stop**: valor final (exclusivo).
- **step** (opcional): incremento entre os valores. Padrão é 1.
- **dtype** (opcional): tipo de dados do array (ex.: `int`, `float`).

👉 Em resumo: `np.arange()` é ideal para gerar sequências numéricas personalizadas, especialmente quando você precisa de arrays para cálculos matemáticos ou manipulação de dados.
"""
### Exemplos
import numpy as np

# De 0 até 9
print(np.arange(10))
# Saída: array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

# De 2 até 9
print(np.arange(2, 10))
# Saída: array([2, 3, 4, 5, 6, 7, 8, 9])

# De 2 até 10, pulando de 2 em 2
print(np.arange(2, 10, 2))
# Saída: array([2, 4, 6, 8])

# Com valores decimais
print(np.arange(0, 1, 0.2))
# Saída: array([0. , 0.2, 0.4, 0.6, 0.8])