#modulo expressoes regulares ou regex
import re 

text = "Udemy é uma plataforma com muitos cursos"

#1 Indice inicial e final de palavras
#O r significa uma row string (string bruta)

match = re.search(r'muitos', text)
print(f"Indice inicial: {match.start()}")
print(f"Indice final: {match.end()}")

#buscando o indice que possui o ponto
site = 'https:udemy.com'
match = re.search(r'\.', site)
print(match)

#Buscar lista de caracteres dentro de uma frase
pattern = "[g-m]"
result = re.findall(pattern, text)
print(result)

# verificando o inicio de uma string
rule = r'A'
phrases = ['A casa esta suja', ' O dia esta lindo', 'Vamos passear']
for f in phrases:
    if re.match(rule,f):
        print(f"Corresponde: {f}")
    else:
        print(f"Nao corresponde {f}")

# verificando o final de uma string
rule_end = r'!$'
phrase2 = "O dia esta lindo!"
match = re.search(rule_end, phrase2)
if match:
    print("Sim, corresponde.")
else:
    print("Nao corresponde")
    
