"""
Gera todas as figuras do Capítulo 1 (Primeiros passos e a primeira janela com Tkinter).

Uso (da raiz do repositório, numa tela virtual):
  LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/01-primeiros-passos/gerar_figuras.py
Saída: pasta ./figuras/*.png

A Figura 1.1 é um diagrama desenhado com Matplotlib. As outras são capturas reais das janelas
Tkinter do texto (ferramentas/captura_tk.py), por isso o script precisa de uma tela (o Xvfb serve). As janelas
são montadas com o mesmo código mostrado no capítulo.
"""
import sys
import tkinter as tk
from pathlib import Path

import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch
from PIL import Image

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(RAIZ / "ferramentas"))
from captura_tk import capturar  # noqa: E402

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
})
AZUL, LARANJA, CINZA = "#2a6fdb", "#e8833a", "#666666"


def lado_a_lado(caminhos, destino, espaco=30):
    """Junta várias capturas numa só imagem, alinhadas pelo topo, com fundo branco."""
    imgs = [Image.open(c).convert("RGB") for c in caminhos]
    largura = sum(i.width for i in imgs) + espaco * (len(imgs) - 1)
    altura = max(i.height for i in imgs)
    tela = Image.new("RGB", (largura, altura), "white")
    x = 0
    for i in imgs:
        tela.paste(i, (x, 0))
        x += i.width + espaco
    tela.save(destino)
    for c in caminhos:
        Path(c).unlink()
    print("figura:", Path(destino).name)


# ---------------------------------------------------------------------------
# Figura 1.1: as etapas de um programa Tkinter
# ---------------------------------------------------------------------------
def fig_fluxo():
    etapas = [
        ("import tkinter as tk", "importar o módulo"),
        ("janela = tk.Tk()", "criar a janela"),
        ('janela.title("...")', "dar um título\n(opcional)"),
        ("tk.Label(janela, ...)", "criar os widgets"),
        ("rotulo.pack()", "posicioná-los\n(pack, grid, place)"),
        ("janela.mainloop()", "mostrar a janela e\nesperar o usuário"),
    ]
    fig, ax = plt.subplots(figsize=(11, 3.4))
    ax.set_xlim(0, 3)
    ax.set_ylim(0, 2)
    ax.axis("off")
    pos = [(0.5, 1.45), (1.5, 1.45), (2.5, 1.45), (2.5, 0.5), (1.5, 0.5), (0.5, 0.5)]
    for (x, y), (codigo, texto) in zip(pos, etapas):
        opcional = "opcional" in texto
        caixa = FancyBboxPatch((x - 0.42, y - 0.3), 0.84, 0.6, boxstyle="round,pad=0.02",
                               fc="#eef3fc", ec=AZUL, lw=1.5, ls="--" if opcional else "-")
        ax.add_patch(caixa)
        ax.text(x, y + 0.11, codigo, ha="center", va="center", family="monospace", fontsize=10.5)
        ax.text(x, y - 0.13, texto, ha="center", va="center", fontsize=10, color=CINZA)
    for (x0, y0), (x1, y1) in zip(pos[:-1], pos[1:]):
        if y0 == y1:
            a, b = (x0 + 0.44 * (1 if x1 > x0 else -1), y0), (x1 - 0.44 * (1 if x1 > x0 else -1), y1)
        else:
            a, b = (x0, y0 - 0.32), (x1, y1 + 0.32)
        ax.add_patch(FancyArrowPatch(a, b, arrowstyle="-|>", mutation_scale=16, color=LARANJA, lw=1.8))
    fig.savefig(FIG / "fig01_fluxo_tkinter.png", bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("figura: fig01_fluxo_tkinter.png")


# ---------------------------------------------------------------------------
# Capturas das janelas (o código é o do texto)
# ---------------------------------------------------------------------------
def fig_primeira_janela():
    janela = tk.Tk()
    janela.title("GUI")
    rotulo = tk.Label(janela, text="Meu primeiro programa de Python usando Tkinter!")
    rotulo.pack()
    capturar(janela, FIG / "fig02_primeira_janela.png")


def fig_vitrine():
    janela = tk.Tk()
    janela.title("Widgets")
    tk.Label(janela, text="Label: um texto fixo").pack(pady=2)
    tk.Button(janela, text="Button: um botão").pack(pady=2)
    entrada = tk.Entry(janela, width=30)
    entrada.insert(0, "Entry: uma linha de texto")
    entrada.pack(pady=2)
    texto = tk.Text(janela, width=30, height=3)
    texto.insert("1.0", "Text: várias linhas\nde texto,\ncomo um bloco de notas")
    texto.pack(pady=2)
    caixa = tk.Checkbutton(janela, text="Checkbutton: marcar ou não")
    caixa.select()
    caixa.pack(pady=2)
    tela = tk.Canvas(janela, width=240, height=90, bg="white")
    tela.create_rectangle(10, 10, 90, 80, fill="lightblue")
    tela.create_oval(110, 10, 180, 80, fill="orange")
    tela.create_line(190, 80, 230, 10, width=3)
    tela.pack(pady=2)
    quadro = tk.Frame(janela, bd=2, relief="groove")
    quadro.pack(pady=4)
    tk.Label(quadro, text="Frame: um quadro que agrupa").pack(side="left")
    tk.Button(quadro, text="OK").pack(side="left")
    capturar(janela, FIG / "fig03_widgets.png")


def fig_frames():
    janela = tk.Tk()
    janela.title("Frames")
    quadro_de_cima = tk.Frame(janela)
    quadro_de_cima.pack()
    quadro_de_baixo = tk.Frame(janela)
    quadro_de_baixo.pack(side="bottom")
    tk.Button(quadro_de_cima, text="Botão 1", fg="red").pack()
    tk.Button(quadro_de_cima, text="Botão 2", fg="green", bg="black").pack()
    tk.Button(quadro_de_baixo, text="Botão 3", fg="purple").pack(side="left")
    tk.Button(quadro_de_baixo, text="Botão 4", fg="orange").pack(side="left")
    capturar(janela, FIG / "fig04_frames.png")


def fig_grid():
    janela = tk.Tk()
    janela.title("GRID")
    janela.geometry("200x120")
    tk.Button(janela, text="00").grid(row=0, column=0)
    tk.Button(janela, text="01").grid(row=0, column=1)
    tk.Button(janela, text="10").grid(row=1, column=0)
    tk.Button(janela, text="11").grid(row=1, column=1)
    capturar(janela, FIG / "_grid_a.png")

    janela = tk.Tk()
    janela.title("Login")
    tk.Label(janela, text="Usuário").grid(row=0, column=0, sticky="w")
    tk.Entry(janela).grid(row=0, column=1)
    tk.Label(janela, text="Senha").grid(row=1, column=0, sticky="w")
    tk.Entry(janela, show="*").grid(row=1, column=1)
    tk.Checkbutton(janela, text="Manter conectado").grid(row=2, column=0, columnspan=2)
    capturar(janela, FIG / "_grid_b.png")
    lado_a_lado([FIG / "_grid_a.png", FIG / "_grid_b.png"], FIG / "fig05_grid.png")


def fig_textvariable():
    janela = tk.Tk()
    janela.title("StringVar")
    texto = tk.StringVar(janela, value="olá")
    tk.Label(janela, textvariable=texto).pack()
    tk.Entry(janela, textvariable=texto).pack()

    def digitar():
        texto.set("olá, Tkinter!")

    capturar(janela, FIG / "fig06_textvariable.png", preparar=digitar)


def fig_login():
    janela = tk.Tk()
    janela.title("Entrar")
    usuario = tk.StringVar(janela)
    lembrar = tk.BooleanVar(janela, value=False)
    mensagem = tk.StringVar(janela, value="Digite seu nome e clique em Entrar.")

    def entrar():
        if lembrar.get():
            mensagem.set(f"Bem-vindo, {usuario.get()}! Vou lembrar de você.")
        else:
            mensagem.set(f"Bem-vindo, {usuario.get()}!")

    tk.Label(janela, text="Usuário").grid(row=0, column=0, sticky="w")
    tk.Entry(janela, textvariable=usuario).grid(row=0, column=1)
    tk.Checkbutton(janela, text="Lembrar de mim", variable=lembrar).grid(
        row=1, column=0, columnspan=2, sticky="w")
    tk.Button(janela, text="Entrar", command=entrar).grid(row=2, column=0, columnspan=2)
    tk.Label(janela, textvariable=mensagem, fg="blue").grid(row=3, column=0, columnspan=2)

    def preencher_e_clicar():
        usuario.set("Ada")
        lembrar.set(True)
        entrar()

    capturar(janela, FIG / "fig07_login.png", preparar=preencher_e_clicar)


def fig_place():
    janela = tk.Tk()
    janela.title("place")
    quadro = tk.Frame(janela, width=200, height=150)
    quadro.pack()
    rotulo1 = tk.Label(quadro, text="Estou em (0, 0)", bg="red")
    rotulo1.place(x=0, y=0)
    rotulo2 = tk.Label(quadro, text="Estou em (75, 75)", bg="yellow")
    rotulo2.place(x=75, y=75)
    capturar(janela, FIG / "fig08_place.png")


if __name__ == "__main__":
    fig_fluxo()
    fig_primeira_janela()
    fig_vitrine()
    fig_frames()
    fig_grid()
    fig_textvariable()
    fig_login()
    fig_place()
