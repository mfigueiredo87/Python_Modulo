import random 

# seleciona valor aleatorio de uma lista
list1 = [7, 6, 4, 3, 2, 1]
print(random.choice(list1))

#gera um numero aleatorio em um intervalo de valores
r1 = random.randint(5,80)
print(r1)

# seleciona caractere aleatorio de uma string
name= "Curso de Python"
r2 = random.choice(name)
print(r2)

#seleciona mais de um valor aleatorio
#random.sample(sequencia, tamanho)
print(random.sample(list1, 2))
print(random.sample(list1, 3))
s = "Ola Mundo"
print(random.sample(s, 2))

# programa de sorteio
done = False
while not done:
    print("O que voce deseja fazer?")
    print("1. Advinhar o numero")
    print("2. Sair")
    
    choice = input(">")
    if choice == "1":
        print("============Advinhe um numero de 1 a 10:============")
        number = int(input("Digite um numero de 1 a 10: \n"))
        result = random.randint(1, 10)
        if number == result:
            print("Parabens. Voce acertou!")
        else:
            print(f"Errou! Tente novamente. O numero sorteado foi: {result}")
    elif choice == "2":
        done = True
    else:
        print("Opcao invalida. Escolha a opcao 1 ou 2.")
        
        