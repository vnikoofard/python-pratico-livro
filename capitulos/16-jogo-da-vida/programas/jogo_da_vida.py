"""O Jogo da Vida de Conway (Capítulo 16).

Uso, no terminal, dentro da pasta programas/:

    python jogo_da_vida.py              # testes e a animação da arma de planadores
    python jogo_da_vida.py planador     # outro padrão: bloco, piscador, planador, gosper, sopa

Funções de contagem de vizinhos (com laço e vetorizada), a regra de Conway, a
classe JogoDaVida e a animação com Matplotlib.
"""
import sys

import numpy as np

# ---------------------------------------------------------------------------
# Padrões clássicos, desenhados como texto: "#" é uma célula viva
# ---------------------------------------------------------------------------
PADROES = {
    "bloco": ["##",
              "##"],
    "piscador": ["###"],
    "planador": [".#.",
                 "..#",
                 "###"],
    "gosper": ["........................#...........",
               "......................#.#...........",
               "............##......##............##",
               "...........#...#....##............##",
               "##........#.....#...##..............",
               "##........#...#.##....#.#...........",
               "..........#.....#.......#...........",
               "...........#...#....................",
               "............##......................"],
}


def padrao_de_texto(desenho):
    """Transforma uma lista de textos ("#" = viva) numa matriz de 0 e 1."""
    return np.array([[1 if c == "#" else 0 for c in linha] for linha in desenho])


# ---------------------------------------------------------------------------
# Contar vizinhos e aplicar a regra
# ---------------------------------------------------------------------------
def contar_vizinhos_laco(grade):
    """Número de vizinhos vivos de cada célula, com laços (bordas fixas)."""
    linhas, colunas = grade.shape
    vizinhos = np.zeros((linhas, colunas), dtype=int)
    for i in range(linhas):
        for j in range(colunas):
            total = 0
            for di in (-1, 0, 1):
                for dj in (-1, 0, 1):
                    if di == 0 and dj == 0:
                        continue                      # a própria célula não conta
                    ii, jj = i + di, j + dj
                    if 0 <= ii < linhas and 0 <= jj < colunas:
                        total += grade[ii, jj]
            vizinhos[i, j] = total
    return vizinhos


def contar_vizinhos(grade, periodica=False):
    """Número de vizinhos vivos de cada célula, somando 8 fatias deslocadas."""
    linhas, colunas = grade.shape
    modo = "wrap" if periodica else "constant"
    moldura = np.pad(grade, 1, mode=modo)
    vizinhos = np.zeros((linhas, colunas), dtype=int)
    for di in (-1, 0, 1):
        for dj in (-1, 0, 1):
            if di == 0 and dj == 0:
                continue
            vizinhos += moldura[1 + di:1 + di + linhas, 1 + dj:1 + dj + colunas]
    return vizinhos


def proxima_geracao(grade, vizinhos):
    """A regra de Conway: nasce com 3 vizinhos; sobrevive com 2 ou 3."""
    nasce = (grade == 0) & (vizinhos == 3)
    sobrevive = (grade == 1) & ((vizinhos == 2) | (vizinhos == 3))
    return (nasce | sobrevive).astype(int)


# ---------------------------------------------------------------------------
# A classe do tabuleiro
# ---------------------------------------------------------------------------
class JogoDaVida:
    """Um tabuleiro do Jogo da Vida."""

    def __init__(self, linhas, colunas, periodica=False):
        self.grade = np.zeros((linhas, colunas), dtype=int)
        self.periodica = periodica
        self.geracao = 0

    def adicionar(self, padrao, linha, coluna):
        """Copia um padrão (nome, lista de textos ou matriz) a partir de (linha, coluna)."""
        if isinstance(padrao, str):
            padrao = PADROES[padrao]
        p = padrao_de_texto(padrao) if isinstance(padrao, list) else np.asarray(padrao)
        altura, largura = p.shape
        self.grade[linha:linha + altura, coluna:coluna + largura] = p

    def passo(self):
        vizinhos = contar_vizinhos(self.grade, self.periodica)
        self.grade = proxima_geracao(self.grade, vizinhos)
        self.geracao += 1

    def avancar(self, n):
        for _ in range(n):
            self.passo()

    def populacao(self):
        return int(self.grade.sum())

    def __str__(self):
        return "\n".join("".join("█" if c else "·" for c in linha) for linha in self.grade)


# ---------------------------------------------------------------------------
# Testes
# ---------------------------------------------------------------------------
def testar():
    # o piscador tem período 2
    jogo = JogoDaVida(5, 5)
    jogo.adicionar("piscador", 2, 1)
    inicio = jogo.grade.copy()
    jogo.passo()
    assert not np.array_equal(jogo.grade, inicio)
    jogo.passo()
    assert np.array_equal(jogo.grade, inicio)
    # o bloco é estável
    jogo = JogoDaVida(4, 4)
    jogo.adicionar("bloco", 1, 1)
    inicio = jogo.grade.copy()
    jogo.passo()
    assert np.array_equal(jogo.grade, inicio)
    # o planador reaparece deslocado (1, 1) depois de 4 gerações
    jogo = JogoDaVida(10, 10)
    jogo.adicionar("planador", 1, 1)
    inicio = jogo.grade.copy()
    jogo.avancar(4)
    assert np.array_equal(jogo.grade, np.roll(inicio, (1, 1), axis=(0, 1)))
    # laço e fatias dão o mesmo resultado
    rng = np.random.default_rng(0)
    for _ in range(5):
        grade = rng.integers(0, 2, size=(12, 17))
        assert np.array_equal(contar_vizinhos_laco(grade), contar_vizinhos(grade))
    print("testes ok")


# ---------------------------------------------------------------------------
# Animação
# ---------------------------------------------------------------------------
def animar(jogo, geracoes=200, intervalo=80):
    """Cria a animação do tabuleiro com Matplotlib (devolve o objeto FuncAnimation)."""
    import matplotlib.pyplot as plt
    from matplotlib.animation import FuncAnimation

    fig, ax = plt.subplots(figsize=(7, 7 * jogo.grade.shape[0] / jogo.grade.shape[1]))
    imagem = ax.imshow(jogo.grade, cmap="binary", vmin=0, vmax=1)
    ax.set_axis_off()

    def atualizar(quadro):
        if quadro > 0:
            jogo.passo()
        imagem.set_data(jogo.grade)
        ax.set_title(f"geração {jogo.geracao}, população {jogo.populacao()}")
        return [imagem]

    return FuncAnimation(fig, atualizar, frames=geracoes, interval=intervalo)


if __name__ == "__main__":
    testar()
    escolha = sys.argv[1] if len(sys.argv) > 1 else "gosper"
    if escolha == "sopa":
        jogo = JogoDaVida(80, 80, periodica=True)
        jogo.grade = np.random.default_rng().integers(0, 2, size=(80, 80))
    else:
        jogo = JogoDaVida(50, 70, periodica=(escolha == "planador"))
        jogo.adicionar(escolha, 5, 5)
    import matplotlib.pyplot as plt
    animacao = animar(jogo)
    plt.show()
