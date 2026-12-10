#importar
import os

#consultar funcionalidades do modulos os
#1. Retornar a pasta actual
print("Pasta actual:", os.getcwd())

#2. Listar arquivos e pastas
print("Listar arquivos e pastas:", os.listdir())

#3. Verificar a versao do sistema operacional
os.system('ver')

#4. comando que traz as configuracoes da maquina
os.system('systeminfo')

# 5. Limpar a tela do terminal
os.system('cls')

# 6. Para desligar o computador
#os.system('shutdown /s')
#os.system('shutdown /s /t 0') #desliga o computador imediatamente
#para cancelar o desligamento do pc
#os.system('shutdown /a')

#funcoes experimentais para desligar o pc
#desligar o pc em 1 hora
def turn_off_one_hour():
    os.system('shutdown /s /t 3600')
    
#desligar o pc em 30 minutos
def turn_off_half_hour():
    os.system('shutdown /s /t 1800')
    
#cancelar o desligamento do pc
def cancel_shutdown():
    os.system('shutdown /a')

#turn_off_half_hour()

cancel_shutdown()

