#modulo collections
from collections import Counter, namedtuple, deque
from operator import itemgetter

#1 lista de frutas (contagens)
frutas = ["Banana", "Uva", "Melancia", "Manga", "Ananas",
          "Pera", "Banana", "Uva", "Limao", "Manga", "Pera"]

print(frutas)
print(Counter(frutas))

# 2 - tupla nomeada
game = namedtuple('game', ['name','price','note'])
g1 = game("Fifa 23", 90.50, 8.5)
g2 = game("Formula 1", 320, 10.1)
print(g1)
print(g2)

# ordenar dicionario 
students = {"Pedro": 23, "Ana": 32, "Manuel": 38}
a = sorted(students.items(), key = itemgetter(0))
print(a) 

# utilizando uma fila em ambas extremidades
deq = deque([20, 40, 60, 80])
deq.appendleft(10)
print(deq)
deq.append(90)
deq.popleft()
deq.pop
print(deq)