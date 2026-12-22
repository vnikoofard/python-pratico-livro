"""
Gera todas as figuras do Capítulo 16 (O Jogo da Vida: autômatos celulares).

Uso:  python gerar_figuras.py
Saída: pasta ./figuras/*.png e, no terminal, os números citados no texto.

Todas as figuras vêm de simulações com programas/jogo_da_vida.py; a Figura 16.1 é um
diagrama das regras. A Figura 16.2 mede tempos de execução: os números mudam de um
computador para outro (a razão entre eles muda bem menos).
"""
import sys
import time
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image
from scipy.signal import convolve2d

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(AQUI / "programas"))
from jogo_da_vida import (JogoDaVida, contar_vizinhos, contar_vizinhos_laco,  # noqa: E402
                          padrao_de_texto, PADROES)

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.3,
})
AZUL, LARANJA, VERDE, VERMELHO, CINZA = "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#666666"
NUCLEO = np.array([[1, 1, 1], [1, 0, 1], [1, 1, 1]])


def br(x, casas=1):
    return f"{x:.{casas}f}".replace(".", ",")


def salvar(fig, nome):
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(FIG / nome).convert("RGB").save(FIG / nome)
    print("ok:", nome)


def desenhar(ax, grade, titulo="", linhas=True):
    """Mostra uma grade de 0 e 1 (preto = viva), com as linhas das células."""
    ax.imshow(grade, cmap="binary", vmin=0, vmax=1.25 if linhas else 1)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    if linhas:
        n, m = grade.shape
        for k in range(n + 1):
            ax.axhline(k - 0.5, color="#bbbbbb", lw=0.6)
        for k in range(m + 1):
            ax.axvline(k - 0.5, color="#bbbbbb", lw=0.6)
    for lado in ax.spines.values():
        lado.set_visible(True)
        lado.set_color(CINZA)
    ax.set_title(titulo, fontsize=10)


# ---------------------------------------------------------------------------
# Figura 16.1: a vizinhança e as regras
# ---------------------------------------------------------------------------
def fig_regras():
    casos = [
        ("vizinhança: 8 células", None, None),
        ("morta, 3 vizinhas", [[1, 0, 0], [0, 0, 1], [0, 1, 0]], "nasce"),
        ("viva, 2 vizinhas", [[0, 1, 0], [0, 1, 0], [0, 0, 1]], "sobrevive"),
        ("viva, 1 vizinha", [[0, 0, 0], [1, 1, 0], [0, 0, 0]], "morre (solidão)"),
        ("viva, 4 vizinhas", [[1, 0, 1], [0, 1, 0], [1, 0, 1]], "morre (superpopulação)"),
    ]
    fig, eixos = plt.subplots(1, 5, figsize=(12, 3.0))
    for ax, (titulo, g, resultado) in zip(eixos, casos):
        if g is None:
            viz = np.full((3, 3), 0.45)
            viz[1, 1] = 0
            ax.imshow(viz, cmap="Blues", vmin=0, vmax=1)
            ax.set_xticks([])
            ax.set_yticks([])
            ax.grid(False)
            for k in range(4):
                ax.axhline(k - 0.5, color="#bbbbbb", lw=0.6)
                ax.axvline(k - 0.5, color="#bbbbbb", lw=0.6)
            ax.set_title(titulo, fontsize=10)
            ax.text(1, 1, "célula", ha="center", va="center", fontsize=9)
        else:
            desenhar(ax, np.array(g), titulo)
            vizinhas = int(np.sum(g) - g[1][1])
            assert vizinhas == int(titulo.split(",")[1].split()[0])
            viva = resultado in ("nasce", "sobrevive")
            ax.set_xlabel("→ " + resultado, color=VERDE if viva else VERMELHO, fontsize=10)
        ax.add_patch(plt.Rectangle((0.5, 0.5), 1, 1, fill=False, ec=LARANJA, lw=2.5))
    fig.tight_layout()
    salvar(fig, "fig01_regras.png")


# ---------------------------------------------------------------------------
# Figura 16.3: bloco, piscador e planador ao longo de 5 gerações
# ---------------------------------------------------------------------------
def fig_padroes():
    casos = [("bloco", 6, (2, 2)), ("piscador", 5, (2, 1)), ("planador", 7, (1, 1))]
    fig, eixos = plt.subplots(3, 5, figsize=(10, 6.4))
    for linha, (nome, n, (i, j)) in zip(eixos, casos):
        jogo = JogoDaVida(n, n)
        jogo.adicionar(nome, i, j)
        for ax in linha:
            desenhar(ax, jogo.grade, f"geração {jogo.geracao}")
            jogo.passo()
        linha[0].set_ylabel(nome, fontsize=12)
    fig.tight_layout()
    salvar(fig, "fig03_padroes.png")


# ---------------------------------------------------------------------------
# Figura 16.6: o planador com bordas fixas e com bordas periódicas
# ---------------------------------------------------------------------------
def fig_bordas():
    geracoes = [0, 8, 16, 20, 24, 32]
    fig, eixos = plt.subplots(2, len(geracoes), figsize=(12, 4.4))
    for linha, periodica, rotulo in zip(eixos, (False, True), ("bordas fixas", "periódicas")):
        jogo = JogoDaVida(8, 8, periodica=periodica)
        jogo.adicionar("planador", 0, 0)
        for ax, g in zip(linha, geracoes):
            jogo.avancar(g - jogo.geracao)
            desenhar(ax, jogo.grade, f"geração {g}")
        linha[0].set_ylabel(rotulo, fontsize=12)
        print(f"  planador, {rotulo}: população final {jogo.populacao()}")
    fig.tight_layout()
    salvar(fig, "fig06_bordas.png")


# ---------------------------------------------------------------------------
# Figura 16.4: a arma de planadores de Gosper
# ---------------------------------------------------------------------------
def fig_gosper():
    geracoes = [0, 60, 120]
    fig, eixos = plt.subplots(1, 3, figsize=(12, 3.9))
    jogo = JogoDaVida(40, 60)
    jogo.adicionar("gosper", 1, 1)
    for ax, g in zip(eixos, geracoes):
        jogo.avancar(g - jogo.geracao)
        desenhar(ax, jogo.grade, f"geração {g}, população {jogo.populacao()}", linhas=False)
    fig.tight_layout()
    salvar(fig, "fig04_gosper.png")


# ---------------------------------------------------------------------------
# Figura 16.5: população ao longo do tempo (arma de Gosper e sopa aleatória)
# ---------------------------------------------------------------------------
def fig_populacao():
    arma = JogoDaVida(120, 150)
    arma.adicionar("gosper", 1, 1)
    pop_arma = []
    for _ in range(301):
        pop_arma.append(arma.populacao())
        arma.passo()
    sopa = JogoDaVida(100, 100, periodica=True)
    sopa.grade = np.random.default_rng(2026).integers(0, 2, size=(100, 100))
    pop_sopa = []
    for _ in range(2001):
        pop_sopa.append(sopa.populacao())
        sopa.passo()
    parada = next(t for t in range(len(pop_sopa) - 30)
                  if len(set(pop_sopa[t:])) <= 2)
    print(f"  arma: população {pop_arma[0]} -> {pop_arma[300]} em 300 gerações")
    print(f"  sopa: {pop_sopa[0]} -> {pop_sopa[-1]}; população constante (ou alternando) "
          f"a partir da geração {parada}")
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.8))
    a1.plot(pop_arma, color=AZUL)
    a1.set_xlabel("geração")
    a1.set_ylabel("células vivas")
    a1.set_title("arma de planadores de Gosper (120 × 150)", fontsize=11)
    a2.plot(pop_sopa, color=LARANJA)
    a2.set_yscale("log")
    a2.set_xlabel("geração")
    a2.set_ylabel("células vivas")
    a2.set_title("sopa aleatória (100 × 100, bordas periódicas)", fontsize=11)
    fig.tight_layout()
    salvar(fig, "fig05_populacao.png")


# ---------------------------------------------------------------------------
# Figura 16.2: tempo para contar os vizinhos, laço contra fatias e convolução
# ---------------------------------------------------------------------------
def cronometrar(funcao, grade, repeticoes):
    inicio = time.perf_counter()
    for _ in range(repeticoes):
        funcao(grade)
    return (time.perf_counter() - inicio) / repeticoes


def fig_tempos():
    rng = np.random.default_rng(0)
    tamanhos = [16, 32, 64, 128, 256, 512, 1024]
    t_laco, t_fatias, t_conv = [], [], []
    for n in tamanhos:
        grade = rng.integers(0, 2, size=(n, n))
        if n <= 256:
            t_laco.append(cronometrar(contar_vizinhos_laco, grade, 1))
        t_fatias.append(cronometrar(contar_vizinhos, grade, 30))
        t_conv.append(cronometrar(lambda g: convolve2d(g, NUCLEO, mode="same"), grade, 30))
        print(f"  n = {n:5d}: laço "
              + (f"{t_laco[-1] * 1e3:9.2f} ms" if n <= 256 else "        -   ")
              + f"   fatias {t_fatias[-1] * 1e3:7.3f} ms   convolução {t_conv[-1] * 1e3:7.3f} ms")
    fig, ax = plt.subplots(figsize=(8, 4.4))
    ax.loglog(tamanhos[:len(t_laco)], t_laco, "o-", color=VERMELHO, label="laço (contar_vizinhos_laco)")
    ax.loglog(tamanhos, t_fatias, "s-", color=AZUL, label="fatias deslocadas (contar_vizinhos)")
    ax.loglog(tamanhos, t_conv, "^-", color=VERDE, label="convolução (convolve2d)")
    ax.set_xlabel("lado do tabuleiro, n (o tabuleiro tem n × n células)")
    ax.set_ylabel("tempo por geração (s)")
    ax.set_xticks(tamanhos, [str(n) for n in tamanhos])
    ax.minorticks_off()
    ax.legend()
    fig.tight_layout()
    salvar(fig, "fig02_tempos.png")


if __name__ == "__main__":
    fig_regras()
    fig_tempos()
    fig_padroes()
    fig_gosper()
    fig_populacao()
    fig_bordas()
