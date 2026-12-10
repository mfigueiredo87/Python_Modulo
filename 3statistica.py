import statistics

# aplicando a media
print(statistics.mean([3,2,3,8,9]))

# calcular a mediana
print(statistics.median([1,2,4,8,9]))
print(statistics.median([1,2,3,7,8,9]))

#Moda é o valor que se repete
print(statistics.mode([2,5,3,2,8,3,9,4,2,5,6]))

#Desvio padrao
"""
Quanto mais proximo de 0 for o desvio padrao, significa
que os dados do conjuntos estao menos dispersos
"""
print(statistics.stdev([1, 1.5, 2, 2.5, 3, 3.5, 4, 4.5]))
