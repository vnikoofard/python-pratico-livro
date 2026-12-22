"""
Gera todas as figuras do Capítulo 10 (Arquivos e pastas: organizando o computador).

Uso:  python gerar_figuras.py
Saída: pasta ./figuras/*.png

As Figuras 10.1, 10.2 e 10.3 são diagramas (ilustrativos). A Figura 10.4 roda o organizador de
programas/organizador.py numa pasta temporária (apagada no fim) e desenha a árvore de pastas
antes e depois. Nenhum arquivo fora da pasta temporária é tocado.
"""
import sys
import tempfile
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyArrowPatch, FancyBboxPatch
from PIL import Image

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(AQUI / "programas"))
from organizador import criar_pasta_de_testes, executar, planejar  # noqa: E402

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
})
AZUL, LARANJA, VERDE, VERMELHO, CINZA = "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#666666"


def salvar(fig, nome):
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(FIG / nome).convert("RGB").save(FIG / nome)
    print("figura:", nome)


# ---------------------------------------------------------------------------
# Figura 10.1: caminho absoluto e caminho relativo
# ---------------------------------------------------------------------------
def fig_caminhos():
    # (nível, nome, é pasta?)
    itens = [(0, "/", True), (1, "home", True), (2, "ana", True), (3, "Downloads", True),
             (3, "livro", True), (4, "capitulos", True), (5, "10-arquivos-e-pastas", True),
             (6, "programas", True), (6, "saidas", True), (7, "laboratorio", True),
             (8, "notas.txt", False)]
    fig, ax = plt.subplots(figsize=(10, 5.2))
    ax.axis("off")
    ax.set_xlim(0, 10)
    ax.set_ylim(-len(itens) + 0.3, 1)
    dx = 0.42
    for i, (nivel, nome, pasta) in enumerate(itens):
        x, y = 0.2 + nivel * dx, -i
        if nivel > 0:
            ax.plot([x - dx + 0.12, x - dx + 0.12, x - 0.05], [y + 0.55, y, y], color=CINZA, lw=1)
        destaque = nome == "10-arquivos-e-pastas"
        ax.text(x, y, nome + ("/" if pasta and nome != "/" else ""),
                va="center", family="monospace", fontsize=11,
                color=AZUL if pasta else "black", weight="bold" if destaque else "normal",
                bbox=dict(boxstyle="round,pad=0.25", fc="#eef3fc", ec=AZUL) if destaque else None)
    ax.annotate("pasta de trabalho\n(os.getcwd(), Path.cwd())", xy=(5.2, -6), xytext=(6.2, -4.4),
                color=AZUL, fontsize=10.5, ha="left",
                arrowprops=dict(arrowstyle="->", color=AZUL))
    ax.text(0.2, -11.3, "absoluto:  /home/ana/livro/capitulos/10-arquivos-e-pastas/saidas/laboratorio/notas.txt",
            family="monospace", fontsize=10, color=LARANJA)
    ax.text(0.2, -12.0, "relativo:  saidas/laboratorio/notas.txt   (a partir da pasta de trabalho)",
            family="monospace", fontsize=10, color=VERDE)
    ax.set_ylim(-12.4, 0.6)
    ax.set_xlim(0, 12)
    salvar(fig, "fig01_caminhos.png")


# ---------------------------------------------------------------------------
# Figura 10.2: copiar, mover e renomear
# ---------------------------------------------------------------------------
def caixa_pasta(ax, x, y, nome, arquivos, cor=CINZA):
    ax.add_patch(FancyBboxPatch((x, y), 2.2, 1.6, boxstyle="round,pad=0.05", fc="#f7f7f7", ec=cor, lw=1.4))
    ax.text(x + 0.1, y + 1.4, nome, family="monospace", fontsize=10, color=AZUL, va="center")
    for k, (arq, c) in enumerate(arquivos):
        ax.text(x + 0.3, y + 0.95 - 0.45 * k, arq, family="monospace", fontsize=10, va="center", color=c)


def fig_operacoes():
    fig, axs = plt.subplots(1, 3, figsize=(12, 3.6))
    titulos = ['shutil.copy("a.txt", "B")', 'shutil.move("a.txt", "B")', 'shutil.move("a.txt", "c.txt")']
    for ax, t in zip(axs, titulos):
        ax.axis("off")
        ax.set_xlim(-0.2, 5.3)
        ax.set_ylim(-1.4, 2)
        ax.set_title(t, family="monospace", fontsize=10.5)
    # copiar
    caixa_pasta(axs[0], 0, 0.1, "A/", [("a.txt", "black")])
    caixa_pasta(axs[0], 2.9, 0.1, "B/", [("a.txt", VERDE)])
    axs[0].text(2.6, -0.9, "o original fica; aparece uma cópia", ha="center", fontsize=10, color=CINZA)
    # mover
    caixa_pasta(axs[1], 0, 0.1, "A/", [("a.txt", "#bbbbbb")])
    axs[1].plot([0.25, 1.05], [1.05, 1.05], color=VERMELHO, lw=1.5)
    caixa_pasta(axs[1], 2.9, 0.1, "B/", [("a.txt", VERDE)])
    axs[1].text(2.6, -0.9, "o arquivo sai de A e vai para B", ha="center", fontsize=10, color=CINZA)
    # renomear
    caixa_pasta(axs[2], 1.5, 0.1, "A/", [("a.txt", "#bbbbbb"), ("c.txt", VERDE)])
    axs[2].plot([1.75, 2.55], [1.05, 1.05], color=VERMELHO, lw=1.5)
    axs[2].text(2.6, -0.9, "mesma pasta, outro nome:\nmover é renomear", ha="center", fontsize=10, color=CINZA)
    for ax in axs[:2]:
        ax.add_patch(FancyArrowPatch((2.25, 0.9), (2.85, 0.9), arrowstyle="-|>", mutation_scale=15,
                                     color=LARANJA, lw=1.8))
    fig.tight_layout()
    salvar(fig, "fig02_operacoes.png")


# ---------------------------------------------------------------------------
# Figura 10.3: operações com conjuntos
# ---------------------------------------------------------------------------
def fig_conjuntos():
    fig, ax = plt.subplots(figsize=(7.5, 3.8))
    ax.axis("off")
    ax.set_aspect("equal")
    ax.add_patch(Circle((-0.75, 0), 1.35, fc=AZUL, alpha=0.18, ec=AZUL, lw=1.5))
    ax.add_patch(Circle((0.75, 0), 1.35, fc=LARANJA, alpha=0.18, ec=LARANJA, lw=1.5))
    ax.text(-1.45, 0, '".pdf"', ha="center", va="center", family="monospace", fontsize=12)
    ax.text(0, 0, '".jpg"', ha="center", va="center", family="monospace", fontsize=12)
    ax.text(1.45, 0, '".png"', ha="center", va="center", family="monospace", fontsize=12)
    ax.text(-1.2, 1.6, "a", color=AZUL, fontsize=14, ha="center", family="monospace")
    ax.text(1.2, 1.6, "b", color=LARANJA, fontsize=14, ha="center", family="monospace")
    linhas = ['a & b  ->  {".jpg"}                  (interseção)',
              'a | b  ->  {".pdf", ".jpg", ".png"}  (união)',
              'a - b  ->  {".pdf"}                  (diferença)']
    for k, linha in enumerate(linhas):
        ax.text(2.6, 0.6 - 0.6 * k, linha, family="monospace", fontsize=10.5, va="center")
    ax.set_xlim(-2.3, 9.5)
    ax.set_ylim(-1.6, 1.9)
    salvar(fig, "fig03_conjuntos.png")


# ---------------------------------------------------------------------------
# Figura 10.4: a pasta de testes antes e depois do organizador
# ---------------------------------------------------------------------------
def arvore(pasta, nome):
    """Linhas no estilo do comando tree: pastas primeiro, depois arquivos, em ordem alfabética."""
    linhas = [nome + "/"]

    def descer(p, prefixo):
        itens = sorted(p.iterdir(), key=lambda q: (q.is_file(), q.name.lower()))
        for k, q in enumerate(itens):
            ultimo = k == len(itens) - 1
            linhas.append(prefixo + ("└── " if ultimo else "├── ") + q.name + ("/" if q.is_dir() else ""))
            if q.is_dir():
                descer(q, prefixo + ("    " if ultimo else "│   "))

    descer(pasta, "")
    return linhas


def fig_organizador():
    with tempfile.TemporaryDirectory() as tmp:
        lab = criar_pasta_de_testes(Path(tmp) / "laboratorio")
        antes = arvore(lab, "laboratorio")
        executar(planejar(lab), simular=False)
        depois = arvore(lab, "laboratorio")
    n = max(len(antes), len(depois))
    fig, axs = plt.subplots(1, 2, figsize=(10, 0.27 * n + 0.9))
    for ax, linhas, titulo in zip(axs, [antes, depois], ["antes", "depois"]):
        ax.axis("off")
        ax.set_xlim(0, 1)
        ax.set_ylim(-n, 0.5)
        ax.set_title(titulo, fontsize=12)
        for k, linha in enumerate(linhas):
            cor = AZUL if linha.endswith("/") else "black"
            ax.text(0.05, -k, linha, family="DejaVu Sans Mono", fontsize=10.5, va="center", color=cor)
    salvar(fig, "fig04_organizador.png")


if __name__ == "__main__":
    fig_caminhos()
    fig_operacoes()
    fig_conjuntos()
    fig_organizador()
