"""Um quadro para desenhar com o mouse (Capítulo 4).

Mover o mouse mostra as coordenadas; arrastar com o botão esquerdo desenha;
o botão direito apaga tudo.

Rode no terminal, nesta pasta:  python quadro.py
"""
import tkinter as tk

janela = tk.Tk()
janela.title("Quadro")

posicao = tk.StringVar(value="mova o mouse sobre o quadro")
tk.Label(janela, textvariable=posicao).pack()
quadro = tk.Canvas(janela, width=360, height=240, bg="white")
quadro.pack(padx=5, pady=5)

ultimo = None   # último ponto desenhado (x, y), ou None se o botão está solto


def mostrar_posicao(evento):
    posicao.set(f"x = {evento.x}, y = {evento.y}")


def comecar(evento):
    global ultimo
    ultimo = (evento.x, evento.y)


def desenhar(evento):
    global ultimo
    if ultimo is not None:
        quadro.create_line(ultimo[0], ultimo[1], evento.x, evento.y, width=3, fill="navy")
    ultimo = (evento.x, evento.y)
    mostrar_posicao(evento)


def apagar(evento):
    quadro.delete("all")


quadro.bind("<Motion>", mostrar_posicao)
quadro.bind("<Button-1>", comecar)
quadro.bind("<B1-Motion>", desenhar)
quadro.bind("<Button-3>", apagar)

janela.mainloop()
