"""
Gera todas as figuras do Capítulo 4 (Eventos de mouse e teclado e caixas de alerta).

Uso (na raiz do repositório, numa tela virtual, com o Tk de fontes modernas):
  LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/04-eventos/gerar_figuras.py
Saída: pasta ./figuras/*.png

As figuras são capturas reais das janelas dos programas da pasta ./programas. Os programas
rodam sem entrar no mainloop; os cliques, os arrastos e as teclas são produzidos com
event_generate, que entrega ao Tkinter eventos iguais aos do mouse e do teclado, e as caixas
de alerta são fotografadas enquanto estão abertas e depois respondidas por código. A captura
usa ferramentas/captura_tk.py e precisa de uma tela.
"""
import math
import runpy
import sys
import tkinter as tk
from pathlib import Path

from PIL import Image, ImageDraw

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
FIG = AQUI / "figuras"
PROG = AQUI / "programas"
FIG.mkdir(exist_ok=True)
sys.path.insert(0, str(RAIZ / "ferramentas"))
from captura_tk import capturar, fotografar  # noqa: E402


def rodar_programa(nome, antes=None):
    """Executa programas/<nome> sem entrar no mainloop e devolve as variáveis do programa.

    `antes(janela)`, se dado, é chamado logo que a janela principal é criada.
    """
    mainloop_original, init_original = tk.Misc.mainloop, tk.Tk.__init__

    def init(self, *args, **kwargs):
        init_original(self, *args, **kwargs)
        if antes is not None:
            antes(self)

    tk.Misc.mainloop = lambda self, n=0: None
    tk.Tk.__init__ = init
    try:
        return runpy.run_path(str(PROG / nome))
    finally:
        tk.Misc.mainloop, tk.Tk.__init__ = mainloop_original, init_original


def aparar(caminho):
    """Torna transparente a margem que o gerenciador de janelas deixa em volta da captura
    (a região de cor uniforme ligada a cada canto, preta ou com o que havia atrás da janela)
    e corta a imagem rente à janela."""
    im = Image.open(caminho).convert("RGBA")
    for canto in [(0, 0), (im.width - 1, 0), (0, im.height - 1), (im.width - 1, im.height - 1)]:
        if im.getpixel(canto)[3] > 0:
            ImageDraw.floodfill(im, canto, (0, 0, 0, 0), thresh=8)
    im.crop(im.getchannel("A").getbbox()).save(caminho)


def capturar_aparado(janela, caminho, preparar=None):
    capturar(janela, caminho, preparar=preparar)
    aparar(caminho)


def lado_a_lado(arquivos, destino, espaco=30):
    imagens = [Image.open(FIG / a) for a in arquivos]
    junta = Image.new("RGBA", (sum(i.width for i in imagens) + espaco * (len(imagens) - 1),
                               max(i.height for i in imagens)), (0, 0, 0, 0))
    x = 0
    for im in imagens:
        junta.paste(im, (x, 0))
        x += im.width + espaco
    junta.save(FIG / destino)
    for a in arquivos:
        (FIG / a).unlink()
    print("figura:", destino)


# ---------------------------------------------------------------- mouse
def fig_cliques():
    g = rodar_programa("cliques.py")
    j = g["janela"]

    def clicar():
        j.event_generate("<Button-1>", x=40, y=60)
        j.event_generate("<Button-3>", x=250, y=150)
        j.event_generate("<Button-2>", x=160, y=100)
        j.event_generate("<Button-1>", x=300, y=20)

    capturar_aparado(j, FIG / "fig01_cliques.png", preparar=clicar)


def fig_quadro():
    g = rodar_programa("quadro.py")
    q = g["quadro"]

    def rabiscar():
        # uma senoide desenhada "arrastando" o mouse com o botão esquerdo apertado
        pontos = [(20 + 4 * k, int(120 - 70 * math.sin(k / 9))) for k in range(81)]
        q.event_generate("<Button-1>", x=pontos[0][0], y=pontos[0][1])
        for x, y in pontos[1:]:
            q.event_generate("<B1-Motion>", x=x, y=y)
        q.event_generate("<ButtonRelease-1>", x=pontos[-1][0], y=pontos[-1][1])

    capturar_aparado(g["janela"], FIG / "fig02_quadro.png", preparar=rabiscar)


# ---------------------------------------------------------------- teclado
def fig_teclado():
    g = rodar_programa("teclado.py")
    j = g["janela"]

    def digitar():
        j.focus_force()
        j.update()
        for tecla in ["P", "y", "space", "Return", "Up", "Shift_L", "Escape"]:
            j.event_generate("<KeyPress>", keysym=tecla)

    capturar_aparado(j, FIG / "fig03_teclado.png", preparar=digitar)


def fig_setas():
    g = rodar_programa("setas.py")
    j = g["janela"]

    def apertar():
        j.focus_force()
        j.update()
        for tecla in ["Right"] * 4 + ["Up"] * 2 + ["Left"]:
            j.event_generate("<KeyPress>", keysym=tecla)

    capturar_aparado(j, FIG / "fig04_setas.png", preparar=apertar)


# ---------------------------------------------------------------- caixas de alerta
def fig_alertas():
    """Fotografa a caixa de aviso e a pergunta (respondida com "Sim") e depois a janela."""
    fila = [("_aviso.png", "ok"), ("_pergunta.png", "yes")]

    def vigiar(janela):
        janela.update()   # sem a janela principal na tela, a primeira caixa não se desenha (Xvfb)
        vista = []   # a caixa já apareceu numa verificação anterior?

        def checar():
            if not fila:
                return
            caixa = ".__tk__messagebox"
            if janela.tk.call("winfo", "exists", caixa) and janela.tk.call("winfo", "viewable", caixa):
                if not vista:   # deixa a caixa se desenhar antes de fotografar
                    vista.append(True)
                else:
                    vista.clear()
                    nome, botao = fila.pop(0)
                    fotografar(janela, FIG / nome, caixa)
                    janela.tk.call(f"{caixa}.{botao}", "invoke")
            janela.after(300, checar)

        janela.after(800, checar)

    g = rodar_programa("alertas.py", antes=vigiar)
    lado_a_lado(["_aviso.png", "_pergunta.png"], "fig05_caixas.png")
    capturar_aparado(g["janela"], FIG / "fig06_resposta.png")


if __name__ == "__main__":
    fig_cliques()
    fig_quadro()
    fig_teclado()
    fig_setas()
    fig_alertas()
