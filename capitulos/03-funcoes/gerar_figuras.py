"""
Gera todas as figuras do Capítulo 3 (Funções e o Tkinter em ação).

Uso (na raiz do repositório, numa tela virtual, com o Tk de fontes modernas):
  LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/03-funcoes/gerar_figuras.py
Saída: pasta ./figuras/*.png

As janelas são capturas reais dos programas da pasta ./programas (rodados sem entrar no
mainloop, para que possamos "clicar" nos botões por código antes de fotografar); a captura usa
ferramentas/captura_tk.py e precisa de uma tela. Os diagramas são desenhados com Matplotlib.
"""
import runpy
import sys
import tkinter as tk
from pathlib import Path

import matplotlib.pyplot as plt
from PIL import Image, ImageDraw
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
PROG = AQUI / "programas"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(RAIZ / "ferramentas"))
from captura_tk import capturar  # noqa: E402

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
})
AZUL, LARANJA, VERDE, VERMELHO, ROXO, CINZA = (
    "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#7b4fc9", "#666666")


def rodar_programa(nome):
    """Executa programas/<nome> sem entrar no mainloop e devolve as variáveis do programa."""
    original = tk.Misc.mainloop
    tk.Misc.mainloop = lambda self, n=0: None
    try:
        return runpy.run_path(str(PROG / nome))
    finally:
        tk.Misc.mainloop = original


def aparar(caminho):
    """Torna transparente a margem que o gerenciador de janelas deixa em volta da captura
    (a região de cor uniforme ligada a cada canto, preta ou com o que havia atrás da janela)
    e corta a imagem rente à janela."""
    im = Image.open(caminho).convert("RGBA")
    for canto in [(0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)]:
        if im.getpixel(canto)[3] > 0:
            ImageDraw.floodfill(im, canto, (0, 0, 0, 0), thresh=8)
    im.crop(im.getchannel("A").getbbox()).save(caminho)


def capturar_aparado(janela, caminho, preparar=None):
    capturar(janela, caminho, preparar=preparar)
    aparar(caminho)


# ---------------------------------------------------------------- diagramas
def fig_anatomia():
    fig, ax = plt.subplots(figsize=(10, 4.6))
    ax.set_xlim(0, 10)
    ax.set_ylim(0, 6.4)
    ax.axis("off")
    linhas = ['def cubo(numero):',
              '    """Devolve o cubo de numero."""',
              '    resultado = numero ** 3',
              '    return resultado',
              '',
              'volume = cubo(5)']
    x0, y0, dy = 0.3, 4.6, 0.62
    textos = [ax.text(x0, y0 - dy * i, t, family="monospace", fontsize=13, va="center")
              for i, t in enumerate(linhas)]
    # largura de um caractere, em unidades do gráfico (fonte monoespaçada)
    fig.canvas.draw()
    caixa = textos[0].get_window_extent().transformed(ax.transData.inverted())
    cw = caixa.width / len(linhas[0])

    def x_de(coluna):
        return x0 + cw * coluna

    ax.add_patch(FancyBboxPatch((0.15, y0 - 3 * dy - 0.35), x_de(36) - 0.15, 3 * dy + 0.7,
                                boxstyle="round,pad=0.05", fc="#eef3fc", ec=AZUL, lw=1.2,
                                zorder=-1))
    ax.add_patch(FancyBboxPatch((0.15, y0 - 5 * dy - 0.25), x_de(17) - 0.15, 0.5,
                                boxstyle="round,pad=0.05", fc="#fdf1e7", ec=LARANJA, lw=1.2,
                                zorder=-1))

    def nota(xy, xytext, texto, cor, ha="left"):
        ax.annotate(texto, xy=xy, xytext=xytext, color=cor, fontsize=10.5, va="center",
                    ha=ha, arrowprops=dict(arrowstyle="->", color=cor, lw=1.1))

    # acima da primeira linha: cada parte do cabeçalho
    topo = y0 + 0.22
    nota((x_de(1.5), topo), (x_de(0), 6.05), "palavra-chave def", AZUL)
    nota((x_de(6), topo), (x_de(6) + 0.9, 5.65), "nome", AZUL)
    nota((x_de(12), topo), (x_de(12) + 0.3, 6.05), "parâmetro", AZUL)
    nota((x_de(16.5), topo), (x_de(16.5) + 1.1, 5.55), "dois-pontos: começa o corpo", AZUL)
    # à direita de cada linha do corpo
    xd = x_de(37)
    nota((x_de(34.5), y0 - dy), (xd, y0 - dy), "docstring: o que a função faz", CINZA)
    nota((x_de(27.5), y0 - 2 * dy), (xd, y0 - 2 * dy), "corpo indentado (4 espaços)", AZUL)
    nota((x_de(20.5), y0 - 3 * dy), (xd, y0 - 3 * dy), "return: devolve o valor", VERDE)
    nota((x_de(16.5), y0 - 5 * dy), (xd, y0 - 5 * dy), "chamada com o argumento 5", LARANJA)
    nota((x_de(3), y0 - 5 * dy - 0.25), (x_de(3) + 0.4, y0 - 5 * dy - 0.95),
         "volume recebe o valor devolvido (125)", LARANJA)
    fig.tight_layout()
    fig.savefig(FIG / "fig01_anatomia_funcao.png", dpi=160)
    plt.close(fig)
    print("figura: fig01_anatomia_funcao.png")


def fig_caminho_clique():
    fig, ax = plt.subplots(figsize=(10, 2.5))
    ax.set_xlim(-0.2, 9.4)
    ax.set_ylim(-0.35, 2.3)
    ax.axis("off")
    caixas = [(1.0, "você clica\nno botão", CINZA),
              (3.4, "mainloop percebe\no clique", AZUL),
              (5.8, "chama a função\nde command", VERDE),
              (8.2, "a função muda a\nvariável / a janela", LARANJA)]
    for x, texto, cor in caixas:
        ax.add_patch(FancyBboxPatch((x - 0.95, 1.0), 1.9, 1.1, boxstyle="round,pad=0.08",
                                    fc="white", ec=cor, lw=1.6))
        ax.text(x, 1.55, texto, ha="center", va="center", fontsize=10.5)
    for (x1, _, _), (x2, _, _) in zip(caixas, caixas[1:]):
        ax.add_patch(FancyArrowPatch((x1 + 1.05, 1.55), (x2 - 1.05, 1.55),
                                     arrowstyle="-|>", mutation_scale=14, color=CINZA))
    ax.add_patch(FancyArrowPatch((8.2, 0.9), (3.4, 0.9), connectionstyle="arc3,rad=-0.25",
                                 arrowstyle="-|>", mutation_scale=14, color=CINZA, ls="--"))
    ax.text(5.8, -0.2, "a função termina e o mainloop volta a esperar o próximo evento",
            ha="center", fontsize=10, color=CINZA)
    fig.tight_layout()
    fig.savefig(FIG / "fig03_caminho_do_clique.png", dpi=160)
    plt.close(fig)
    print("figura: fig03_caminho_do_clique.png")


# ---------------------------------------------------------------- janelas
def fig_botao_rotulo():
    g = rodar_programa("botao_rotulo.py")
    capturar_aparado(g["janela"], FIG / "fig02_botao_rotulo.png",
             preparar=lambda: [g["criar_rotulo"]() for _ in range(3)])


def fig_contador():
    g = rodar_programa("contador.py")
    capturar_aparado(g["janela"], FIG / "fig04_contador.png",
             preparar=lambda: [g["somar_um"]() for _ in range(7)])


def fig_jogo():
    g = rodar_programa("jogo_adivinhar_janela.py")
    capturar_aparado(g["janela"], FIG / "_jogo_inicio.png")

    g = rodar_programa("jogo_adivinhar_janela.py")
    g["verificar"].__globals__["numero_secreto"] = 7   # fixa o sorteio para a figura

    def palpite_errado():
        g["palpite"].set("4")
        g["verificar"]()

    capturar_aparado(g["janela"], FIG / "_jogo_palpite.png", preparar=palpite_errado)

    # as duas capturas lado a lado, numa figura só
    esq, dir_ = Image.open(FIG / "_jogo_inicio.png"), Image.open(FIG / "_jogo_palpite.png")
    junta = Image.new("RGBA", (esq.width + dir_.width + 30, max(esq.height, dir_.height)),
                      (0, 0, 0, 0))
    junta.paste(esq, (0, 0))
    junta.paste(dir_, (esq.width + 30, 0))
    junta.save(FIG / "fig05_jogo.png")
    for f in ("_jogo_inicio.png", "_jogo_palpite.png"):
        (FIG / f).unlink()
    print("figura: fig05_jogo.png")


if __name__ == "__main__":
    fig_anatomia()
    fig_caminho_clique()
    fig_botao_rotulo()
    fig_contador()
    fig_jogo()
