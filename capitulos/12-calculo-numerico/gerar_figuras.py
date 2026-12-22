"""
Gera todas as figuras do Capítulo 12 (Cálculo numérico: integração, equações diferenciais e caos).

Uso:  python gerar_figuras.py
Saída: pasta ./figuras/*.png e, no terminal, os números citados no texto.

Não há dados externos: tudo é calculado a partir de fórmulas e equações diferenciais.
Os gráficos interativos do capítulo são feitos com Plotly no caderno; as figuras do livro são
refeitas aqui com Matplotlib (exportar Plotly para PNG exige o pacote kaleido).
"""
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from scipy.integrate import odeint, quad, solve_ivp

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
    fig.tight_layout()
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    from PIL import Image
    Image.open(FIG / nome).convert("RGB").save(FIG / nome)
    print("ok:", nome)


def eixos_3d_limpos(ax):
    ax.xaxis.pane.fill = ax.yaxis.pane.fill = ax.zaxis.pane.fill = False
    ax.tick_params(labelsize=8)


# ---------------------------------------------------------------------------
# Figura 12.1: os gráficos da Seção 12.1 (Plotly no caderno) refeitos com Matplotlib
# ---------------------------------------------------------------------------
x = np.linspace(0, 2 * np.pi, 100)
fig = plt.figure(figsize=(16, 3.4))
ax = fig.add_subplot(1, 5, 1)
ax.bar([1, 2, 3], [2, 1, 3], color=AZUL)
ax.set_title("add_bar", fontsize=11)
for k, (modo, titulo) in enumerate([("-", "mode='lines'"), ("o", "mode='markers'"),
                                    ("-o", "mode='lines+markers'")]):
    ax = fig.add_subplot(1, 5, k + 2)
    ax.plot(x, np.sin(x), modo, color=AZUL, ms=3)
    ax.set_title(titulo, fontsize=11)
    ax.set_xlabel("x")
ax = fig.add_subplot(1, 5, 5, projection="3d")
t = np.linspace(0, 10 * np.pi, 200)
ax.plot(np.cos(t), np.sin(t), t, "o-", color=AZUL, ms=1.5, lw=0.8)
ax.set_title("add_scatter3d: hélice", fontsize=11)
eixos_3d_limpos(ax)
salvar(fig, "fig01_graficos_plotly.png")


# ---------------------------------------------------------------------------
# Figura 12.2: integração numérica
# ---------------------------------------------------------------------------
fig, eixos = plt.subplots(1, 2, figsize=(11, 4))
ax = eixos[0]
xs = np.linspace(0, np.pi, 400)
ax.plot(xs, np.sin(xs), color=AZUL, lw=2, label=r"$\sin x$")
nos = np.linspace(0, np.pi, 5)
for a, b in zip(nos[:-1], nos[1:]):
    ax.fill([a, a, b, b], [0, np.sin(a), np.sin(b), 0], color=LARANJA, alpha=0.3, ec=LARANJA)
ax.plot(nos, np.sin(nos), "o", color=LARANJA, label="4 trapézios")
ax.set_xlabel("x")
ax.legend()
ax.set_title(r"área sob $\sin x$ de 0 a $\pi$ (exata: 2)", fontsize=11)

ax = eixos[1]
ns = np.array([4, 8, 16, 32, 64, 128, 256, 512, 1024])
erros = [abs(np.trapezoid(np.sin(np.linspace(0, np.pi, n + 1)), np.linspace(0, np.pi, n + 1)) - 2) for n in ns]
valor_quad, erro_quad = quad(np.sin, 0, np.pi)
ax.loglog(ns, erros, "o-", color=LARANJA, label="regra do trapézio")
ax.loglog(ns, erros[0] * (ns / ns[0]) ** -2.0, "--", color=CINZA, label=r"$\propto 1/n^2$")
ax.axhline(erro_quad, color=VERDE, label="quad: erro estimado 2,2e-14")
ax.set_xlabel("número de trapézios n")
ax.set_ylabel("erro absoluto")
ax.legend()
ax.set_title("erro da regra do trapézio", fontsize=11)
salvar(fig, "fig02_integracao.png")
print("   erros do trapézio:", dict(zip(ns.tolist(), [float(f"{e:.3g}") for e in erros])), "quad:", valor_quad - 2)


# ---------------------------------------------------------------------------
# Figura 12.3: o método de Euler e a equação y' = x + y^2
# ---------------------------------------------------------------------------
def euler(f, y0, x):
    y = np.zeros(len(x))
    y[0] = y0
    for i in range(len(x) - 1):
        y[i + 1] = y[i] + (x[i + 1] - x[i]) * f(y[i], x[i])
    return y


fig, eixos = plt.subplots(1, 2, figsize=(11, 4))
ax = eixos[0]
xs = np.linspace(0, 2, 200)
ax.plot(xs, np.exp(xs), color="black", lw=2, label=r"exata: $e^x$")
for h, cor in [(0.5, VERMELHO), (0.1, LARANJA)]:
    xh = np.arange(0, 2 + h / 2, h)
    ax.plot(xh, euler(lambda y, x: y, 1, xh), "o-", color=cor, ms=4, label=f"Euler, h = {str(h).replace('.', ',')}")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend()
ax.set_title(r"$y' = y$, $y(0) = 1$", fontsize=11)

ax = eixos[1]
xp, xm = np.linspace(0, 1.9, 100), np.linspace(0, -5, 100)
yp = odeint(lambda y, x: x + y**2, 0, xp).reshape(-1)
ym = odeint(lambda y, x: x + y**2, 0, xm).reshape(-1)
ax.plot(xp, yp, color=AZUL, lw=2, label="x de 0 a 1,9")
ax.plot(xm, ym, color=VERDE, lw=2, label="x de 0 a −5")
ax.axvline(1.98635, color=CINZA, ls="--", label="explosão: x ≈ 1,986")
ax.set_ylim(-3, 12)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend(loc="upper left")
ax.set_title(r"$y' = x + y^2$, $y(0) = 0$ (odeint)", fontsize=11)
salvar(fig, "fig03_euler_e_riccati.png")


# ---------------------------------------------------------------------------
# Lorenz
# ---------------------------------------------------------------------------
SIGMA, RHO, BETA = 10, 28, 8 / 3


def lorenz(t, estado):
    x, y, z = estado
    return [SIGMA * (y - x), x * (RHO - z) - y, x * y - BETA * z]


t = np.arange(0, 200, 0.05)
fig = plt.figure(figsize=(14, 4.4))
iniciais = [[0, 0.0001, 0], [0.1, 0.01, 1], [2, 0.001, 3]]
for k, (y0, cor) in enumerate(zip(iniciais, [AZUL, LARANJA, VERDE])):
    s = odeint(lambda e, t: lorenz(t, e), y0, t)
    ax = fig.add_subplot(1, 3, k + 1, projection="3d")
    ax.plot(s[:, 0], s[:, 1], s[:, 2], color=cor, lw=0.35)
    ax.set_title(f"início em {tuple(y0)}", fontsize=11)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_zlabel("z")
    eixos_3d_limpos(ax)
salvar(fig, "fig04_lorenz.png")

# Efeito borboleta: duas condições iniciais a 1e-8 de distância, partindo de um ponto do atrator
TOL = dict(rtol=1e-10, atol=1e-12)
p0 = solve_ivp(lorenz, (0, 20), [1, 1, 1], **TOL).y[:, -1]
tt = np.linspace(0, 40, 4001)
a = solve_ivp(lorenz, (0, 40), p0, t_eval=tt, **TOL)
b = solve_ivp(lorenz, (0, 40), p0 + np.array([1e-8, 0, 0]), t_eval=tt, **TOL)
dist = np.linalg.norm(a.y - b.y, axis=0)
janela = tt <= 15
lam, c0 = np.polyfit(tt[janela], np.log(dist[janela]), 1)
print(f"   ponto inicial no atrator: {np.round(p0, 4)}; inclinação ln(d) em [0, 15]: {lam:.3f}; "
      f"d > 1 em t = {tt[np.argmax(dist > 1)]:.2f}")

fig, eixos = plt.subplots(1, 2, figsize=(12, 4))
ax = eixos[0]
ax.plot(tt, a.y[0], color=AZUL, lw=1.2, label=r"$x(t)$, início $\mathbf{p}_0$")
ax.plot(tt, b.y[0], color=LARANJA, lw=1.2, ls="--", label=r"início $\mathbf{p}_0 + (10^{-8}, 0, 0)$")
ax.set_xlabel("t")
ax.set_ylabel("x")
ax.legend(loc="lower left", fontsize=9)
ax.set_title("duas soluções quase iguais no início", fontsize=11)
ax = eixos[1]
ax.semilogy(tt, dist, color=ROXO, lw=1)
ax.semilogy(tt[janela], np.exp(c0 + lam * tt[janela]), "--", color="black",
            label=rf"ajuste: $d \approx d_0\, e^{{{lam:.2f}\,t}}$".replace(".", "{,}"))
ax.set_xlabel("t")
ax.set_ylabel("distância entre as soluções")
ax.legend(loc="lower right")
ax.set_title("a distância cresce exponencialmente", fontsize=11)
salvar(fig, "fig05_efeito_borboleta.png")


# ---------------------------------------------------------------------------
# Satélite
# ---------------------------------------------------------------------------
M, G, R_TERRA = 600, 1, 5


def satelite_2d(t, w):
    x, y, vx, vy = w
    r3 = (x**2 + y**2) ** 1.5
    return [vx, vy, -G * M * x / r3, -G * M * y / r3]


def colisao(t, w):
    return np.hypot(w[0], w[1]) - R_TERRA


colisao.terminal = True


def energia(w):
    x, y, vx, vy = w
    return 0.5 * (vx**2 + vy**2) - G * M / np.hypot(x, y)


w0 = [0, 10, -10, -2]
orb = solve_ivp(satelite_2d, (0, 59), w0, rtol=1e-9, atol=1e-9, dense_output=True)
queda = solve_ivp(satelite_2d, (0, 10), [0, 10, -3, 0], events=colisao, rtol=1e-9, atol=1e-9)
padrao = solve_ivp(satelite_2d, (0, 600), w0)
preciso = solve_ivp(satelite_2d, (0, 600), w0, rtol=1e-9, atol=1e-9)
print(f"   queda: t = {queda.t_events[0][0]:.4f}; energia final (padrão): {energia(padrao.y[:, -1]):.4f}; "
      f"(preciso): {energia(preciso.y[:, -1]):.8f}")

fig, eixos = plt.subplots(1, 2, figsize=(12, 4.6), gridspec_kw={"width_ratios": [1, 1.2]})
ax = eixos[0]
tf = np.linspace(0, 59, 1000)
xo, yo = orb.sol(tf)[:2]
ax.add_patch(plt.Circle((0, 0), R_TERRA, color=AZUL, alpha=0.5))
ax.text(0, 0, "Terra", ha="center", va="center", fontsize=9)
ax.plot(xo, yo, color=LARANJA, lw=2, label="v₀ = (−10, −2): elipse")
ax.plot(queda.y[0], queda.y[1], color=VERMELHO, lw=2, ls="--", label="v₀ = (−3, 0): queda")
ax.plot([0], [10], "ko", ms=5)
ax.annotate("início (0, 10)", (0, 10), (8, 4), fontsize=9, arrowprops=dict(arrowstyle="->", lw=0.8))
ax.set_aspect("equal")
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.legend(loc="lower left", fontsize=9)
ax.set_title("órbitas a partir do mesmo ponto", fontsize=11)
ax = eixos[1]
for s, cor, rot in [(padrao, VERMELHO, "tolerâncias padrão"), (preciso, VERDE, "rtol = atol = 1e-9")]:
    ax.plot(s.t, [energia(w) for w in s.y.T], color=cor, lw=1.5, label=rot)
ax.axhline(-8, color="black", ls=":", label="exata: E = −8")
ax.set_xlabel("t (cerca de 10 voltas)")
ax.set_ylabel("energia por unidade de massa")
ax.legend()
ax.set_title("a energia deveria ser constante", fontsize=11)
salvar(fig, "fig06_satelite_2d.png")


def satelite_3d(t, w):
    x, y, z, vx, vy, vz = w
    r3 = (x**2 + y**2 + z**2) ** 1.5
    return [vx, vy, vz, -G * M * x / r3, -G * M * y / r3, -G * M * z / r3]


s3 = solve_ivp(satelite_3d, (0, 91), [0, 10, 0, -10, -2, 2], rtol=1e-9, atol=1e-9,
               t_eval=np.linspace(0, 91, 1500))
fig = plt.figure(figsize=(7, 6))
ax = fig.add_subplot(projection="3d")
u, v = np.mgrid[0:2 * np.pi:30j, 0:np.pi:15j]
ax.plot_surface(R_TERRA * np.cos(u) * np.sin(v), R_TERRA * np.sin(u) * np.sin(v), R_TERRA * np.cos(v),
                color=AZUL, alpha=0.4)
ax.plot(*s3.y[:3], color=LARANJA, lw=2)
ax.plot([0], [10], [0], "ko", ms=4)
ax.set_xlabel("x")
ax.set_ylabel("y")
ax.set_zlabel("z")
ax.set_box_aspect((np.ptp(s3.y[0]), np.ptp(s3.y[1]), np.ptp(s3.y[2])))  # mesma escala nos 3 eixos
ax.set_zticks([-10, 0])
eixos_3d_limpos(ax)
ax.set_title("órbita em 3D: v₀ = (−10, −2, 2)", fontsize=11)
salvar(fig, "fig07_satelite_3d.png")
