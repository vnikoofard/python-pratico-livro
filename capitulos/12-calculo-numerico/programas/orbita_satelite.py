"""Órbita de um satélite em 3D, com gráfico interativo do Plotly (Capítulo 12).

Uso, na pasta do capítulo:

    python programas/orbita_satelite.py              # órbita padrão do texto
    python programas/orbita_satelite.py -10 -2 2     # outra velocidade inicial (vx vy vz)
    python programas/orbita_satelite.py --testar     # só os testes, sem gráfico

O gráfico é gravado em saidas/orbita_satelite.html e aberto no navegador.
Unidades do modelo: G = 1, M = 600, raio da Terra 5 (as das notas de aula).
"""
import sys
from pathlib import Path

import numpy as np
from scipy.integrate import solve_ivp

G, M, R_TERRA = 1, 600, 5


def satelite(t, w):
    """Lado direito das equações de Newton: w = [x, y, z, vx, vy, vz]."""
    x, y, z, vx, vy, vz = w
    r3 = (x**2 + y**2 + z**2) ** 1.5
    return [vx, vy, vz, -G * M * x / r3, -G * M * y / r3, -G * M * z / r3]


def colisao(t, w):
    """Zero quando o satélite toca a superfície da Terra."""
    return np.linalg.norm(w[:3]) - R_TERRA


colisao.terminal = True


def energia(w):
    """Energia por unidade de massa: cinética + potencial."""
    return 0.5 * np.sum(np.asarray(w[3:]) ** 2) - G * M / np.linalg.norm(w[:3])


def periodo_kepler(w0):
    """Período da órbita elíptica pela terceira lei de Kepler, T = 2π √(a³ / GM)."""
    a = -G * M / (2 * energia(w0))
    return 2 * np.pi * np.sqrt(a**3 / (G * M))


def orbita(w0, t_max, pontos=2000):
    return solve_ivp(satelite, (0, t_max), w0, events=colisao, rtol=1e-9, atol=1e-9,
                     t_eval=np.linspace(0, t_max, pontos))


def testar():
    w0 = [0, 10, 0, -10, -2, 2]
    T = periodo_kepler(w0)
    sol = orbita(w0, T)
    assert sol.status == 0                                   # não caiu
    assert np.allclose(sol.y[:, -1], w0, atol=1e-4)          # depois de um período, volta ao início
    assert abs(energia(sol.y[:, -1]) - energia(w0)) < 1e-6   # energia conservada
    queda = orbita([0, 10, 0, -3, 0, 0], 10)
    assert queda.status == 1                                 # evento de colisão
    print(f"testes ok (período = {T:.4f})")


if __name__ == "__main__":
    if "--testar" in sys.argv:
        testar()
        sys.exit()
    import plotly.graph_objects as go

    v0 = [float(v) for v in sys.argv[1:4]] if len(sys.argv) >= 4 else [-10, -2, 2]
    w0 = [0, 10, 0] + v0
    t_max = 3 * periodo_kepler(w0) if energia(w0) < 0 else 50   # E >= 0: o satélite escapa
    sol = orbita(w0, t_max)
    if sol.status == 1:
        print(f"o satélite caiu na Terra em t = {sol.t_events[0][0]:.2f}")
    fig = go.Figure()
    fig.add_scatter3d(x=[0], y=[0], z=[0], mode="markers", marker_size=30, name="Terra")
    fig.add_scatter3d(x=sol.y[0], y=sol.y[1], z=sol.y[2], mode="lines", name="satélite")
    fig.update_layout(scene_aspectmode="data", title=f"velocidade inicial {v0}")
    saida = Path("saidas")
    saida.mkdir(exist_ok=True)
    fig.write_html(saida / "orbita_satelite.html")
    print("gráfico gravado em", saida / "orbita_satelite.html")
    fig.show()
