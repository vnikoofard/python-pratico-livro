"""Uma função diferente para cada botão do mouse (Capítulo 4).

Rode no terminal, nesta pasta:  python cliques.py
"""
import tkinter as tk

janela = tk.Tk()
janela.title("Cliques do mouse")
janela.geometry("320x220")

tk.Label(janela, text="Clique em qualquer lugar da janela").pack(pady=5)


def clique_esquerdo(evento):
    tk.Label(janela, text=f"Clique esquerdo em x={evento.x}, y={evento.y}").pack()


def clique_do_meio(evento):
    tk.Label(janela, text=f"Clique do meio em x={evento.x}, y={evento.y}").pack()


def clique_direito(evento):
    tk.Label(janela, text=f"Clique direito em x={evento.x}, y={evento.y}").pack()


janela.bind("<Button-1>", clique_esquerdo)
janela.bind("<Button-2>", clique_do_meio)
janela.bind("<Button-3>", clique_direito)

janela.mainloop()
