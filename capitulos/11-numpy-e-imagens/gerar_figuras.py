"""
Gera todas as figuras do Capítulo 11 (NumPy e processamento de imagens).

Uso:  DISPLAY=:0 python gerar_figuras.py
Saída: pasta ./figuras/*.png. A Figura 11.8 é a captura de uma janela Tkinter e precisa de
tela (variável DISPLAY) e do programa `import` (ImageMagick); sem tela, ela é pulada.

Imagens usadas (pasta ./dados; ver dados/LEIAME_dados.md):
  - grace_hopper.jpg : retrato oficial de Grace Hopper (Marinha dos EUA, domínio público)
  - jarra.jpg        : foto de uma jarra, tirada com o celular "deitada" (notas de aula do autor)
"""
import os
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Rectangle

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
DADOS = AQUI / "dados"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(AQUI / "programas"))
from visualizador_imagens import (KERNELS, correlacao_lacos, mudar_contraste,  # noqa: E402
                                  para_uint8, tons_de_cinza)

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


def sem_eixos(ax, titulo=None):
    ax.set_xticks([])
    ax.set_yticks([])
    ax.grid(False)
    for lado in ax.spines.values():
        lado.set_visible(False)
    if titulo:
        ax.set_title(titulo, fontsize=11)


foto = plt.imread(DADOS / "grace_hopper.jpg")
jarra = plt.imread(DADOS / "jarra.jpg")


# ---------------------------------------------------------------------------
# Figura 11.1: os eixos de um array 3D (refeita; substitui o numpy.png das notas)
# ---------------------------------------------------------------------------
def desenhar_camadas(ax, matrizes, cores, rotulos_camada, dx=0.9, dy=0.7):
    """Desenha matrizes empilhadas em perspectiva oblíqua (a da frente por cima)."""
    n = len(matrizes)
    for k in range(n):
        m = matrizes[k]
        lin, col = m.shape
        ox, oy = k * dx, k * dy
        z = 10 * (n - k)
        for i in range(lin):
            for j in range(col):
                ax.add_patch(Rectangle((ox + j, oy + lin - 1 - i), 1, 1, facecolor=cores[k],
                                       edgecolor="black", lw=0.8, zorder=z))
                ax.text(ox + j + 0.5, oy + lin - 1 - i + 0.5, str(m[i, j]), ha="center",
                        va="center", fontsize=9, zorder=z + 1)
        ax.text(ox + col + 0.1, oy + 0.1, rotulos_camada[k], fontsize=9, va="bottom", zorder=50)
    return lin, col


fig, eixos = plt.subplots(1, 2, figsize=(11, 4.4))
ax = eixos[0]
a = np.arange(1, 25).reshape(2, 3, 4)
lin, col = desenhar_camadas(ax, [a[0], a[1]], ["#dbe7fb", "#fde3cf"], ["a[0]", "a[1]"])
ax.annotate("", xy=(-0.3, 0), xytext=(-0.3, 3), arrowprops=dict(arrowstyle="->", color=VERMELHO))
ax.text(-0.5, 1.5, "eixo 1\n(linhas, 3)", color=VERMELHO, ha="right", va="center", fontsize=9)
ax.annotate("", xy=(4, -0.3), xytext=(0, -0.3), arrowprops=dict(arrowstyle="->", color=AZUL))
ax.text(2, -0.6, "eixo 2 (colunas, 4)", color=AZUL, ha="center", va="top", fontsize=9)
ax.annotate("", xy=(0.9, 3.95), xytext=(0, 3.25), arrowprops=dict(arrowstyle="->", color=VERDE))
ax.text(-0.1, 3.75, "eixo 0\n(blocos, 2)", color=VERDE, fontsize=9, ha="right", va="center")
ax.set_xlim(-2.2, 6.5)
ax.set_ylim(-1.5, 4.6)
ax.set_aspect("equal")
sem_eixos(ax, "(a) a = np.arange(1, 25).reshape(2, 3, 4)")

ax = eixos[1]
px = np.array([[[200, 30, 40], [210, 60, 50], [30, 70, 180]],
               [[250, 250, 250], [20, 20, 30], [40, 90, 200]],
               [[190, 40, 50], [30, 30, 40], [45, 100, 210]]])
camadas = [px[:, :, 0], px[:, :, 1], px[:, :, 2]]
desenhar_camadas(ax, camadas, ["#f6c9c9", "#cdeccf", "#cfdcf7"],
                 ["canal 0 (R)", "canal 1 (G)", "canal 2 (B)"], dx=0.8, dy=0.6)
ax.annotate("", xy=(-0.3, 0), xytext=(-0.3, 3), arrowprops=dict(arrowstyle="->", color=VERMELHO))
ax.text(-0.5, 1.5, "eixo 0\n(linhas:\naltura)", color=VERMELHO, ha="right", va="center", fontsize=9)
ax.annotate("", xy=(3, -0.3), xytext=(0, -0.3), arrowprops=dict(arrowstyle="->", color=AZUL))
ax.text(1.5, -0.6, "eixo 1 (colunas: largura)", color=AZUL, ha="center", va="top", fontsize=9)
ax.annotate("", xy=(1.6, 4.25), xytext=(0, 3.05), arrowprops=dict(arrowstyle="->", color=VERDE))
ax.text(-0.1, 3.9, "eixo 2\n(canais, 3)", color=VERDE, fontsize=9, ha="right", va="center")
ax.text(2.3, 5.0, "img[0, 0] = [200, 30, 40]: cada pixel é\num vetor de 3 números (R, G, B)",
        fontsize=9, ha="center")
ax.set_xlim(-2.6, 6.5)
ax.set_ylim(-1.5, 5.6)
ax.set_aspect("equal")
sem_eixos(ax, "(b) imagem colorida: forma (altura, largura, 3)")
salvar(fig, "fig01_eixos_array.png")


# ---------------------------------------------------------------------------
# Figura 11.2: o modelo RGB feito com arrays e os três canais de uma foto
# ---------------------------------------------------------------------------
def circulos_rgb(n=300):
    """Três discos (R, G, B) que se somam: a mistura aditiva de cores, feita com arrays."""
    y, x = np.mgrid[0:n, 0:n]
    img = np.zeros((n, n, 3), dtype=np.uint8)
    centros = [(0.5 * n, 0.36 * n), (0.36 * n, 0.62 * n), (0.64 * n, 0.62 * n)]
    for canal, (cx, cy) in enumerate(centros):
        dentro = (x - cx) ** 2 + (y - cy) ** 2 < (0.24 * n) ** 2
        img[dentro, canal] = 255
    return img


fig, eixos = plt.subplots(1, 5, figsize=(14, 3.6))
eixos[0].imshow(circulos_rgb())
sem_eixos(eixos[0], "mistura aditiva (com arrays)")
eixos[1].imshow(foto)
sem_eixos(eixos[1], "foto original")
for k, nome in enumerate(["canal 0: vermelho (R)", "canal 1: verde (G)", "canal 2: azul (B)"]):
    eixos[2 + k].imshow(foto[:, :, k], cmap="gray", vmin=0, vmax=255)
    sem_eixos(eixos[2 + k], nome)
salvar(fig, "fig02_canais_rgb.png")


# ---------------------------------------------------------------------------
# Figura 11.3: cortar, girar, tons de cinza
# ---------------------------------------------------------------------------
fig, eixos = plt.subplots(1, 4, figsize=(14, 4), gridspec_kw={"width_ratios": [0.75, 1.33, 0.75, 0.85]})
eixos[0].imshow(foto[20:340, 140:380])
sem_eixos(eixos[0], "foto[20:340, 140:380]")
eixos[1].imshow(jarra)
sem_eixos(eixos[1], "jarra.jpg como foi lida")
eixos[2].imshow(np.rot90(jarra, k=3))
sem_eixos(eixos[2], "np.rot90(jarra, k=3)")
eixos[3].imshow(tons_de_cinza(foto), cmap="gray", vmin=0, vmax=255)
sem_eixos(eixos[3], "tons de cinza")
salvar(fig, "fig03_cortar_girar_cinza.png")


# ---------------------------------------------------------------------------
# Figura 11.4: imagens criadas com arrays
# ---------------------------------------------------------------------------
arr = np.arange(1, 61).reshape(5, 4, 3)
arr2 = np.zeros((5, 4, 3))
arr2[:, :, 0] = arr[:, :, 0] * 2
arr2[:, :, 1] = arr[:, :, 1] * 3
arr2[:, :, 2] = arr[:, :, 2] * 4
arr3 = np.zeros((5, 4, 3))
arr3[:, :, 0] = arr[:, :, 0] * 5
arr3[:, :, 1] = arr[:, :, 1] * 3
arr3[:, :, 2] = arr[:, :, 2] * 1
rng = np.random.default_rng(11)
ruido = (255 * rng.random((50, 60, 3))).astype(np.uint8)
degrade = np.linspace(0, 255, 500 * 600 * 3).reshape(500, 600, 3).astype(np.uint8)

fig, eixos = plt.subplots(1, 7, figsize=(16, 3.3),
                         gridspec_kw={"width_ratios": [0.8, 0.8, 0.8, 0.8, 0.8, 1.2, 1.2]})
paineis = [(arr.astype(np.uint8), "(a) arr"),
           ((4 * arr).astype(np.uint8), "(b) 4 * arr"),
           (arr2.astype(np.uint8), "(c) × 2, 3, 4"),
           (arr3.astype(np.uint8), "(d) × 5, 3, 1"),
           (np.clip(arr3, 0, 255).astype(np.uint8), "(e) (d) com clip"),
           (ruido, "(f) aleatória"),
           (degrade, "(g) degradê")]
for ax, (im, tit) in zip(eixos, paineis):
    ax.imshow(im)
    sem_eixos(ax, tit)
salvar(fig, "fig04_imagens_com_arrays.png")


# ---------------------------------------------------------------------------
# Figura 11.5: contraste
# ---------------------------------------------------------------------------
fig, eixos = plt.subplots(1, 4, figsize=(14, 3.8), gridspec_kw={"width_ratios": [1.1, 1, 1, 1]})
x = np.arange(256)
for f, cor in [(0.5, AZUL), (1.0, CINZA), (2.0, VERMELHO)]:
    eixos[0].plot(x, np.clip(128 + f * (x - 128), 0, 255), color=cor, label=f"fator {f}")
eixos[0].set_xlabel("valor original")
eixos[0].set_ylabel("valor novo")
eixos[0].set_title("128 + fator·(x − 128), cortado em [0, 255]", fontsize=10)
eixos[0].legend()
for ax, f in zip(eixos[1:], [0.5, 1.0, 2.0]):
    ax.imshow(mudar_contraste(foto, f))
    sem_eixos(ax, f"fator {f}")
salvar(fig, "fig05_contraste.png")


# ---------------------------------------------------------------------------
# Figura 11.6: um passo da convolução (refeita; substitui convolutions_*.png das notas)
# ---------------------------------------------------------------------------
img5 = np.array([[10, 10, 10, 80, 80],
                 [10, 10, 10, 80, 80],
                 [10, 10, 10, 80, 80],
                 [10, 10, 10, 80, 80],
                 [10, 10, 10, 80, 80]])
lap = KERNELS["laplaciano"]
y0, x0 = 2, 2
roi = img5[y0 - 1:y0 + 2, x0 - 1:x0 + 2]
valor = int((roi * lap).sum())

fig, eixos = plt.subplots(1, 3, figsize=(12, 4.2), gridspec_kw={"width_ratios": [5, 3, 4]})
ax = eixos[0]
for i in range(5):
    for j in range(5):
        no_roi = abs(i - y0) <= 1 and abs(j - x0) <= 1
        ax.add_patch(Rectangle((j, 4 - i), 1, 1, facecolor="#fde3cf" if no_roi else "white",
                               edgecolor="black", lw=0.8))
        ax.text(j + 0.5, 4 - i + 0.5, img5[i, j], ha="center", va="center",
                fontweight="bold" if (i, j) == (y0, x0) else None)
ax.add_patch(Rectangle((x0 - 1, 4 - y0 - 1), 3, 3, fill=False, edgecolor=LARANJA, lw=3))
ax.set_xlim(-0.2, 5.2)
ax.set_ylim(-0.2, 5.2)
ax.set_aspect("equal")
sem_eixos(ax, "imagem f: vizinhança 3×3 do pixel (2, 2)")
ax = eixos[1]
for i in range(3):
    for j in range(3):
        ax.add_patch(Rectangle((j, 2 - i), 1, 1, facecolor="#dbe7fb", edgecolor="black", lw=0.8))
        ax.text(j + 0.5, 2 - i + 0.5, lap[i, j], ha="center", va="center")
ax.set_xlim(-0.2, 3.2)
ax.set_ylim(-1.2, 4.2)
ax.set_aspect("equal")
sem_eixos(ax, "kernel ω (laplaciano)")
ax = eixos[2]
termos = " + ".join(f"{k}·{v}" for k, v in zip(lap.ravel(), roi.ravel()) if k != 0)
ax.text(0.0, 0.62, "g(2, 2) = soma de ω · vizinhança", fontsize=11)
ax.text(0.0, 0.48, termos.replace("+ -", "− "), fontsize=9.5)
ax.text(0.0, 0.34, f"g(2, 2) = {valor}", fontsize=12, fontweight="bold", color=LARANJA)
ax.text(0.0, 0.14, "O kernel desliza para o próximo pixel\ne a conta se repete em toda a imagem.",
        fontsize=10, color=CINZA)
sem_eixos(ax)
ax.set_xlim(0, 1)
ax.set_ylim(0, 1)
salvar(fig, "fig06_um_passo_da_convolucao.png")


# ---------------------------------------------------------------------------
# Figura 11.7: o banco de kernels aplicado a uma foto
# ---------------------------------------------------------------------------
cinza = tons_de_cinza(foto)[::2, ::2]
nomes = list(KERNELS)
fig, eixos = plt.subplots(2, 4, figsize=(13, 7.6))
eixos = eixos.ravel()
eixos[0].imshow(cinza, cmap="gray", vmin=0, vmax=255)
sem_eixos(eixos[0], "original (cinza, 300×256)")
for ax, nome in zip(eixos[1:], nomes):
    ax.imshow(para_uint8(correlacao_lacos(cinza, KERNELS[nome])), cmap="gray", vmin=0, vmax=255)
    sem_eixos(ax, nome.replace("_", " "))
salvar(fig, "fig07_kernels.png")


# ---------------------------------------------------------------------------
# Figura 11.8: o visualizador em Tkinter (captura real)
# ---------------------------------------------------------------------------
if os.environ.get("DISPLAY"):
    sys.path.insert(0, str(AQUI.parents[1] / "ferramentas"))
    from captura_tk import capturar

    import visualizador_imagens as vis

    janela, estado = vis.montar_janela(DADOS / "grace_hopper.jpg", largura_max=300)

    def preparar():
        estado["imagem"] = vis.tons_de_cinza(estado["original"])
        vis.mostrar(estado)

    capturar(janela, FIG / "fig08_visualizador.png", preparar=preparar)
else:
    print("sem tela: fig08_visualizador.png não foi regenerada")
