"""
Gera todas as figuras do Capítulo 5 (Aplicativo: conversor de temperatura).

Uso (na raiz do repositório, numa tela virtual, com o Tk de fontes modernas):
  LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/05-conversor-de-temperatura/gerar_figuras.py
Saída: pasta ./figuras/*.png

As janelas são capturas reais do programa programas/conversor.py (ferramentas/captura_tk.py,
requer tela); os gráficos são feitos com Matplotlib.
"""
import sys
import tkinter as tk
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(RAIZ / "ferramentas"))
sys.path.insert(0, str(AQUI / "programas"))

from captura_tk import capturar  # noqa: E402
from conversor import ZERO_ABSOLUTO_F, celsius_para_fahrenheit, criar_janela  # noqa: E402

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


def widgets(janela, classe):
    """Todos os widgets de uma classe (tk.Entry, tk.Button...) dentro da janela."""
    achados, pilha = [], [janela]
    while pilha:
        w = pilha.pop()
        if isinstance(w, classe):
            achados.append(w)
        pilha.extend(w.winfo_children())
    return achados


def janela_com_texto(texto):
    """Janela do conversor com `texto` digitado e o botão já clicado."""
    janela = criar_janela()

    def preparar():
        entrada = widgets(janela, tk.Entry)[0]
        entrada.insert(0, texto)
        widgets(janela, tk.Button)[0].invoke()

    return janela, preparar


# ---------------------------------------------------------------------------
# Capturas reais das janelas
# ---------------------------------------------------------------------------
janela, preparar = janela_com_texto("212")
capturar_limpo(janela, FIG / "fig01_janela_final.png", preparar=preparar)

# Passo 1: só a janela com o título (o mesmo código da Seção 5.4.1)
janela = tk.Tk()
janela.title("Conversor de temperatura")
janela.geometry("320x120")
capturar_limpo(janela, FIG / "fig04_janela_vazia.png")

# Passo 2: os widgets no lugar, antes do primeiro clique
capturar_limpo(criar_janela(), FIG / "fig05_janela_montada.png")

janela, preparar = janela_com_texto("abc")
capturar_limpo(janela, FIG / "fig06_entrada_invalida.png", preparar=preparar)


# ---------------------------------------------------------------------------
# Figura 2: o esboço da grade (ilustrativo)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(9, 3.2))
ax.set_xlim(0, 10)
ax.set_ylim(0, 3.6)
ax.axis("off")


def caixa(x, y, w, h, texto, cor, estilo="-", fonte=11, alinhamento="center"):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                fc=cor + "22", ec=cor, lw=1.6, ls=estilo))
    ax.text(x + w / 2, y + h / 2, texto, ha="center", va=alinhamento, fontsize=fonte)


caixa(0.1, 0.25, 9.8, 2.9, "", CINZA, estilo="--")
ax.text(0.25, 2.95, "janela (tk.Tk): grade com 1 linha e 3 colunas", fontsize=10, color=CINZA,
        va="center")
# coluna 0: o Frame com Entry e Label
caixa(0.4, 0.55, 4.2, 1.95, "", AZUL)
ax.text(0.55, 2.28, "coluna 0: quadro_entrada (Frame)", fontsize=9.5, color=AZUL, va="center")
caixa(0.65, 0.85, 2.3, 0.9, "entrada_temperatura\n(Entry)", AZUL, fonte=9.5)
caixa(3.15, 0.85, 1.2, 0.9, "℉\n(Label)", AZUL, fonte=9.5)
# coluna 1: o botão
caixa(5.0, 0.85, 1.4, 0.9, "→\n(Button)", LARANJA, fonte=9.5)
ax.text(5.7, 2.0, "coluna 1", fontsize=9.5, color=LARANJA, ha="center")
# coluna 2: o resultado
caixa(6.8, 0.85, 2.8, 0.9, "rotulo_resultado\n(Label: ℃)", VERDE, fonte=9.5)
ax.text(8.2, 2.0, "coluna 2", fontsize=9.5, color=VERDE, ha="center")
salvar(fig, "fig02_esboco_grade.png")


# ---------------------------------------------------------------------------
# Figura 3: a reta que liga as duas escalas (ilustrativo, da fórmula)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 4.6))
c = [-60 + i for i in range(171)]
ax.plot(c, [celsius_para_fahrenheit(x) for x in c], color=AZUL, lw=2,
        label=r"$F = \frac{9}{5}\,C + 32$")
ax.plot(c, c, color=CINZA, lw=1, ls="--", label="$F = C$")
pontos = [(-40, "as escalas se cruzam", (10, -28)), (0, "água congela", (-105, 8)),
          (37, "corpo humano", (-115, 10)), (100, "água ferve", (10, -34))]
for cel, nome, deslocamento in pontos:
    fah = celsius_para_fahrenheit(cel)
    ax.plot(cel, fah, "o", color=LARANJA, ms=7, zorder=3)
    ax.annotate(f"{nome}\n({cel} ℃ = {fah:g} ℉)".replace(".", ","), (cel, fah),
                xytext=deslocamento, textcoords="offset points", fontsize=9.5)
ax.set_xlabel("temperatura em graus Celsius (℃)")
ax.set_ylabel("temperatura em graus Fahrenheit (℉)")
ax.legend(loc="upper left")
salvar(fig, "fig03_reta_conversao.png")

print("zero absoluto em F:", ZERO_ABSOLUTO_F)
