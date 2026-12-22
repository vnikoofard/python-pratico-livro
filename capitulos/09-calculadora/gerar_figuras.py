"""
Gera todas as figuras do Capítulo 9 (Aplicativo: uma calculadora com Tkinter).

Uso (na raiz do repositório, numa tela virtual, com o Tk de fontes modernas):
  LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/09-calculadora/gerar_figuras.py
Saída: pasta ./figuras/*.png

As Figuras 9.1, 9.2, 9.3 e 9.5 são capturas reais das janelas Tkinter (ferramentas/captura_tk.py),
por isso o script precisa de uma tela; os cliques são simulados com o método invoke() dos botões.
A Figura 9.4 desenha, com Matplotlib, a árvore que o módulo ast devolve para uma expressão.
"""
import ast
import sys
import tkinter as tk
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.path.insert(0, str(AQUI / "programas"))
from captura_tk import capturar  # noqa: E402
from calculadora import criar_janela  # noqa: E402

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
})
AZUL, LARANJA, CINZA = "#2a6fdb", "#e8833a", "#666666"


def lado_a_lado(caminhos, destino, espaco=30):
    """Junta várias capturas numa só imagem, alinhadas pelo topo, com fundo branco."""
    imgs = [Image.open(c).convert("RGB") for c in caminhos]
    largura = sum(i.width for i in imgs) + espaco * (len(imgs) - 1)
    tela = Image.new("RGB", (largura, max(i.height for i in imgs)), "white")
    x = 0
    for i in imgs:
        tela.paste(i, (x, 0))
        x += i.width + espaco
    tela.save(destino)
    for c in caminhos:
        Path(c).unlink()
    print("figura:", Path(destino).name)


def apertar(janela, teclas):
    """Simula cliques nos botões cujos textos estão em `teclas`, na ordem."""
    botoes = {w.cget("text"): w for w in janela.winfo_children() if isinstance(w, tk.Button)}
    for tecla in teclas:
        botoes[tecla].invoke()


def digitar(janela, texto):
    """Escreve `texto` no visor, como se o usuário digitasse no teclado."""
    entrada = next(w for w in janela.winfo_children() if isinstance(w, tk.Entry))
    entrada.insert("end", texto)


# ---------------------------------------------------------------------------
# Figura 9.1: a calculadora pronta, antes e depois do "="
# ---------------------------------------------------------------------------
def fig_calculadora():
    teclas = ["(", "2", "+", "3", ")", "×", "4", "÷", "8"]
    j = criar_janela()
    capturar(j, FIG / "_a.png", preparar=lambda: apertar(j, teclas))
    j = criar_janela()
    capturar(j, FIG / "_b.png", preparar=lambda: apertar(j, teclas + ["="]))
    lado_a_lado([FIG / "_a.png", FIG / "_b.png"], FIG / "fig01_calculadora.png")


# ---------------------------------------------------------------------------
# Figura 9.2: linhas, colunas e columnspan (mesmo código da Seção 9.2.1)
# ---------------------------------------------------------------------------
def fig_grade():
    janela = tk.Tk()
    janela.title("grid")
    for linha in range(3):
        for coluna in range(3):
            botao = tk.Button(janela, text=f"row={linha}\ncolumn={coluna}", width=10, height=2)
            botao.grid(row=linha, column=coluna, padx=1, pady=1)
    largo = tk.Button(janela, text="row=3, column=0, columnspan=2", height=2)
    largo.grid(row=3, column=0, columnspan=2, sticky="ew", padx=1, pady=1)
    capturar(janela, FIG / "fig02_grade.png")


# ---------------------------------------------------------------------------
# Figura 9.3: o erro do lambda dentro do laço (todos os botões escrevem "=")
# ---------------------------------------------------------------------------
def fig_erro_lambda():
    linhas = [["C", "(", ")", "/"], ["7", "8", "9", "*"], ["4", "5", "6", "-"],
              ["1", "2", "3", "+"], ["0", ".", "="]]
    janela = tk.Tk()
    janela.title("Calculadora (com erro)")
    visor = tk.StringVar()

    def clicar(tecla):
        visor.set(visor.get() + tecla)

    tk.Entry(janela, textvariable=visor, font=("Helvetica", 20), justify="right", bd=8, relief="flat",
             bg="#eeeeee").grid(row=0, column=0, columnspan=4, sticky="nsew", ipady=6)
    for l, linha in enumerate(linhas, start=1):
        c = 0
        for tecla in linha:
            largura = 2 if tecla == "0" else 1
            tk.Button(janela, text=tecla, command=lambda: clicar(tecla), width=4, height=2,
                      font=("Helvetica", 16)).grid(row=l, column=c, columnspan=largura,
                                                     sticky="nsew", padx=1, pady=1)
            c += largura
    capturar(janela, FIG / "fig03_erro_lambda.png", preparar=lambda: apertar(janela, "7+8"))


# ---------------------------------------------------------------------------
# Figura 9.4: a árvore sintática de 2 + 3 * (4 - 1)
# ---------------------------------------------------------------------------
def fig_arvore():
    texto = "2 + 3 * (4 - 1)"
    raiz = ast.parse(texto, mode="eval").body
    simbolo = {ast.Add: "+", ast.Sub: "-", ast.Mult: "*", ast.Div: "/"}

    def filhos(no):
        return [no.left, no.right] if isinstance(no, ast.BinOp) else []

    def rotulo(no):
        if isinstance(no, ast.BinOp):
            return f"BinOp\n{type(no.op).__name__} ({simbolo[type(no.op)]})"
        return f"Constant\n{no.value}"

    # posição x de cada folha da esquerda para a direita; nós internos no meio dos filhos
    pos, proxima = {}, [0]

    def posicionar(no, nivel):
        f = filhos(no)
        if not f:
            x = proxima[0]
            proxima[0] += 1
        else:
            xs = [posicionar(g, nivel + 1) for g in f]
            x = sum(xs) / len(xs)
        pos[id(no)] = (x, -nivel, no)
        return x

    posicionar(raiz, 0)
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    ax.axis("off")
    for x, y, no in pos.values():
        for g in filhos(no):
            gx, gy, _ = pos[id(g)]
            ax.plot([x, gx], [y, gy], color=CINZA, lw=1.4, zorder=1)
    for x, y, no in pos.values():
        cor = "#eef3fc" if isinstance(no, ast.BinOp) else "#fdf0e6"
        borda = AZUL if isinstance(no, ast.BinOp) else LARANJA
        ax.text(x, y, rotulo(no), ha="center", va="center", fontsize=11, family="monospace",
                bbox=dict(boxstyle="round,pad=0.45", fc=cor, ec=borda, lw=1.5), zorder=2)
    ax.set_xlim(-0.6, proxima[0] - 0.4)
    ax.set_ylim(-3.5, 0.5)
    ax.set_title(f'ast.parse("{texto}")', family="monospace", fontsize=12)
    fig.savefig(FIG / "fig04_arvore.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(FIG / "fig04_arvore.png").convert("RGB").save(FIG / "fig04_arvore.png")
    print("figura: fig04_arvore.png")


# ---------------------------------------------------------------------------
# Figura 9.5: a calculadora final diante de entradas inválidas
# ---------------------------------------------------------------------------
def fig_erros():
    j = criar_janela()
    capturar(j, FIG / "_a.png", preparar=lambda: apertar(j, ["1", "÷", "0", "="]))
    j = criar_janela()
    capturar(j, FIG / "_b.png",
             preparar=lambda: (digitar(j, "__import__('os')"), apertar(j, ["="])))
    lado_a_lado([FIG / "_a.png", FIG / "_b.png"], FIG / "fig05_erros.png")


if __name__ == "__main__":
    fig_calculadora()
    fig_grade()
    fig_erro_lambda()
    fig_arvore()
    fig_erros()
