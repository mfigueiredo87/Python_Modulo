import tkinter as tk


#criando a janela
window = tk.Tk()
window.geometry("300x150")#largura x altura
window.title("Gestao de Frases")

#Adicionar um frame
frame = tk.Frame(window)
frame.pack(padx=10, pady=10, fill='x', expand=True)
#adicionando label
label = tk.Label(frame, text="Bem vindo")
label.pack(fill='x', expand=True)

#adicionar input text
frase_lab = tk.Label(frame, text="Frase")
frase_lab.pack(fill='x', expand=True)

frase_inp = tk.Entry(frame)
frase_inp.pack(fill='x', expand=True)

#funcao para alterar o texto do label
def click():
    label.config(text=frase_inp.get())

#adiconar butao
button = tk.Button(frame, text="Enviar", command=click)
button.pack()


window.mainloop()#execuar

