"""Integrador simbólico com janela (Capítulo 7).

Uso, no terminal, dentro da pasta programas/:

    python integrador.py

Digite uma função de x (por exemplo, x*exp(-x)) e clique em "Integrar". A integral
indefinida aparece escrita como fórmula. A fórmula é desenhada pelo Matplotlib (o seu
"mathtext"), que entende o LaTeX produzido por sympy.latex() sem precisar de uma
instalação de LaTeX no computador.

O arquivo tem duas partes: a LÓGICA (funções sem janela, que podem ser testadas
sozinhas) e a INTERFACE (a janela do Tkinter).
"""
from io import BytesIO
import tkinter as tk

import matplotlib
matplotlib.use("Agg")  # desenha em memória, sem abrir janelas do Matplotlib
import matplotlib.pyplot as plt
import sympy as sp
from PIL import Image, ImageTk

x = sp.Symbol("x")


# ---------------------------------------------------------------------------
# Lógica
# ---------------------------------------------------------------------------
def ler_funcao(texto):
    """Transforma o texto digitado numa expressão do SymPy (aceita ^ como potência).

    Levanta sp.SympifyError se o texto não for uma expressão válida.
    """
    return sp.sympify(texto.replace("^", "**"))


def integrar_texto(texto):
    """Devolve a equação  ∫ f(x) dx = F(x)  para a função f escrita em `texto`."""
    funcao = ler_funcao(texto)
    return sp.Eq(sp.Integral(funcao, x), sp.integrate(funcao, x))


def formula_em_imagem(expressao, tamanho=18):
    """Desenha a expressão como fórmula e devolve uma imagem PIL."""
    figura = plt.figure(figsize=(0.01, 0.01))
    figura.text(0, 0, f"${sp.latex(expressao)}$", fontsize=tamanho)
    memoria = BytesIO()
    figura.savefig(memoria, dpi=110, format="png", bbox_inches="tight",
                   pad_inches=0.08, facecolor="white")
    plt.close(figura)
    memoria.seek(0)
    return Image.open(memoria)


# ---------------------------------------------------------------------------
# Interface
# ---------------------------------------------------------------------------
def criar_janela():
    """Monta a janela do integrador e a devolve (sem chamar mainloop)."""
    janela = tk.Tk()
    janela.title("Integrador simbólico")

    tk.Label(janela, text="Função f(x):", font=("Arial", 13)).grid(
        row=0, column=0, padx=5, pady=5)
    entrada = tk.StringVar(value="x*exp(-x)")
    tk.Entry(janela, width=30, textvariable=entrada, font=("Arial", 13)).grid(
        row=0, column=1, padx=5, pady=5)

    mensagem = tk.StringVar(value="Digite f(x) e clique em Integrar")
    tk.Label(janela, textvariable=mensagem, font=("Arial", 12)).grid(
        row=1, column=0, columnspan=3, padx=5, pady=5)
    rotulo_formula = tk.Label(janela, bg="white")
    rotulo_formula.grid(row=2, column=0, columnspan=3, padx=5, pady=10)

    def integrar():
        try:
            equacao = integrar_texto(entrada.get())
        except sp.SympifyError:
            mensagem.set("Não entendi a função. Exemplo: x**2*sin(x)")
            return
        mensagem.set("Integral indefinida (some uma constante C):")
        imagem = ImageTk.PhotoImage(formula_em_imagem(equacao))
        rotulo_formula.configure(image=imagem)
        rotulo_formula.imagem = imagem  # guarda a imagem: sem isso o Python a apagaria

    tk.Button(janela, text="Integrar", command=integrar, font=("Arial", 12)).grid(
        row=0, column=2, padx=5, pady=5)
    janela.integrar = integrar  # para o gerar_figuras.py "clicar" no botão
    return janela


if __name__ == "__main__":
    criar_janela().mainloop()
