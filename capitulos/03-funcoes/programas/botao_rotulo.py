"""Um botão que chama uma função: cada clique cria um novo rótulo (Capítulo 3).

Rode no terminal, nesta pasta:  python botao_rotulo.py
"""
import tkinter as tk

janela = tk.Tk()
janela.title("Botão em ação")


def criar_rotulo():
    """Cria um rótulo novo embaixo dos que já existem."""
    tk.Label(janela, text="A FAT é linda!").pack()


tk.Button(janela, text="Clique aqui!", command=criar_rotulo).pack(padx=80, pady=5)

janela.mainloop()
