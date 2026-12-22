"""Gera a capa do livro, desenhada por programa com os projetos do próprio livro.

Saídas:
  livro/figuras/capa.png     capa para o site e para o README (A4 a 200 dpi);
  livro/figuras/favicon.png  ícone do site;
  livro/latex/capa.pdf       capa vetorial, primeira página do PDF.

O desenho:
  - no meio, o atrator de Lorenz, integrado com o SciPy a partir de duas condições
    iniciais que diferem em 1e-8: o efeito borboleta do Capítulo 12;
  - embaixo, o Jogo da Vida (Capítulo 16): a arma de planadores de Gosper depois de
    120 gerações, com os planadores que ela já disparou.

Fontes livres (OFL) já instaladas no sistema: Lato e Noto Serif.
Uso: python ferramentas/figura_capa.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import solve_ivp

RAIZ = Path(__file__).resolve().parent.parent

# Paleta própria (a mesma do CSS do site, livro/estilo.css)
FUNDO = "#14213D"   # azul-marinho
TINTA = "#F4EFE3"   # creme
OURO = "#F2B632"
CORAL = "#E8735A"
CINZA = "#9FB0C8"

plt.rcParams.update({"pdf.fonttype": 42})
SANS = dict(family="Lato")
SERIF_IT = dict(family="Noto Serif", style="italic")


# ---- Lorenz: duas trajetórias quase iguais que se separam
def lorenz(t, u, s=10.0, r=28.0, b=8 / 3):
    x, y, z = u
    return [s * (y - x), x * (r - z) - y, x * y - b * z]


t = np.linspace(0, 40, 16000)
trajetorias = [solve_ivp(lorenz, (0, 40), [1.0 + d, 1.0, 1.0], t_eval=t, rtol=1e-10, atol=1e-12).y
               for d in (0.0, 1e-8)]


# ---- Jogo da Vida: arma de Gosper
def passo(g):
    v = sum(np.roll(np.roll(g, i, 0), j, 1) for i in (-1, 0, 1) for j in (-1, 0, 1) if (i, j) != (0, 0))
    return (v == 3) | (g & (v == 2))


GOSPER = ["........................O...........",
          "......................O.O...........",
          "............OO......OO............OO",
          "...........O...O....OO............OO",
          "OO........O.....O...OO..............",
          "OO........O...O.OO....O.O...........",
          "..........O.....O.......O...........",
          "...........O...O....................",
          "............OO......................"]
grade = np.zeros((44, 110), bool)
for i, linha in enumerate(GOSPER):
    for j, c in enumerate(linha):
        grade[i + 2, j + 2] = c == "O"
for _ in range(120):
    grade = passo(grade)
    grade[-2:, :] = False   # os planadores somem na borda de baixo e da direita
    grade[:, -2:] = False

L, A = 8.27, 11.69  # A4 em polegadas
fig = plt.figure(figsize=(L, A), facecolor=FUNDO)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, L)
ax.set_ylim(0, A)
ax.axis("off")

# ---- textos
ax.text(0.75, 10.85, "LIVRO-TEXTO", color=OURO, fontsize=10.5, weight="bold", **SANS)
ax.text(0.72, 9.75, "Python", color=TINTA, fontsize=66, weight="black", **SANS)
ax.text(0.78, 8.95, "Prático", color=OURO, fontsize=48, **SERIF_IT)
ax.text(0.78, 8.42, "Programação por projetos para engenharia e ciências", color=CINZA,
        fontsize=15, **SANS)

# ---- Lorenz (projeção x-z)
a1 = fig.add_axes([0.12, 0.33, 0.78, 0.36], facecolor="none")
a1.plot(trajetorias[0][0], trajetorias[0][2], color=TINTA, lw=0.35, alpha=0.85)
fim = t > 25   # depois de t = 25 a segunda trajetória já se separou da primeira
a1.plot(trajetorias[1][0][fim], trajetorias[1][2][fim], color=CORAL, lw=0.45, alpha=0.9)
a1.axis("off")
a1.text(0.0, -0.02, "atrator de Lorenz: duas condições iniciais que diferem em $10^{-8}$  ·  Capítulo 12",
        transform=a1.transAxes, color=CINZA, fontsize=8.5, **SANS)

# ---- Jogo da Vida
a2 = fig.add_axes([0.09, 0.115, 0.82, 0.165], facecolor="none")
ii, jj = np.nonzero(grade)
a2.scatter(jj, -ii, marker="s", s=16, color=OURO, lw=0)
a2.set_xlim(-1, grade.shape[1])
a2.set_ylim(-grade.shape[0], 1)
a2.set_aspect("equal")
a2.axis("off")
a2.text(0.0, 1.03, "Jogo da Vida: a arma de planadores de Gosper após 120 gerações  ·  Capítulo 16",
        transform=a2.transAxes, color=CINZA, fontsize=8.5, **SANS)

# ---- autor
ax.plot([0.75, L - 0.75], [0.95, 0.95], color=CINZA, lw=0.5, alpha=0.6)
ax.text(0.75, 0.5, "Vahid Nikoofard", color=TINTA, fontsize=17, weight="bold", **SANS)
ax.text(L - 0.75, 0.52, "UERJ  ·  Faculdade de Tecnologia", color=CINZA, fontsize=10.5,
        ha="right", **SANS)

(RAIZ / "livro/figuras").mkdir(parents=True, exist_ok=True)
(RAIZ / "livro/latex").mkdir(parents=True, exist_ok=True)
fig.savefig(RAIZ / "livro/figuras/capa.png", dpi=200, facecolor=FUNDO)
fig.savefig(RAIZ / "livro/latex/capa.pdf", facecolor=FUNDO)
plt.close(fig)

# ---- favicon: um planador
PLANADOR = np.array([[0, 1, 0], [0, 0, 1], [1, 1, 1]], bool)
fig = plt.figure(figsize=(1, 1), facecolor=FUNDO)
a = fig.add_axes([0.14, 0.14, 0.72, 0.72], facecolor="none")
ii, jj = np.nonzero(PLANADOR)
a.scatter(jj, -ii, marker="s", s=520, color=OURO, lw=0)
a.set_xlim(-0.6, 2.6)
a.set_ylim(-2.6, 0.6)
a.axis("off")
fig.savefig(RAIZ / "livro/figuras/favicon.png", dpi=64, facecolor=FUNDO)
plt.close(fig)
print("capa: livro/figuras/capa.png, livro/latex/capa.pdf; ícone: livro/figuras/favicon.png")
