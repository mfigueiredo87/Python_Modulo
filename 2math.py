#quanto o nome do arquivo for igual ao nome do modulo
#gera a importacao circular. Atencao nisso.

import math

#acessar o PI
print(math.pi)
print(f"{math.pi:.2f}")

# acessar o numero de euler
print(math.e)

#arredondar numeros para cima e baixo
num = 10.4
print(math.ceil(num)) #arredontar excesso
print(math.floor(num)) #arredondar defeito

# calcular o fatorial
num2 = int(input("Digite um numero: "))
print(math.factorial(num2))

#potencia de numero
num3 = int(input("Digite o primeiro numero: "))
num4 = int(input("Digite o segundo numero: "))
print(math.pow(num3,num4))
#outra forma de potencia é:
#print(math.pow(2,4)) o resultado é 16

#raiz quadrada de um numero
print(math.sqrt(169))

#MDC
mdc = math.gcd(20,100)

#logaritmo
print(math.log(10))