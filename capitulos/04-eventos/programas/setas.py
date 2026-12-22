"""Move uma bola pelo quadro com as setas do teclado (Capítulo 4).

Rode no terminal, nesta pasta:  python setas.py
"""
import tkinter as tk

LARGURA, ALTURA = 300, 200
RAIO = 15
PASSO = 20


def mover(x, y, tecla):
    """Devolve a nova posição (x, y) do centro da bola depois de apertar `tecla`.

    Teclas que não são setas não mudam nada, e a bola não sai do quadro.
    """
    if tecla == "Left":
        x = x - PASSO
    elif tecla == "Right":
        x = x + PASSO
    elif tecla == "Up":
        y = y - PASSO       # no Canvas, o eixo y cresce para baixo
    elif tecla == "Down":
        y = y + PASSO
    x = min(max(x, RAIO), LARGURA - RAIO)
    y = min(max(y, RAIO), ALTURA - RAIO)
    return x, y


# ----- interface gráfica -----
janela = tk.Tk()
janela.title("Setas")
quadro = tk.Canvas(janela, width=LARGURA, height=ALTURA, bg="white")
quadro.pack(padx=5, pady=5)

x, y = LARGURA // 2, ALTURA // 2
bola = quadro.create_oval(x - RAIO, y - RAIO, x + RAIO, y + RAIO, fill="orange")


def seta(evento):
    global x, y
    x, y = mover(x, y, evento.keysym)
    quadro.coords(bola, x - RAIO, y - RAIO, x + RAIO, y + RAIO)


janela.bind("<Key>", seta)

janela.mainloop()
