from math_operations import dividir, multiplicar, subtract
from string_utils import capitalize, reverse_string, upper
#programa principal
#importando os modulos

import math_operations
import string_utils


print(math_operations.sum(5, 3))
print(subtract(22, 6))
print(dividir(9, 3))
print(multiplicar(5, 3))

print("Importando operacoes de strings: \n")
print(string_utils.capitalize("hello world"))
print(string_utils.reverse_string("Gosto de programar"))
print(string_utils.count("Manuel"))
print(string_utils.upper("meu mundo é no ceu."))
