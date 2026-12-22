"""Um contador de cliques com IntVar (Capítulo 3).

Rode no terminal, nesta pasta:  python contador.py
"""
import tkinter as tk

janela = tk.Tk()
janela.title("Contador")

contagem = tk.IntVar(value=0)

def somar_um():
    """Soma 1 à contagem; o rótulo ligado a ela se atualiza sozinho."""
    contagem.set(contagem.get() + 1)

tk.Label(janela, textvariable=contagem, font=("Helvetica", 28)).pack(padx=90, pady=5)
tk.Button(janela, text="Somar 1", command=somar_um).pack(fill="x", padx=20, pady=(0, 10))

janela.mainloop()
