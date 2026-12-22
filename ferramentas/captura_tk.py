"""Captura a imagem de uma janela Tkinter, para as figuras dos capítulos de interface.

Uso, dentro de um gerar_figuras.py:

    import sys; sys.path.insert(0, str(RAIZ / "ferramentas"))
    from captura_tk import capturar
    janela = tk.Tk(); ...                       # monte a interface
    capturar(janela, FIG / "fig01_janela.png")  # mostra, fotografa e fecha

e rode o script numa tela virtual, para as janelas não aparecerem no seu monitor:

    xvfb-run -a -s "-screen 0 1920x1080x24" python gerar_figuras.py

Requer o Xvfb (ou outra tela X: XWayland, variável DISPLAY) e o programa `import`, do
ImageMagick. Sem gerenciador de janelas (o caso do Xvfb), a janela não tem barra de
título; esta função desenha uma barra simples com o título real da janela, para que
todas as capturas do livro tenham o mesmo aspecto. As figuras ficam no repositório; o
CI não as regenera.
"""
import subprocess
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ALTURA_BARRA = 30
FONTE_BARRA = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def _branquear_cantos(img):
    """Pinta de branco os cantos pretos (transparentes) de uma moldura arredondada."""
    w, h = img.size
    for canto in [(0, 0), (w - 1, 0), (0, h - 1), (w - 1, h - 1)]:
        if img.getpixel(canto) == (0, 0, 0):
            ImageDraw.floodfill(img, canto, (255, 255, 255), thresh=40)
    return img


def _com_barra(img, titulo):
    """Acrescenta em cima da imagem uma barra de título cinza, com o título centralizado."""
    w, h = img.size
    nova = Image.new("RGB", (w, h + ALTURA_BARRA), (235, 235, 235))
    nova.paste(img, (0, ALTURA_BARRA))
    d = ImageDraw.Draw(nova)
    d.line([(0, ALTURA_BARRA - 1), (w, ALTURA_BARRA - 1)], fill=(200, 200, 200))
    try:
        fonte = ImageFont.truetype(FONTE_BARRA, 13)
    except OSError:
        fonte = ImageFont.load_default()
    botoes = d.textlength(titulo, font=fonte) + 2 * 75 <= w   # cabe o título com os botões?
    livre = w - (150 if botoes else 16)
    while titulo and d.textlength(titulo, font=fonte) > livre:   # janela estreita: corta o título
        titulo = titulo[:-2] + "…"
    d.text((w / 2, ALTURA_BARRA / 2), titulo, fill=(50, 50, 50), font=fonte, anchor="mm")
    for k in range(3 if botoes else 0):   # os três botões, à direita
        cx = w - 16 - 22 * k
        d.ellipse([cx - 6, ALTURA_BARRA / 2 - 6, cx + 6, ALTURA_BARRA / 2 + 6],
                  outline=(160, 160, 160), width=2)
    d.rectangle([0, 0, w - 1, h + ALTURA_BARRA - 1], outline=(170, 170, 170))
    return nova


def fotografar(janela, caminho, nome=None):
    """Salva em `caminho` a imagem de uma janela já visível, sem fechá-la.

    `nome` é o caminho Tk de uma janela de nível superior (por exemplo, a caixa de um
    messagebox, ".__tk__messagebox"); sem ele, fotografa a própria `janela`.
    """
    caminho = Path(caminho)
    nome = nome or str(janela)
    janela.update()
    moldura = int(janela.tk.call("wm", "frame", nome), 16)
    r = subprocess.run(["import", "-window", str(moldura), str(caminho)],
                       capture_output=True, text=True)
    if r.returncode != 0:
        print("falha ao capturar", caminho.name, r.stderr)
        return
    img = _branquear_cantos(Image.open(caminho).convert("RGB"))
    if img.height < int(janela.tk.call("winfo", "height", nome)) + 10:   # sem gerenciador de janelas
        img = _com_barra(img, janela.tk.call("wm", "title", nome))
    img.save(caminho)


def capturar(janela, caminho, espera_ms=700, preparar=None):
    """Mostra `janela`, chama `preparar()` (se houver), salva a imagem em `caminho` e fecha."""
    caminho = Path(caminho)

    def foto():
        if preparar is not None:
            preparar()
        janela.update()
        janela.after(150)
        fotografar(janela, caminho)
        janela.destroy()

    janela.after(espera_ms, foto)
    janela.mainloop()
    print("figura:", caminho.name)
