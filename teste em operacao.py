#Montando uma base de dados: Quantidade de peças vendidas ao longo de 7 dias

import pandas as pd

vendas = pd.Series([2, 4, 3, 4, 5, 2, 4])

print(vendas.mean())

print("Mediana: ", vendas.median())

tabela = vendas.value_counts().sort_index()
print(tabela)

print("Máximo:", vendas.max())

print("minimo:", vendas.min())

#amplitude
R = vendas.max() - vendas.min()
print("Amplitude:", R)

print("Variância: ", vendas.var())

#desvio padrão
print("Desvio Padrão: ", vendas.std())

#coeficiente de variação:
print("Coeficiente de variacao: " , vendas.std()/vendas.mean() * 100 )

# Medidas separatrizes:
# Quartis:

print("Quartis:",vendas.quantile([0.25, 0.50, 0.75]))

# Decis: divide os dados em 4 partes iguais de 25%:
print("Decis: ", vendas.quantidade([i/100 for i in range(1, 10)]))

#Centis
print("Decis: ", vendas.quantidade([i/100 for i in range(1, 100)]))


import matplotlib.pyplot as plt

plt.boxplot(vendas, patch_artist=True, boxprops=dict(facecolor='red'))
plt.show()