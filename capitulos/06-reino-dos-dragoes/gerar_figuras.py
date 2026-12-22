"""
Gera todas as figuras do Capítulo 6 (Laços com while: o jogo O Reino dos Dragões).

Uso (na raiz do repositório, numa tela virtual, com o Tk de fontes modernas):
  LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/06-reino-dos-dragoes/gerar_figuras.py
Saída: pasta ./figuras/*.png e, no terminal, os números citados no texto.

Os fluxogramas são desenhados com Matplotlib; a partida é uma execução real de
programas/reino_dos_dragoes.py (com as respostas do jogador fixas e sem as pausas);
as janelas são capturas reais de programas/reino_dos_dragoes_janela.py
(ferramentas/captura_tk.py, requer tela).
"""
import contextlib
import io
import random
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Polygon

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.path.insert(0, str(AQUI / "programas"))

import reino_dos_dragoes as jogo  # noqa: E402
from captura_tk import capturar  # noqa: E402
from reino_dos_dragoes_janela import criar_janela  # noqa: E402

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.3,
})
AZUL, LARANJA, VERDE, VERMELHO, ROXO, CINZA = (
    "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#7b4fc9", "#666666")


def salvar(fig, nome, ajustar=True):
    if ajustar:
        fig.tight_layout()
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    from PIL import Image
    Image.open(FIG / nome).convert("RGB").save(FIG / nome)
    print("ok:", nome)


def capturar_limpo(janela, caminho, **opcoes):
    """Captura a janela e pinta de branco os cantos pretos (transparentes) da moldura."""
    from PIL import Image, ImageDraw
    capturar(janela, caminho, **opcoes)
    img = Image.open(caminho).convert("RGB")
    w, h = img.size
    for canto in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if img.getpixel(canto) == (0, 0, 0):
            ImageDraw.floodfill(img, canto, (255, 255, 255), thresh=40)
    img.save(caminho)


# ---------------------------------------------------------------------------
# Peças dos fluxogramas
# ---------------------------------------------------------------------------
def novo_fluxograma(largura, altura, xlim, ylim):
    fig, ax = plt.subplots(figsize=(largura, altura))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def caixa(ax, x, y, texto, cor=AZUL, w=3.0, h=0.8, fonte=10, mono=False):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h,
                                boxstyle="round,pad=0.02,rounding_size=0.12",
                                fc=cor + "22", ec=cor, lw=1.6))
    ax.text(x, y, texto, ha="center", va="center", fontsize=fonte,
            family="monospace" if mono else None)


def losango(ax, x, y, texto, cor=LARANJA, w=3.2, h=1.1, fonte=10):
    ax.add_patch(Polygon([(x, y + h / 2), (x + w / 2, y), (x, y - h / 2), (x - w / 2, y)],
                         closed=True, fc=cor + "22", ec=cor, lw=1.6))
    ax.text(x, y, texto, ha="center", va="center", fontsize=fonte, family="monospace")


def caminho(ax, pontos, rotulo=None, pos_rotulo=None, cor="black"):
    """Linha poligonal com seta no último segmento."""
    xs, ys = zip(*pontos)
    ax.plot(xs[:-1], ys[:-1], color=cor, lw=1.3)
    ax.annotate("", xy=pontos[-1], xytext=pontos[-2],
                arrowprops=dict(arrowstyle="-|>", color=cor, lw=1.3, shrinkA=0, shrinkB=0))
    if rotulo:
        ax.text(*pos_rotulo, rotulo, fontsize=9.5, color=cor, ha="center", va="center",
                fontweight="bold")


# ---------------------------------------------------------------------------
# Figura 1: fluxograma do while (ilustrativo)
# ---------------------------------------------------------------------------
fig, ax = novo_fluxograma(7.5, 4.4, (-4.2, 6.2), (1.3, 6.6))
caixa(ax, 0, 6.0, "i = 0", mono=True, w=2.2)
losango(ax, 0, 4.4, "i < 5 ?")
caixa(ax, 0, 2.6, "print(i)\ni = i + 1", mono=True, w=2.6, h=1.0, cor=VERDE)
caixa(ax, 4.2, 4.4, 'print("fim do laço")', mono=True, w=3.6, cor=CINZA)
caminho(ax, [(0, 5.6), (0, 4.95)])
caminho(ax, [(0, 3.85), (0, 3.1)], "Verdadeiro", (0.9, 3.45), VERDE)
caminho(ax, [(-1.3, 2.6), (-2.7, 2.6), (-2.7, 4.4), (-1.6, 4.4)])
caminho(ax, [(1.6, 4.4), (2.4, 4.4)], "Falso", (2.0, 4.75), VERMELHO)
ax.text(-2.85, 3.5, "volta e testa\nde novo", fontsize=9, color=CINZA, ha="right", va="center")
ax.text(0, 1.6, "corpo do laço: repetido enquanto a condição for verdadeira",
        fontsize=9, color=VERDE, ha="center")
salvar(fig, "fig01_fluxograma_while.png")


# ---------------------------------------------------------------------------
# Figura 2: fluxograma do jogo (ilustrativo)
# ---------------------------------------------------------------------------
fig, ax = novo_fluxograma(9, 11, (-6.2, 6.9), (-0.4, 12.4))
caixa(ax, 0, 11.8, "mostrar_introducao()", mono=True, w=3.6)
caixa(ax, 0, 10.4, "texto = input(...)", mono=True, w=3.6)
losango(ax, 0, 8.9, "texto é 1 ou 2?", w=3.8, h=1.2)
caixa(ax, -4.4, 8.9, 'print("Responda\n1 ou 2.")', mono=True, w=2.8, h=1.0, cor=CINZA)
caixa(ax, 0, 7.3, "3 frases de suspense,\ncom time.sleep(PAUSA) entre elas", w=4.6, h=1.0)
caixa(ax, 0, 5.9, "amigavel = sortear_caverna()", mono=True, w=4.6)
losango(ax, 0, 4.4, "escolhida ==\namigavel?", w=3.8, h=1.4)
caixa(ax, 4.3, 4.4, "divide o tesouro", w=2.8, cor=VERDE)
caixa(ax, -4.3, 4.4, "devora você", w=2.8, cor=VERMELHO)
losango(ax, 0, 2.2, "jogar de\nnovo?", w=3.4, h=1.4)
caixa(ax, 0, 0.3, 'print("Até a próxima!")', mono=True, w=4.0, cor=CINZA)

caminho(ax, [(0, 11.4), (0, 10.8)])
caminho(ax, [(0, 10.0), (0, 9.5)])
caminho(ax, [(-1.9, 8.9), (-3.0, 8.9)], "não", (-2.45, 9.2), VERMELHO)
caminho(ax, [(-4.4, 9.4), (-4.4, 10.4), (-1.8, 10.4)])
caminho(ax, [(0, 8.3), (0, 7.8)], "sim", (0.4, 8.05), VERDE)
caminho(ax, [(0, 6.8), (0, 6.3)])
caminho(ax, [(0, 5.5), (0, 5.1)])
caminho(ax, [(1.9, 4.4), (2.9, 4.4)], "sim", (2.4, 4.7), VERDE)
caminho(ax, [(-1.9, 4.4), (-2.9, 4.4)], "não", (-2.4, 4.7), VERMELHO)
ax.plot([4.3, 4.3, 0], [4.0, 3.3, 3.3], color="black", lw=1.3)
ax.plot([-4.3, -4.3, 0], [4.0, 3.3, 3.3], color="black", lw=1.3)
caminho(ax, [(0, 3.3), (0, 2.9)])
caminho(ax, [(0, 1.5), (0, 0.7)], "não", (0.4, 1.1), VERMELHO)
caminho(ax, [(1.7, 2.2), (5.8, 2.2), (5.8, 11.8), (1.8, 11.8)], "sim", (2.3, 2.5), VERDE)
ax.text(-3.1, 9.85, "laço while\nda escolha", fontsize=9, color=CINZA, ha="center")
ax.text(6.05, 7.0, "laço while\nda partida", fontsize=9, color=CINZA, ha="left", rotation=90,
        va="center")
salvar(fig, "fig02_fluxograma_jogo.png")


# ---------------------------------------------------------------------------
# Figura 3: uma partida real no terminal
# ---------------------------------------------------------------------------
def jogar_gravando(respostas, semente):
    """Roda jogo.main() com respostas fixas e sem pausas; devolve o texto da tela."""
    random.seed(semente)
    fila = list(respostas)

    def falso_input(pergunta=""):
        resposta = fila.pop(0)
        print(pergunta + resposta)  # o terminal mostra o que o jogador digitou
        return resposta

    jogo.input = falso_input       # substitui o input() só dentro do módulo do jogo
    jogo.PAUSA = 0
    tela = io.StringIO()
    with contextlib.redirect_stdout(tela):
        jogo.main()
    del jogo.input
    return tela.getvalue()


RESPOSTAS = ["3", "1", "sim", "2", "não"]
# Procura uma semente em que a primeira partida é perdida e a segunda é ganha
def perde_e_depois_ganha(s):
    random.seed(s)
    return random.randint(1, 2) != 1 and random.randint(1, 2) == 2


semente = next(s for s in range(100) if perde_e_depois_ganha(s))
partida = jogar_gravando(RESPOSTAS, semente)
print(f"semente da partida: {semente}\n{partida}")

linhas = partida.rstrip("\n").split("\n")
fig = plt.figure(figsize=(9.2, 0.22 * len(linhas) + 0.5), facecolor="#1e1e1e")
ax = fig.add_axes([0, 0, 1, 1])
ax.set_facecolor("#1e1e1e")
ax.axis("off")
ax.set_xlim(0, 1)
ax.set_ylim(len(linhas) + 0.6, -0.8)
ax.text(0.02, -0.25, "$ python reino_dos_dragoes.py", family="monospace", fontsize=10,
        color="#9cdcfe", va="center")
fig.canvas.draw()
medida = ax.text(0, -5, "x" * 50, family="monospace", fontsize=10)
largura_char = medida.get_window_extent().width / 50 / fig.bbox.width
medida.remove()
for k, linha in enumerate(linhas, start=1):
    pergunta = next((p for p in ["(1 ou 2) ", "(sim ou não) "] if p in linha), None)
    if pergunta:
        corte = linha.index(pergunta) + len(pergunta)
        ax.text(0.02, k, linha[:corte], family="monospace", fontsize=10, color="#e0e0e0",
                va="center")
        ax.text(0.02 + corte * largura_char, k, linha[corte:], family="monospace", fontsize=10,
                color="#7fdc7f", va="center", fontweight="bold")
    else:
        cor = "#ff8c8c" if "Ele devora" in linha else "#ffd75e" if "tesouro com você!" in linha \
            else "#e0e0e0"
        ax.text(0.02, k, linha, family="monospace", fontsize=10, color=cor, va="center")
salvar(fig, "fig03_partida.png", ajustar=False)


# ---------------------------------------------------------------------------
# Figura 4: quantas partidas até a primeira vitória? (simulação)
# ---------------------------------------------------------------------------
def partidas_ate_vencer():
    """Joga (sempre na caverna 1) até vencer; devolve o número de partidas."""
    partidas = 0
    while True:
        partidas = partidas + 1
        if jogo.sortear_caverna() == 1:
            return partidas


random.seed(2026)
N = 10_000
amostra = [partidas_ate_vencer() for _ in range(N)]
media = sum(amostra) / N
maximo = max(amostra)
print(f"média de partidas até vencer: {media:.3f}; máximo: {maximo}")
print("frequência de 1, 2, 3 partidas:", [amostra.count(k) / N for k in (1, 2, 3)])

fig, ax = plt.subplots(figsize=(8, 4.2))
ks = np.arange(1, maximo + 1)
freq = np.array([amostra.count(k) for k in ks]) / N
ax.bar(ks, freq, color=AZUL, alpha=0.8, label=f"simulação ({N:,} jogadores)".replace(",", "."))
ax.plot(ks, 0.5 ** ks, "o--", color=LARANJA, label=r"$(1/2)^k$")
ax.set_yscale("log")
ax.set_xlabel("número de partidas até a primeira vitória, $k$")
ax.set_ylabel("fração dos jogadores")
ax.set_xticks(ks)
ax.legend()
salvar(fig, "fig04_partidas_ate_vencer.png")


# ---------------------------------------------------------------------------
# Figuras 5 e 6: o jogo com janela (capturas reais)
# ---------------------------------------------------------------------------
capturar_limpo(criar_janela(), FIG / "fig05_janela_inicio.png")

random.seed(semente)  # mesma sorte da partida de terminal: a caverna 1 devora
janela = criar_janela(pausa_ms=60)
botao1 = [w for w in janela.winfo_children() if w.winfo_class() == "Button"][0]
janela.after(100, botao1.invoke)
capturar_limpo(janela, FIG / "fig06_janela_desfecho.png", espera_ms=900)
