# A primeira janela (Seção 1.5): um rótulo com uma frase.
import tkinter as tk

janela = tk.Tk()                 # cria a janela vazia
janela.title("GUI")              # título da janela (opcional)

rotulo = tk.Label(janela, text="Meu primeiro programa de Python usando Tkinter!")
rotulo.pack()                    # coloca o rótulo na janela

janela.mainloop()                # mostra a janela até o usuário fechá-la
