#Modulo hashlib para trabalhar com criptografia
import hashlib

#1. verificar os algoritmos disponiveis
print(hashlib.algorithms_available)

print("==="*5)
# 2 verificar algoritmos de acordo ao sistema operacional
print(hashlib.algorithms_guaranteed)

# 3  utilizando o SHA 256
algorithm = hashlib.sha256()
print(algorithm.digest())
message = "A melhor forma de prever o futuro é cria-lo".encode()
algorithm.update(message)
print(algorithm.hexdigest())#hexadecimal

# utilizando o md5
md5 = hashlib.md5()
md5.update(message)
print(md5.hexdigest())

