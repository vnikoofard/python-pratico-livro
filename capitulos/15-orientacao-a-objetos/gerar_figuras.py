"""
Gera todas as figuras do Capítulo 15 (Programação orientada a objetos).

Uso (da raiz do repositório, numa tela virtual):
  LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python \
      capitulos/15-orientacao-a-objetos/gerar_figuras.py
Saída: pasta ./figuras/*.png

As Figuras 15.1 e 15.2 são diagramas desenhados com Matplotlib; a 15.3 é uma simulação com as
classes de programas/uerj.py; a 15.4 é a captura real da janela de programas/conversor_classe.py
(ferramentas/captura_tk.py), por isso o script precisa de uma tela.
"""
import random
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.path.insert(0, str(AQUI / "programas"))
from captura_tk import capturar  # noqa: E402
from conversor_classe import Conversor  # noqa: E402
from uerj import Humano, Uerjiano, contar_dias_felizes  # noqa: E402

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.3,
})
AZUL, LARANJA, VERDE, CINZA = "#2a6fdb", "#e8833a", "#2e9e5b", "#666666"
MONO = "DejaVu Sans Mono"


def salvar(fig, nome):
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(FIG / nome).convert("RGB").save(FIG / nome)
    print("ok:", nome)


def caixa(ax, x, y, titulo, partes, cor, largura=3.2, linha=0.32):
    """Desenha uma caixa com um título e seções de texto; devolve (x, y, largura, altura).

    (x, y) é o canto superior esquerdo. `partes` é uma lista de listas de linhas.
    """
    n = 1 + sum(len(p) for p in partes)
    altura = linha * (n + 0.6 * len(partes)) + 0.25
    ax.add_patch(FancyBboxPatch((x, y - altura), largura, altura,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc="white", ec=cor, lw=1.8))
    ax.add_patch(FancyBboxPatch((x, y - linha - 0.2), largura, linha + 0.2,
                                boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=cor, ec=cor, lw=1.8))
    ax.text(x + largura / 2, y - linha / 2 - 0.1, titulo, ha="center", va="center",
            color="white", weight="bold", family=MONO)
    yy = y - linha - 0.2
    for p in partes:
        ax.plot([x, x + largura], [yy, yy], color=cor, lw=1)
        yy -= 0.15
        for texto in p:
            yy -= linha
            ax.text(x + 0.12, yy + linha / 2, texto, va="center", family=MONO, fontsize=9.5)
        yy -= 0.15
    return x, y, largura, altura


def seta(ax, a, b, texto="", cor=CINZA, estilo="-|>", tracejada=False):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=estilo, mutation_scale=16, color=cor, lw=1.4,
                                 linestyle="--" if tracejada else "-"))
    if texto:
        ax.text((a[0] + b[0]) / 2 + 0.08, (a[1] + b[1]) / 2, texto, color=cor, fontsize=9.5,
                ha="left", va="center", style="italic")


# ---------------------------------------------------------------------------
# Figura 15.1: uma classe e três objetos
# ---------------------------------------------------------------------------
def fig_classe_objetos():
    fig, ax = plt.subplots(figsize=(10, 6.2))
    ax.set_xlim(0, 12)
    ax.set_ylim(-0.4, 7.4)
    ax.set_axis_off()
    caixa(ax, 0.2, 6.4, "class Humano",
          [["nome", "naturalidade", "status", "idade"],
           ["dormir()", "acordar()", "descrever()", "aniversario()", "esta_feliz()",
            "__str__()"]], AZUL, largura=2.9)
    ax.text(1.65, -0.3, "a classe: a receita", ha="center", color=AZUL, weight="bold")
    objetos = [("sophia", 'nome = "Sophia"', 'naturalidade = "Resende"', 'status = "dormindo"',
                "idade = 0"),
               ("heitor", 'nome = "Heitor"', 'naturalidade = "Niterói"',
                'status = "acordado"', "idade = 0"),
               ("yasmin", 'nome = "Yasmin"', 'naturalidade = "Juiz de Fora"',
                'status = "acordado"', "idade = 2")]
    for k, (var, *attrs) in enumerate(objetos):
        y = 7.2 - 2.45 * k
        _, _, _, alt = caixa(ax, 6.3, y, var, [attrs], LARANJA, largura=4.2, linha=0.3)
        seta(ax, (3.2, 4.1), (6.25, y - alt / 2), "")
    ax.text(4.6, 5.0, "Humano(...)", color=CINZA, ha="center", family=MONO, fontsize=10)
    ax.text(8.4, -0.3, "os objetos: cada um com os seus valores", ha="center", color=LARANJA,
            weight="bold")
    salvar(fig, "fig01_classe_objetos.png")


# ---------------------------------------------------------------------------
# Figura 15.2: herança e composição
# ---------------------------------------------------------------------------
def fig_heranca():
    fig, ax = plt.subplots(figsize=(10, 6.4))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.set_axis_off()
    caixa(ax, 0.3, 7.8, "Humano",
          [["nome", "naturalidade", "status", "idade"],
           ["dormir()", "acordar()", "descrever()", "aniversario()", "esta_feliz()",
            "__str__()"]], AZUL, largura=3.0)
    _, _, _, alt_u = caixa(ax, 4.9, 4.2, "Uerjiano(Humano)",
                           [["(herda os de Humano)", "+ curso", "+ ano_ingresso",
                             "+ moradia"],
                            ["(herda os de Humano)", "+ periodo(ano_atual)",
                             "* esta_feliz()", "* __str__()"]], LARANJA, largura=3.6)
    caixa(ax, 9.7, 4.2, "Moradia", [["tipo"], ["descrever()"]], VERDE, largura=2.1)
    seta(ax, (5.6, 4.25), (3.4, 5.0), "")
    ax.text(4.55, 4.95, "é um\n(herança)", color=CINZA, fontsize=9.5, style="italic",
            ha="center")
    seta(ax, (8.55, 3.55), (9.65, 3.55), "", estilo="-|>")
    ax.text(9.1, 3.85, "tem uma", color=CINZA, fontsize=9.5, style="italic", ha="center")
    ax.text(6.0, 0.25, "+ novo na classe-filha      * substitui o da classe-mãe",
            ha="center", color=CINZA, family=MONO, fontsize=9.5)
    salvar(fig, "fig02_heranca.png")


# ---------------------------------------------------------------------------
# Figura 15.3: dias felizes num ano, Humano contra Uerjiano (simulação)
# ---------------------------------------------------------------------------
def fig_dias_felizes():
    random.seed(15)
    pessoa = Humano("Heitor", "Niterói")
    aluna = Uerjiano("Evellyn", "Resende", "química", 2018)
    anos = 2000
    h = [contar_dias_felizes(pessoa) for _ in range(anos)]
    u = [contar_dias_felizes(aluna) for _ in range(anos)]
    fig, ax = plt.subplots(figsize=(9, 3.8))
    bins = np.arange(0, 366, 5)
    ax.hist(h, bins=bins, color=AZUL, alpha=0.8, label="Humano (p = 0,9)")
    ax.hist(u, bins=bins, color=LARANJA, alpha=0.8, label="Uerjiano (p = 0,2)")
    ax.axvline(0.9 * 365, color=AZUL, ls="--", lw=1)
    ax.axvline(0.2 * 365, color=LARANJA, ls="--", lw=1)
    ax.set_xlabel("dias felizes em 365 dias")
    ax.set_ylabel(f"número de anos (de {anos})")
    ax.legend(loc="upper center")
    print(f"  médias: Humano {np.mean(h):.1f}, Uerjiano {np.mean(u):.1f}")
    salvar(fig, "fig03_dias_felizes.png")


# ---------------------------------------------------------------------------
# Figura 15.4: a janela do conversor escrito como classe
# ---------------------------------------------------------------------------
def fig_conversor():
    app = Conversor()

    def preparar():
        app.entrada.insert(0, "98,6")
        app.converter()

    capturar(app, FIG / "fig04_conversor_classe.png", preparar=preparar)


if __name__ == "__main__":
    fig_classe_objetos()
    fig_heranca()
    fig_dias_felizes()
    fig_conversor()
