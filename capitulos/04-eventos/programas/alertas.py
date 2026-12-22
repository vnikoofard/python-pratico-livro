"""Caixas de alerta e de pergunta com tkinter.messagebox (Capítulo 4).

Rode no terminal, nesta pasta:  python alertas.py
"""
import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Caixas de alerta")
janela.geometry("320x120")

# Uma caixa de aviso: o programa para aqui até o usuário clicar em OK.
messagebox.showinfo("Mensagem de aviso", "Isso é só um aviso!", parent=janela)

# Uma pergunta: a resposta é o texto "yes" ou "no".
resposta = messagebox.askquestion("A pergunta", "Você já ama o Python?", parent=janela)

if resposta == "yes":
    tk.Label(janela, text="Sim, já me apaixonei por Python!").pack(pady=10)
else:
    tk.Label(janela, text="Não, é terrível!").pack(pady=10)


def fechar():
    """Pede confirmação antes de fechar a janela."""
    if messagebox.askokcancel("Sair", "Quer mesmo fechar o programa?", parent=janela):
        janela.destroy()


tk.Button(janela, text="Sair", command=fechar).pack()
janela.protocol("WM_DELETE_WINDOW", fechar)   # o X da barra de título também pergunta

janela.mainloop()
