"""
Gera todas as figuras do Capítulo 2 (Decisões e repetições: o jogo de adivinhar um número).

Uso:  python gerar_figuras.py
Saída: pasta ./figuras/*.png e, no terminal, os números citados no texto.

As Figuras 2.1 e 2.4 são fluxogramas; a 2.2 ilustra a função range; as Figuras 2.3 e 2.5 vêm de
simulações com o módulo random (sementes fixas, para que os números se repitam).
"""
import random
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Polygon

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.3,
})
AZUL, LARANJA, VERDE, VERMELHO, ROXO, CINZA = (
    "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#7b4fc9", "#666666")


def salvar(fig, nome):
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("figura:", nome)


# ---------------------------------------------------------------------------
# Peças de fluxograma
# ---------------------------------------------------------------------------
def caixa(ax, x, y, texto, larg=1.9, alt=0.55, cor=AZUL, mono=False):
    ax.add_patch(FancyBboxPatch((x - larg / 2, y - alt / 2), larg, alt, boxstyle="round,pad=0.03",
                                fc="#eef3fc", ec=cor, lw=1.5))
    ax.text(x, y, texto, ha="center", va="center", fontsize=10,
            family="monospace" if mono else None)


def losango(ax, x, y, texto, larg=2.5, alt=0.9):
    ax.add_patch(Polygon([(x - larg / 2, y), (x, y + alt / 2), (x + larg / 2, y), (x, y - alt / 2)],
                         closed=True, fc="#fdf0e6", ec=LARANJA, lw=1.5))
    ax.text(x, y, texto, ha="center", va="center", fontsize=10, family="monospace")


def seta(ax, a, b, rotulo=None, lado="right", cor=CINZA):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=14, color=cor, lw=1.4))
    if rotulo:
        mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
        dx = 0.12 if lado == "right" else -0.12
        ax.text(mx + dx, my + 0.06, rotulo, fontsize=9.5, color=cor,
                ha="left" if lado == "right" else "right", va="bottom", style="italic")


# ---------------------------------------------------------------------------
# Figura 2.1: if / elif / else
# ---------------------------------------------------------------------------
def fig_fluxo_if():
    fig, ax = plt.subplots(figsize=(10, 6.4))
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-0.4, 7.0)
    ax.axis("off")
    testes = ['clima == "nublado"', 'clima == "ensolarado"', 'clima == "ventando"']
    acoes = ["Leve o guarda-chuva.", "Vista bermuda.", "Leve um casaco."]
    palavras = ["if", "elif", "elif"]
    ys = [5.6, 4.0, 2.4]
    caixa(ax, 2.2, 6.65, "início", larg=1.2, alt=0.4)
    seta(ax, (2.2, 6.43), (2.2, ys[0] + 0.47))
    for i, (y, t, a, p) in enumerate(zip(ys, testes, acoes, palavras)):
        losango(ax, 2.2, y, t, larg=3.6)
        ax.text(0.25, y, p, fontsize=11, color=LARANJA, family="monospace", fontweight="bold",
                ha="right", va="center")
        caixa(ax, 6.6, y, f'print("{a}")', larg=3.4, mono=True)
        seta(ax, (4.0, y), (4.85, y), cor=VERDE)
        ax.text(4.42, y + 0.1, "True", fontsize=9.5, color=VERDE, style="italic", ha="center")
        ax.plot([8.35, 9.3, 9.3], [y, y, 0.0], color=CINZA, lw=1.4)
        prox = ys[i + 1] + 0.47 if i < 2 else 0.8 + 0.28
        seta(ax, (2.2, y - 0.45), (2.2, prox), "False", cor=VERMELHO)
    ax.text(0.25, 0.8, "else", fontsize=11, color=LARANJA, family="monospace", fontweight="bold",
            ha="right", va="center")
    caixa(ax, 2.2, 0.8, 'print("Vista jeans.")', larg=3.4, mono=True)
    seta(ax, (2.2, 0.52), (2.2, 0.0 + 0.2))
    caixa(ax, 2.2, 0.0, "continua o programa", larg=2.6, alt=0.4)
    seta(ax, (9.3, 0.0), (3.55, 0.0))
    salvar(fig, "fig01_fluxo_if.png")


# ---------------------------------------------------------------------------
# Figura 2.2: o que range produz
# ---------------------------------------------------------------------------
def fig_range():
    casos = [("range(5)", range(5), 0, 5), ("range(1, 10, 2)", range(1, 10, 2), 1, 10),
             ("range(10, 0, -3)", range(10, 0, -3), 10, 0)]
    fig, ax = plt.subplots(figsize=(10, 3.4))
    for i, (rot, r, ini, fim) in enumerate(casos):
        y = len(casos) - 1 - i
        ax.plot(range(0, 11), [y] * 11, "o", color="#cccccc", ms=8, zorder=1)
        ax.plot(list(r), [y] * len(r), "o", color=AZUL, ms=10, zorder=2)
        ax.plot([fim], [y], "o", mfc="white", mec=VERMELHO, mew=2, ms=11, zorder=3)
        ax.annotate("fim\n(fica de fora)", (fim, y), xytext=(fim, y + 0.38), ha="center",
                    fontsize=8.5, color=VERMELHO)
        ax.text(-0.8, y, rot, ha="right", va="center", family="monospace", fontsize=11)
        ax.text(11.0, y, str(list(r)), ha="left", va="center", family="monospace", fontsize=10,
                color=AZUL)
    ax.set_xlim(-4.4, 15.5)
    ax.set_ylim(-0.6, len(casos) - 0.1 + 0.4)
    ax.set_xticks(range(0, 11))
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.grid(False)
    ax.set_xlabel("inteiros")
    salvar(fig, "fig02_range.png")


# ---------------------------------------------------------------------------
# Figura 2.3: randint é uniforme
# ---------------------------------------------------------------------------
def fig_randint():
    random.seed(2026)
    n = 20_000
    contagem = [0] * 21
    for _ in range(n):
        contagem[random.randint(1, 20)] += 1
    fig, ax = plt.subplots(figsize=(9, 3.6))
    ax.bar(range(1, 21), contagem[1:], color=AZUL, alpha=0.85, width=0.8)
    ax.axhline(n / 20, color=LARANJA, ls="--", lw=2, label=f"esperado: {n // 20} de cada")
    ax.set_xticks(range(1, 21))
    ax.set_xlabel("número sorteado por random.randint(1, 20)")
    ax.set_ylabel("quantas vezes saiu")
    ax.set_ylim(0, 1250)
    ax.legend(loc="lower right")
    salvar(fig, "fig03_randint.png")
    print(f"  menor contagem {min(contagem[1:])}, maior {max(contagem[1:])}")


# ---------------------------------------------------------------------------
# Figura 2.4: fluxograma do jogo
# ---------------------------------------------------------------------------
def fig_fluxo_jogo():
    fig, ax = plt.subplots(figsize=(10, 6.6))
    ax.set_xlim(-0.5, 10.6)
    ax.set_ylim(0.6, 7.5)
    ax.axis("off")
    caixa(ax, 2.6, 7.0, "nome = input()", larg=3.0, mono=True)
    caixa(ax, 2.6, 6.1, "numero_secreto = random.randint(1, 20)", larg=4.8, mono=True)
    losango(ax, 2.6, 4.9, "ainda há tentativa?\n(for ... in range(1, 4))", larg=4.6, alt=1.1)
    caixa(ax, 2.6, 3.5, "palpite = int(input(...))", larg=3.8, mono=True)
    losango(ax, 2.6, 2.3, "palpite == numero_secreto", larg=4.4, alt=0.95)
    caixa(ax, 7.6, 2.3, "parabéns!\nbreak", larg=2.4, alt=0.7, mono=True, cor=VERDE)
    losango(ax, 7.6, 4.9, "palpite != numero_secreto", larg=4.2, alt=0.95)
    caixa(ax, 7.6, 6.15, "mostra o número secreto", larg=3.2, cor=VERMELHO)
    caixa(ax, 7.6, 7.1, "fim", larg=1.2, alt=0.4)
    seta(ax, (2.6, 6.72), (2.6, 6.38))
    seta(ax, (2.6, 5.82), (2.6, 5.46))
    seta(ax, (2.6, 4.35), (2.6, 3.78), "sim", cor=VERDE)
    seta(ax, (2.6, 3.22), (2.6, 2.78))
    seta(ax, (4.8, 2.3), (6.4, 2.3), "True", cor=VERDE)
    # palpite errado: volta para o teste do for
    ax.plot([2.6, 2.6, 0.0, 0.0], [1.82, 1.2, 1.2, 4.9], color=VERMELHO, lw=1.4)
    seta(ax, (0.0, 4.9), (0.3, 4.9), cor=VERMELHO)
    ax.text(0.15, 1.3, "False: próxima tentativa", fontsize=9.5, color=VERMELHO, style="italic")
    # acabaram as tentativas, ou o break saiu do for: o teste depois do for
    seta(ax, (4.9, 4.9), (5.5, 4.9), "não", cor=CINZA)
    seta(ax, (7.6, 2.65), (7.6, 4.42), cor=VERDE)
    ax.text(7.75, 3.45, "o break sai do for", fontsize=9.5, color=VERDE, style="italic")
    seta(ax, (7.6, 5.38), (7.6, 5.88), "True", cor=VERMELHO)
    seta(ax, (7.6, 6.42), (7.6, 6.88))
    ax.plot([9.7, 10.2, 10.2], [4.9, 4.9, 7.1], color=CINZA, lw=1.4)
    seta(ax, (10.2, 7.1), (8.25, 7.1))
    ax.text(10.15, 5.9, "False", fontsize=9.5, color=CINZA, style="italic", ha="right")
    salvar(fig, "fig04_fluxo_jogo.png")


# ---------------------------------------------------------------------------
# Figura 2.5: chance de vitória com e sem dicas
# ---------------------------------------------------------------------------
def avaliar_palpite(palpite, numero_secreto):
    if palpite == numero_secreto:
        return "acertou"
    elif palpite > numero_secreto:
        return "alto"
    else:
        return "baixo"


def ganha_sem_dicas(numero_secreto, chances, maximo=20):
    """Palpites ao acaso, sem repetir (sem dicas não há nada melhor a fazer)."""
    for palpite in random.sample(range(1, maximo + 1), chances):
        if avaliar_palpite(palpite, numero_secreto) == "acertou":
            return True
    return False


def ganha_com_dicas(numero_secreto, chances, maximo=20):
    """Estratégia da bisseção: chuta o meio do intervalo que ainda é possível."""
    menor, maior = 1, maximo
    for _ in range(chances):
        palpite = (menor + maior) // 2
        resultado = avaliar_palpite(palpite, numero_secreto)
        if resultado == "acertou":
            return True
        elif resultado == "alto":
            maior = palpite - 1
        else:
            menor = palpite + 1
    return False


def fig_chance():
    random.seed(2026)
    jogos = 20_000
    ks = list(range(1, 7))
    sem, com = [], []
    for k in ks:
        segredos = [random.randint(1, 20) for _ in range(jogos)]
        sem.append(sum(ganha_sem_dicas(s, k) for s in segredos) / jogos)
        com.append(sum(ganha_com_dicas(s, k) for s in segredos) / jogos)
    teo_sem = [k / 20 for k in ks]
    teo_com = [min(1, (2 ** k - 1) / 20) for k in ks]
    fig, ax = plt.subplots(figsize=(8.5, 4.2))
    ax.plot(ks, teo_sem, "-", color=LARANJA, lw=1.5, label="sem dicas: k/20")
    ax.plot(ks, sem, "o", color=LARANJA, ms=8, label="sem dicas (simulação)")
    ax.plot(ks, teo_com, "-", color=AZUL, lw=1.5, label="com dicas: (2$^k$ − 1)/20")
    ax.plot(ks, com, "s", color=AZUL, ms=8, label="com dicas, bisseção (simulação)")
    ax.axvline(3, color=CINZA, ls=":", lw=1.5)
    ax.text(3.08, 0.93, "3 chances", color=CINZA, fontsize=10)
    ax.set_xlabel("número de chances k")
    ax.set_ylabel("fração de jogos ganhos")
    ax.set_ylim(0, 1.05)
    ax.legend(loc="center right", fontsize=9.5)
    salvar(fig, "fig05_chance_vitoria.png")
    for k, a, b in zip(ks, sem, com):
        print(f"  k={k}: sem dicas {a:.3f} (teoria {k / 20:.3f}), com dicas {b:.3f} "
              f"(teoria {min(1, (2 ** k - 1) / 20):.3f})")


if __name__ == "__main__":
    fig_fluxo_if()
    fig_range()
    fig_randint()
    fig_fluxo_jogo()
    fig_chance()
