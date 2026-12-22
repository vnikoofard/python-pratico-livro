"""
Gera todas as figuras do Capítulo 7 (Cálculo diferencial e integral com SymPy).

Uso, na raiz do repositório (tela virtual, para as capturas de janelas):
    LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/07-sympy/gerar_figuras.py
Saída: pasta ./figuras/*.png

As Figuras 7.1 e 7.2 são feitas com as próprias funções de gráfico do SymPy (plot e
plot3d), para mostrar o que o leitor obtém. As demais usam o SymPy para as contas e o
Matplotlib para o desenho. A Figura 7.6 é uma captura real da janela de
programas/integrador.py (usa ferramentas/captura_tk.py e precisa de uma tela).
"""
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import sympy as sp
from sympy.plotting import plot, plot3d

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "savefig.bbox": "tight", "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.3,
})
AZUL, LARANJA, VERDE, VERMELHO, ROXO, CINZA = (
    "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#7b4fc9", "#666666")
x, y, t = sp.symbols("x y t")


def salvar(fig, nome):
    fig.tight_layout()
    fig.savefig(FIG / nome, facecolor="white")
    plt.close(fig)
    print("ok:", nome)


def salvar_sympy(p, nome):
    """Salva um gráfico do SymPy (o objeto devolvido por plot/plot3d com show=False)."""
    p.save(FIG / nome)
    plt.close("all")
    print("ok:", nome)


# ---------------------------------------------------------------- 7.1 plot 2D
def fig_plot2d():
    p1 = plot(sp.sin(x), (x, -2 * sp.pi, 2 * sp.pi), line_color=AZUL, label="sin(x)",
              show=False, legend=True, size=(8, 3.6), xlabel="", ylabel="")
    p2 = plot(sp.cos(x), (x, -2 * sp.pi, 2 * sp.pi), line_color=LARANJA, label="cos(x)",
              show=False)
    p1.extend(p2)
    salvar_sympy(p1, "fig01_plot2d.png")


# ---------------------------------------------------------------- 7.2 plot 3D
def fig_plot3d():
    p = plot3d(sp.sin(x) * sp.cos(y), (x, -sp.pi, sp.pi), (y, -sp.pi, sp.pi),
               show=False, size=(7, 5.5), xlabel="x", ylabel="y")
    salvar_sympy(p, "fig02_plot3d.png")


# ---------------------------------------------------------------- 7.3 Taylor
def taylor(funcao, x0, n):
    p = 0
    for k in range(n + 1):
        p = p + funcao.diff(x, k).subs(x, x0) / sp.factorial(k) * (x - x0) ** k
    return p


def fig_taylor():
    xs = np.linspace(-2 * np.pi, 2 * np.pi, 600)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1.6, 1]})
    a1.plot(xs, np.sin(xs), color="black", lw=2.4, label="sen(x)")
    for n, cor in zip((1, 3, 5, 7), (AZUL, LARANJA, VERDE, ROXO)):
        p = sp.lambdify(x, taylor(sp.sin(x), 0, n), "numpy")
        a1.plot(xs, p(xs), color=cor, lw=1.4, label=f"ordem {n}")
    a1.set_ylim(-2.2, 2.2)
    a1.set_xlabel("x")
    a1.set_title("sen(x) e seus polinômios de Taylor em torno de x = 0")
    a1.legend(loc="lower left", fontsize=9, ncol=2)

    ordens = list(range(1, 16, 2))
    erros = [abs(float(sp.sin(1) - taylor(sp.sin(x), 0, n).subs(x, 1))) for n in ordens]
    erros2 = [abs(float(sp.sin(3) - taylor(sp.sin(x), 0, n).subs(x, 3))) for n in ordens]
    a2.semilogy(ordens, erros, "o-", color=AZUL, label="em x = 1")
    a2.semilogy(ordens, erros2, "s-", color=VERMELHO, label="em x = 3")
    a2.set_xlabel("ordem n do polinômio")
    a2.set_ylabel("|erro|")
    a2.set_title("Erro da aproximação")
    a2.set_xticks(ordens)
    a2.legend()
    salvar(fig, "fig03_taylor_seno.png")


# ---------------------------------------------------------------- 7.4 resfriamento
def fig_resfriamento():
    T = sp.Function("T")
    k, T_a = sp.symbols("k T_a")
    eq = sp.Eq(T(t).diff(t), -k * (T(t) - T_a))
    sol = sp.dsolve(eq, ics={T(0): 50}).rhs
    ts = np.linspace(0, 60, 300)
    fig, ax = plt.subplots(figsize=(8, 4))
    for kv, cor in zip((0.02, 0.05, 0.1, 0.2), (AZUL, VERDE, LARANJA, VERMELHO)):
        f = sp.lambdify(t, sol.subs({T_a: 20, k: kv}), "numpy")
        ax.plot(ts, f(ts), color=cor, label=f"k = {kv:g} por minuto".replace(".", ","))
    ax.axhline(20, color=CINZA, ls="--", lw=1)
    ax.text(61, 20.6, "$T_a$ = 20 °C", color=CINZA, ha="right")
    ax.set_xlabel("tempo t (minutos)")
    ax.set_ylabel("temperatura T (°C)")
    ax.set_title("Lei do resfriamento de Newton: T(0) = 50 °C")
    ax.legend()
    salvar(fig, "fig04_resfriamento.png")


# ---------------------------------------------------------------- 7.5 oscilador
def fig_oscilador():
    xf = sp.Function("x")
    ts = np.linspace(0, 12, 1200)
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 4))
    # esquerda: o caso do texto, gama = 0,02 e omega_0 = 3, com a envoltória
    g, w0 = sp.Rational(1, 50), 3
    eq = sp.Eq(xf(t).diff(t, 2) + 2 * g * w0 * xf(t).diff(t) + w0**2 * xf(t), 0)
    s = sp.dsolve(eq, ics={xf(0): 1, xf(t).diff(t).subs(t, 0): 0}).rhs
    ts_l = np.linspace(0, 60, 3000)
    a1.plot(ts_l, sp.lambdify(t, s, "numpy")(ts_l), color=AZUL, lw=1)
    env = np.exp(-float(g * w0) * ts_l)
    a1.plot(ts_l, env, "--", color=VERMELHO, lw=1.2, label=r"$\pm e^{-\gamma\omega_0 t}$")
    a1.plot(ts_l, -env, "--", color=VERMELHO, lw=1.2)
    a1.set_xlabel("tempo t")
    a1.set_ylabel("posição x(t)")
    a1.set_title(r"$\gamma = 0{,}02$, $\omega_0 = 3$")
    a1.legend(loc="upper right")
    # direita: três regimes
    for gv, cor, nome in ((sp.Rational(1, 5), AZUL, "subamortecido"),
                          (1, VERDE, "crítico"), (3, LARANJA, "superamortecido")):
        eq = sp.Eq(xf(t).diff(t, 2) + 2 * gv * w0 * xf(t).diff(t) + w0**2 * xf(t), 0)
        s = sp.dsolve(eq, ics={xf(0): 1, xf(t).diff(t).subs(t, 0): 0}).rhs
        rotulo = f"γ = {float(gv):g} ({nome})".replace(".", ",")
        a2.plot(ts, sp.lambdify(t, s, "numpy")(ts), color=cor, label=rotulo)
    a2.axhline(0, color=CINZA, lw=0.8)
    a2.set_xlabel("tempo t")
    a2.set_title(r"Três regimes, $\omega_0 = 3$")
    a2.legend()
    salvar(fig, "fig05_oscilador.png")


# ---------------------------------------------------------------- 7.6 janela
def fig_integrador():
    import tkinter as tk  # noqa: F401  (o programa usa o Tkinter)
    sys.path.insert(0, str(RAIZ / "ferramentas"))
    sys.path.insert(0, str(AQUI / "programas"))
    from captura_tk import capturar
    import integrador
    janela = integrador.criar_janela()
    capturar(janela, FIG / "fig06_integrador.png", preparar=janela.integrar)


if __name__ == "__main__":
    fig_plot2d()
    fig_plot3d()
    fig_taylor()
    fig_resfriamento()
    fig_oscilador()
    fig_integrador()
