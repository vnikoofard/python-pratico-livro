"""Mostra cada tecla apertada: o caractere e o nome da tecla (Capítulo 4).

Rode no terminal, nesta pasta:  python teclado.py
"""
import tkinter as tk

janela = tk.Tk()
janela.title("Teclado")
janela.geometry("300x260")

tk.Label(janela, text="Aperte algumas teclas").pack(pady=5)


def tecla_apertada(evento):
    """Cria um rótulo com o caractere (char) e o nome da tecla (keysym)."""
    tk.Label(janela, text=f"char = {evento.char!r}   keysym = {evento.keysym}").pack()


janela.bind("<Key>", tecla_apertada)

janela.mainloop()
