"""Visualizador de imagens com filtros feitos em NumPy (Capítulo 11).

Uso, na pasta do capítulo:

    python programas/visualizador_imagens.py                  # abre dados/grace_hopper.jpg
    python programas/visualizador_imagens.py minha_foto.jpg   # abre outra imagem

As funções de processamento (tons_de_cinza, mudar_contraste, correlacao_*) não dependem da
janela e são testadas sem tela: python programas/visualizador_imagens.py --testar
"""
import sys
from pathlib import Path

import numpy as np

KERNELS = {
    "desfoque_pequeno": np.ones((7, 7)) / (7 * 7),
    "desfoque_grande": np.ones((21, 21)) / (21 * 21),
    "nitidez": np.array([[0, -1, 0],
                         [-1, 5, -1],
                         [0, -1, 0]]),
    "relevo": np.array([[-2, -1, 0],
                        [-1, 1, 1],
                        [0, 1, 2]]),
    "laplaciano": np.array([[0, 1, 0],
                            [1, -4, 1],
                            [0, 1, 0]]),
    "sobel_x": np.array([[-1, 0, 1],
                         [-2, 0, 2],
                         [-1, 0, 1]]),
    "sobel_y": np.array([[-1, -2, -1],
                         [0, 0, 0],
                         [1, 2, 1]]),
}


def tons_de_cinza(img):
    """Imagem RGB (altura, largura, 3) -> imagem em tons de cinza (altura, largura), uint8."""
    cinza = 0.299 * img[:, :, 0] + 0.587 * img[:, :, 1] + 0.114 * img[:, :, 2]
    return cinza.round().astype(np.uint8)


def mudar_contraste(img, fator):
    """Afasta (fator > 1) ou aproxima (fator < 1) cada valor do cinza médio 128."""
    nova = 128 + fator * (img.astype(float) - 128)
    return np.clip(nova, 0, 255).astype(np.uint8)


def para_uint8(x):
    """Corta em [0, 255] e converte para uint8, para poder mostrar como imagem."""
    return np.clip(x, 0, 255).astype(np.uint8)


def correlacao_lacos(img, kernel):
    """Aplica o kernel a uma imagem cinza com dois laços sobre os pixels (lento, didático)."""
    alt, larg = img.shape
    m = kernel.shape[0] // 2                       # meia largura do kernel
    borda = np.pad(img.astype(float), m, mode="edge")
    saida = np.zeros((alt, larg))
    for y in range(alt):
        for x in range(larg):
            vizinhanca = borda[y:y + 2 * m + 1, x:x + 2 * m + 1]
            saida[y, x] = (vizinhanca * kernel).sum()
    return saida


def correlacao_rapida(img, kernel):
    """Mesmo resultado, com laços sobre o kernel (poucos) em vez de sobre os pixels (muitos)."""
    alt, larg = img.shape
    m = kernel.shape[0] // 2
    borda = np.pad(img.astype(float), m, mode="edge")
    saida = np.zeros((alt, larg))
    for i in range(kernel.shape[0]):
        for j in range(kernel.shape[1]):
            saida += kernel[i, j] * borda[i:i + alt, j:j + larg]
    return saida


def bordas(img):
    """Realça as bordas de uma imagem colorida: cinza + laplaciano, em valor absoluto."""
    return para_uint8(np.abs(correlacao_rapida(tons_de_cinza(img), KERNELS["laplaciano"])) * 3)


def testar():
    img = np.array([[10, 10, 80], [10, 10, 80], [10, 10, 80]], dtype=np.uint8)
    assert (tons_de_cinza(np.full((2, 2, 3), 200, dtype=np.uint8)) == 200).all()  # pesos somam 1
    assert (mudar_contraste(np.array([0, 128, 255]), 2) == [0, 128, 255]).all()
    identidade = np.array([[0, 0, 0], [0, 1, 0], [0, 0, 0]])
    assert np.allclose(correlacao_lacos(img, identidade), img)
    for kernel in KERNELS.values():
        assert np.allclose(correlacao_lacos(img, kernel), correlacao_rapida(img, kernel))
    print("testes ok")


# ---------------------------------------------------------------------------
# Interface (Tkinter)
# ---------------------------------------------------------------------------
def mostrar(estado):
    """Põe estado["imagem"] no rótulo da janela, reduzida para caber na largura máxima."""
    from PIL import Image, ImageTk
    img = estado["imagem"]
    passo = max(1, -(-img.shape[1] // estado["largura_max"]))  # divisão arredondada para cima
    foto = ImageTk.PhotoImage(Image.fromarray(img[::passo, ::passo]))
    estado["rotulo"].config(image=foto)
    estado["foto"] = foto          # guarde a referência, senão a imagem some da janela


def montar_janela(caminho, largura_max=400):
    import tkinter as tk
    import matplotlib.pyplot as plt

    janela = tk.Tk()
    janela.title("Visualizador de imagens")
    original = plt.imread(caminho)[:, :, :3]
    estado = {"original": original, "imagem": original, "largura_max": largura_max}

    def aplicar(funcao):
        estado["imagem"] = funcao(estado["imagem"])
        mostrar(estado)

    def para_rgb(img):             # cinza (2D) -> RGB (3D), para os filtros de cor
        return img if img.ndim == 3 else np.stack([img] * 3, axis=2)

    botoes = tk.Frame(janela)
    botoes.pack(side="top", fill="x")
    acoes = [("Original", lambda img: estado["original"]),
             ("Cinza", lambda img: tons_de_cinza(para_rgb(img))),
             ("Girar 90°", lambda img: np.rot90(img, k=3)),
             ("Contraste +", lambda img: mudar_contraste(img, 1.5)),
             ("Bordas", lambda img: bordas(para_rgb(img)))]
    for texto, funcao in acoes:
        tk.Button(botoes, text=texto, command=lambda f=funcao: aplicar(f)).pack(side="left", padx=2, pady=4)
    estado["rotulo"] = tk.Label(janela)
    estado["rotulo"].pack(padx=6, pady=6)
    mostrar(estado)
    return janela, estado


if __name__ == "__main__":
    if "--testar" in sys.argv:
        testar()
    else:
        padrao = Path(__file__).resolve().parents[1] / "dados" / "grace_hopper.jpg"
        caminho = sys.argv[1] if len(sys.argv) > 1 else padrao
        janela, _ = montar_janela(caminho)
        janela.mainloop()
