---
title: "16. O Jogo da Vida: autômatos celulares"
numbering:
  enumerator: "16.%s"
---

Em 1970, o matemático John Conway inventou um "jogo" sem jogadores. Um tabuleiro quadriculado, como uma folha de papel milimetrado, tem cada casa viva ou morta; a cada passo, todas as casas mudam ao mesmo tempo, seguindo duas regras curtas que só olham para as oito casas vizinhas. Ninguém joga: você escolhe o desenho inicial e observa. A coluna de Martin Gardner que apresentou o jogo [@gardner1970] fez dele uma febre entre matemáticos e programadores, e com razão: regras locais e simples produzem padrões que ficam parados, que piscam, que andam pelo tabuleiro e até que fabricam outros padrões. O Jogo da Vida é o exemplo mais conhecido de um **autômato celular**, um modelo usado em física, biologia e computação para estudar como comportamento complexo nasce de regras simples.

Este capítulo é um projeto que junta quase tudo o que veio antes. O tabuleiro é uma matriz do NumPy (Capítulo 11); a primeira versão do programa conta os vizinhos com laços `for` (Capítulos 2 e 3); a segunda troca os laços por operações com fatias de arrays e pela convolução do Capítulo 11, e fica centenas de vezes mais rápida. O tabuleiro vira uma classe (Capítulo 15), os padrões clássicos viram testes automáticos, e o Matplotlib anima a evolução. O capítulo termina com sugestões de para onde ir depois deste livro.

:::{important} Neste capítulo você vai aprender a:
1. enunciar as regras de Conway e prever à mão a geração seguinte de um padrão pequeno;
2. contar os vizinhos de cada célula com laços e, depois, sem laços, com fatias deslocadas ou com uma convolução, e conferir que as versões concordam;
3. organizar a simulação numa classe `JogoDaVida` e escrever testes com os padrões clássicos (bloco, piscador, planador);
4. distinguir bordas fixas de bordas periódicas e ver o efeito de cada uma;
5. animar uma simulação com `matplotlib.animation`.
:::

(sec-c16-1)=
## 16.1 As regras

O tabuleiro é uma grade de **células**, cada uma **viva** (1) ou **morta** (0). Os **vizinhos** de uma célula são as oito células que a cercam: as quatro dos lados e as quatro das diagonais (painel da esquerda da Figura [%s](#fig-c16-1)). O tempo anda em passos, as **gerações**. Para passar de uma geração à seguinte, conta-se, para cada célula, quantas vizinhas estão vivas, e aplica-se a regra:

* uma célula **morta** com exatamente **3** vizinhas vivas **nasce** (fica viva);
* uma célula **viva** com **2 ou 3** vizinhas vivas **sobrevive**;
* em todos os outros casos, a célula fica (ou continua) morta: uma célula viva com 0 ou 1 vizinha morre de solidão; com 4 ou mais, de superpopulação.

O detalhe decisivo é que **todas as células mudam ao mesmo tempo**: a contagem de vizinhos é feita toda na geração atual, e só depois o tabuleiro inteiro é trocado pelo novo. As regras são **determinísticas**: o mesmo desenho inicial dá sempre a mesma história.

:::{figure} figuras/fig01_regras.png
:label: fig-c16-1
:width: 100%

A vizinhança de uma célula (as oito casas em azul) e quatro aplicações da regra à célula central, destacada (preto = viva). Uma morta com 3 vizinhas nasce; uma viva com 2 (ou 3) sobrevive; uma viva com 1 ou com 4 morre (ilustrativo).
:::

(sec-c16-2)=
## 16.2 O tabuleiro como matriz

Uma grade de zeros e uns é exatamente uma matriz do NumPy de números inteiros. Para não digitar zeros e uns, desenhamos os padrões como listas de textos, com `#` para as células vivas, e uma função transforma o desenho em matriz com uma *list comprehension* dupla (Capítulo 3). Outra função mostra a matriz com caracteres, para conferir a olho:

```python
import numpy as np


def padrao_de_texto(desenho):
    """Transforma uma lista de textos ("#" = viva) numa matriz de 0 e 1."""
    return np.array([[1 if c == "#" else 0 for c in linha] for linha in desenho])


def mostrar(grade):
    for linha in grade:
        print("".join("█" if c else "·" for c in linha))


grade = np.zeros((5, 5), dtype=int)
grade[2:3, 1:4] = padrao_de_texto(["###"])     # três vivas em linha, no meio
mostrar(grade)
```

```text
·····
·····
·███·
·····
·····
```

A atribuição `grade[2:3, 1:4] = ...` copia o padrão para a região da linha 2, colunas 1 a 3, com as fatias de arrays do Capítulo 11. Esse padrão de três células em linha se chama **piscador**, por um motivo que vamos ver já.

(sec-c16-3)=
## 16.3 Contar os vizinhos com laços

A tradução mais direta das regras é percorrer o tabuleiro célula a célula e, para cada uma, somar as oito vizinhas. Os deslocamentos `di` e `dj` valem $-1$, $0$ ou $1$ e apontam para as nove casas do quadrado $3\times3$ em volta da célula; a combinação `di == 0 and dj == 0` é a própria célula, que não conta. Nas bordas, algumas vizinhas cairiam fora do tabuleiro; por enquanto, as células de fora contam como mortas (as **bordas fixas**; a [Seção 16.7](#sec-c16-7) trata da alternativa).

```python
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


print(contar_vizinhos_laco(grade))
```

```text
[[0 0 0 0 0]
 [1 2 3 2 1]
 [1 1 2 1 1]
 [1 2 3 2 1]
 [0 0 0 0 0]]
```

Confira na matriz: a célula do meio do piscador (linha 2, coluna 2) tem 2 vizinhas vivas, e as duas pontas têm 1. Acima e abaixo do meio, as células mortas (1, 2) e (3, 2) têm 3 vizinhas.

Com a matriz de vizinhos pronta, a regra inteira se escreve com as comparações elemento a elemento do NumPy, sem nenhum laço. Cada comparação produz um array de `True` e `False`; `&` ("e") e `|` ("ou") os combinam elemento a elemento, e `.astype(int)` transforma o resultado de volta em zeros e uns:

```python
def proxima_geracao(grade, vizinhos):
    """A regra de Conway: nasce com 3 vizinhos; sobrevive com 2 ou 3."""
    nasce = (grade == 0) & (vizinhos == 3)
    sobrevive = (grade == 1) & ((vizinhos == 2) | (vizinhos == 3))
    return (nasce | sobrevive).astype(int)


grade1 = proxima_geracao(grade, contar_vizinhos_laco(grade))
mostrar(grade1)
```

```text
·····
··█··
··█··
··█··
·····
```

O meio sobrevive (2 vizinhas), as pontas morrem (1 vizinha), e as células acima e abaixo do meio nascem (3 vizinhas): a linha horizontal virou vertical. Aplicada de novo, a regra a faz voltar a horizontal. É por isso que se chama piscador.

:::{warning} Erro comum: `and` e `or` com arrays
É natural escrever a regra com as palavras do Capítulo 2:

```python
vizinhos = contar_vizinhos_laco(grade)
nasce = (grade == 0) and (vizinhos == 3)
```

```text
Traceback (most recent call last):
  ...
ValueError: The truth value of an array with more than one element is ambiguous. Use a.any() or a.all()
```

`and` e `or` perguntam se **um** valor é verdadeiro, e um array com 25 valores não é nem verdadeiro nem falso; o NumPy se recusa a adivinhar. **Correção:** com arrays, use `&` no lugar de `and`, `|` no lugar de `or` e `~` no lugar de `not`, e ponha **parênteses em volta de cada comparação**. Sem eles, `grade == 0 & vizinhos == 3` é lido como `grade == (0 & vizinhos) == 3`, porque o `&` tem precedência maior que o `==`, e o resultado é o mesmo `ValueError`.
:::

:::{warning} Erro comum: mudar o tabuleiro enquanto conta
Um primeiro programa costuma aplicar a regra a cada célula **assim que** conta os seus vizinhos, escrevendo o resultado no próprio tabuleiro:

```python
def passo_no_lugar(grade):
    for i in range(grade.shape[0]):
        for j in range(grade.shape[1]):
            v = grade[max(i - 1, 0):i + 2, max(j - 1, 0):j + 2].sum() - grade[i, j]
            if grade[i, j] == 1 and v not in (2, 3):
                grade[i, j] = 0
            elif grade[i, j] == 0 and v == 3:
                grade[i, j] = 1
    return grade


mostrar(passo_no_lugar(grade.copy()))
```

```text
·····
··██·
·█·█·
·····
·····
```

O Python não reclama, mas o piscador virou outra coisa. Quando o laço chega a uma célula, as vizinhas de cima e da esquerda já foram trocadas pelos valores da geração **seguinte**, e a contagem mistura duas gerações. **Correção:** conte todos os vizinhos primeiro, numa matriz separada, e só depois monte o tabuleiro novo, como fazem `contar_vizinhos_laco` e `proxima_geracao`.
:::

(sec-c16-4)=
## 16.4 Contar sem laços: fatias deslocadas e convolução

Os quatro laços encaixados de `contar_vizinhos_laco` fazem, num tabuleiro de $n \times n$ células, $8n^2$ somas, uma de cada vez, todas escritas em Python. Há uma forma de fazer as mesmas somas com **oito** operações do NumPy, cada uma sobre o tabuleiro inteiro.

A ideia: o número de vizinhas vivas de todas as células é a soma de oito cópias do tabuleiro, cada uma **deslocada** de uma casa numa das oito direções. A cópia deslocada uma casa para baixo, por exemplo, põe em cada posição o valor da célula de cima. Para que as cópias deslocadas tenham o mesmo tamanho do tabuleiro, primeiro cercamos o tabuleiro com uma moldura de zeros de uma casa de largura, com `np.pad`, e depois cortamos oito janelas $n\times n$ da matriz emoldurada, cada uma deslocada de `(di, dj)`:

```python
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
```

Ainda há dois laços, mas eles dão só nove voltas (oito somas), não importa o tamanho do tabuleiro; o trabalho pesado, somar matrizes inteiras, fica com o NumPy, que o faz em código compilado. O parâmetro `periodica` muda o tipo de moldura e é o assunto da [Seção 16.7](#sec-c16-7); com o valor padrão, `False`, a moldura é de zeros (`mode="constant"`), e as bordas são fixas, como na versão com laços.

Somar as oito vizinhas com pesos iguais a 1 e a própria célula com peso 0 é exatamente uma **convolução** com o núcleo (*kernel*) $3\times3$ abaixo, a mesma operação com que o Capítulo 11 borrou e realçou imagens. A função `convolve2d`, do módulo `scipy.signal`, faz a conta; com `mode="same"` a saída tem o tamanho da entrada, e a borda é preenchida com zeros. As três versões precisam dar o mesmo resultado, e o primeiro teste que se escreve é esse:

```python
from scipy.signal import convolve2d

NUCLEO = np.array([[1, 1, 1],
                   [1, 0, 1],
                   [1, 1, 1]])

rng = np.random.default_rng(0)
teste = rng.integers(0, 2, size=(50, 80))       # um tabuleiro aleatório
v_laco = contar_vizinhos_laco(teste)
print(np.array_equal(v_laco, contar_vizinhos(teste)),
      np.array_equal(v_laco, convolve2d(teste, NUCLEO, mode="same")))
```

```text
True True
```

A Figura [%s](#fig-c16-2) mede o tempo de cada versão. Com laços, o tempo cresce com o número de células, $n^2$, e um tabuleiro de $256\times256$ leva mais de um décimo de segundo **por geração**: uma animação de mil gerações levaria minutos. Nesse tamanho, as fatias deslocadas são de 300 a 350 vezes mais rápidas que os laços, e a convolução, cerca de 70 vezes. As fatias ganham na maior parte dos tamanhos porque fazem só as oito somas necessárias, enquanto a convolução genérica multiplica e soma os nove pesos do núcleo, inclusive o zero do centro; para núcleos maiores (como os borrões do Capítulo 11), a convolução é a ferramenta certa.

:::{figure} figuras/fig02_tempos.png
:label: fig-c16-2
:width: 85%

Tempo para contar os vizinhos de um tabuleiro aleatório de $n\times n$ células, em escala log-log: laços em Python (até $n = 256$), fatias deslocadas com `np.pad` e convolução com `scipy.signal.convolve2d`. Os valores absolutos dependem do computador; a distância de duas ordens de grandeza entre os laços e o NumPy, não.
:::

(sec-c16-5)=
## 16.5 Uma classe para o tabuleiro

Até aqui, o estado do jogo (a matriz) e as funções que o mudam estão soltos. Com o Capítulo 15, o caminho natural é uma classe: o objeto guarda a grade, o tipo de borda e o número da geração, e sabe dar um passo, avançar várias gerações, contar a população e se mostrar. Os padrões ficam num dicionário de desenhos, e o método `adicionar` aceita o nome de um padrão ou um desenho novo:

```python
PADROES = {
    "bloco": ["##",
              "##"],
    "piscador": ["###"],
    "planador": [".#.",
                 "..#",
                 "###"],
}


class JogoDaVida:
    """Um tabuleiro do Jogo da Vida."""

    def __init__(self, linhas, colunas, periodica=False):
        self.grade = np.zeros((linhas, colunas), dtype=int)
        self.periodica = periodica
        self.geracao = 0

    def adicionar(self, padrao, linha, coluna):
        """Copia um padrão (nome ou lista de textos) a partir de (linha, coluna)."""
        if isinstance(padrao, str):
            padrao = PADROES[padrao]
        p = padrao_de_texto(padrao)
        self.grade[linha:linha + p.shape[0], coluna:coluna + p.shape[1]] = p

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
```

Repare em `passo`: a contagem dos vizinhos usa a grade inteira da geração atual, e só depois `self.grade` passa a apontar para a matriz nova, o que evita o erro de mudar o tabuleiro enquanto conta. O uso fica curto:

```python
jogo = JogoDaVida(6, 6)
jogo.adicionar("planador", 0, 0)
jogo.avancar(4)
print(jogo)
print("geração", jogo.geracao, "população", jogo.populacao())
```

```text
······
··█···
···█··
·███··
······
······
geração 4 população 5
```

O planador começou no canto de cima, à esquerda (o desenho de `PADROES`), e quatro gerações depois está com a mesma forma, uma casa para baixo e uma para a direita. A versão completa da classe, com as funções de contagem, os padrões, os testes e a animação, está em `programas/jogo_da_vida.py`.

(sec-c16-6)=
## 16.6 Padrões clássicos

Logo depois da publicação de @gardner1970, centenas de pessoas passaram a procurar, à mão e depois em computadores, padrões com comportamentos especiais. Os mais simples se classificam assim:

* **vidas paradas** (*still lifes*) não mudam: o **bloco**, um quadrado $2\times2$, é a mais simples. Cada célula viva do bloco tem 3 vizinhas e sobrevive; nenhuma célula morta em volta tem 3 vizinhas;
* **osciladores** repetem-se depois de um certo número de gerações, o **período**: o **piscador** tem período 2;
* **naves** (*spaceships*) repetem a forma num lugar deslocado: o **planador** (*glider*) reaparece igual, uma casa na diagonal adiante, a cada 4 gerações. Ele "anda" a um quarto de casa por geração na diagonal.

A Figura [%s](#fig-c16-3) mostra os três ao longo de quatro gerações. Vale a pena conferir à mão a passagem da geração 0 para a 1 do planador, contando as vizinhas de cada célula.

:::{figure} figuras/fig03_padroes.png
:label: fig-c16-3
:width: 90%

Os três padrões mais simples nas gerações 0 a 4: o bloco não muda; o piscador alterna entre horizontal e vertical (período 2); o planador passa por quatro formas e, na geração 4, está de novo com a forma inicial, deslocado de uma linha e uma coluna.
:::

Na mesma coluna de 1970, Conway ofereceu um prêmio a quem mostrasse um padrão cuja população crescesse sem limite. O prêmio foi ganho no mesmo ano por uma equipe do MIT liderada por Bill Gosper, com a **arma de planadores** (*glider gun*): um padrão de 36 células que oscila com período 30 e, a cada ciclo, solta um planador novo. No programa do capítulo, este desenho é a entrada `"gosper"` do dicionário `PADROES`:

```text
........................#...........
......................#.#...........
............##......##............##
...........#...#....##............##
##........#.....#...##..............
##........#...#.##....#.#...........
..........#.....#.......#...........
...........#...#....................
............##......................
```

A Figura [%s](#fig-c16-4) mostra a arma em três momentos, e a Figura [%s](#fig-c16-5), à esquerda, a sua população: ela cresce, em média, 5 células (um planador) a cada 30 gerações, de 36 para 86 em 300 gerações, sem parar enquanto houver espaço no tabuleiro. À direita, um contraste: uma "sopa" aleatória de $100\times100$ células, metade vivas, perde a maior parte da população nas primeiras centenas de gerações, oscila por um bom tempo e, a partir da geração 1217, estaciona em 325 células, um conjunto de vidas paradas e osciladores espalhados.

:::{figure} figuras/fig04_gosper.png
:label: fig-c16-4
:width: 100%

A arma de planadores de Gosper num tabuleiro de $40\times60$, nas gerações 0, 60 e 120. A cada 30 gerações um planador novo sai da arma e segue em diagonal, para baixo e para a direita; a população cresce 5 células por planador.
:::

:::{figure} figuras/fig05_populacao.png
:label: fig-c16-5
:width: 100%

Número de células vivas ao longo do tempo. À esquerda, a arma de Gosper num tabuleiro grande o bastante para que nenhum planador chegue à borda em 300 gerações: a população cresce sem limite, com a oscilação interna da arma por cima. À direita, uma sopa aleatória (bordas periódicas, escala logarítmica): depois de um transiente de 1217 gerações, sobra um padrão estável de 325 células.
:::

(sec-c16-6-1)=
### 16.6.1 Os padrões viram testes

Os padrões clássicos têm comportamentos conhecidos com exatidão, e por isso são testes perfeitos para o programa: se o bloco mudar, se o piscador não voltar em 2 gerações ou se o planador não reaparecer deslocado, há um erro em algum lugar. Com o `assert` e a função `np.array_equal`, que diz se duas matrizes são iguais elemento a elemento:

```python
# o bloco é estável
jogo = JogoDaVida(4, 4)
jogo.adicionar("bloco", 1, 1)
inicio = jogo.grade.copy()
jogo.passo()
assert np.array_equal(jogo.grade, inicio)

# o piscador tem período 2: muda numa geração e volta na seguinte
jogo = JogoDaVida(5, 5)
jogo.adicionar("piscador", 2, 1)
inicio = jogo.grade.copy()
jogo.passo()
assert not np.array_equal(jogo.grade, inicio)
jogo.passo()
assert np.array_equal(jogo.grade, inicio)

# o planador reaparece deslocado (1, 1) depois de 4 gerações
jogo = JogoDaVida(10, 10)
jogo.adicionar("planador", 1, 1)
inicio = jogo.grade.copy()
jogo.avancar(4)
assert np.array_equal(jogo.grade, np.roll(inicio, (1, 1), axis=(0, 1)))
print("testes ok")
```

```text
testes ok
```

Dois detalhes. O `.copy()` é necessário: sem ele, `inicio` seria outro nome para o mesmo array, e o teste compararia a grade com ela mesma. E `np.roll(inicio, (1, 1), axis=(0, 1))` desloca a matriz uma linha para baixo e uma coluna para a direita, que é onde o planador deve estar; como ele começou longe das bordas, o deslocamento não leva nenhuma célula viva para fora. Junto com o teste da [Seção 16.4](#sec-c16-4) (laço, fatias e convolução concordam), esses três testes ficam na função `testar()` do programa, que roda toda vez que ele é executado.

(sec-c16-7)=
## 16.7 Bordas fixas e periódicas

Um tabuleiro de computador é finito, e as regras precisam dizer o que há do lado de fora. Há duas escolhas comuns:

* **bordas fixas:** tudo o que está fora do tabuleiro é morto e continua morto. É a moldura de zeros de `np.pad(grade, 1, mode="constant")`;
* **bordas periódicas:** o tabuleiro se fecha sobre si mesmo; a vizinha de cima de uma célula da primeira linha é a célula da última linha, e a vizinha à direita da última coluna é a primeira coluna. É o que faz `np.pad(grade, 1, mode="wrap")`: a moldura é preenchida com cópias da linha e da coluna do lado oposto. A superfície resultante é um **toro** (a forma de uma boia), sem bordas. Na convolução, o mesmo efeito vem de `convolve2d(..., boundary="wrap")`.

A Figura [%s](#fig-c16-6) mostra a diferença com um planador num tabuleiro de $8\times8$. Com bordas fixas, ele chega ao canto de baixo, à direita, perde as células que "sairiam" do tabuleiro e se transforma num bloco, que fica ali para sempre. Com bordas periódicas, ele atravessa a borda, reaparece no lado oposto e, depois de $4 \times 8 = 32$ gerações, volta exatamente à posição inicial:

```python
toro = JogoDaVida(8, 8, periodica=True)
toro.adicionar("planador", 0, 0)
inicio = toro.grade.copy()
toro.avancar(32)
print(np.array_equal(toro.grade, inicio))
```

```text
True
```

:::{figure} figuras/fig06_bordas.png
:label: fig-c16-6
:width: 100%

Um planador num tabuleiro de $8\times8$. Em cima, com bordas fixas: ao chegar ao canto, ele vira um bloco (geração 24) e para. Embaixo, com bordas periódicas: ele atravessa as bordas (geração 24, dividido entre os quatro cantos) e, na geração 32, está de volta à posição inicial.
:::

Nenhuma das duas escolhas reproduz o tabuleiro infinito de Conway. Bordas periódicas são as preferidas em simulações, porque nenhuma célula é especial (todas têm oito vizinhas de verdade), como na sopa aleatória da Figura [%s](#fig-c16-5). Bordas fixas são mais fáceis de entender e servem quando o tabuleiro é grande o bastante para que nada importante chegue perto da borda, como no gráfico da arma de Gosper. Em qualquer caso, olhe para as bordas antes de confiar num resultado.

(sec-c16-8)=
## 16.8 A animação

Uma sequência de figuras paradas, como as deste capítulo, mostra algumas gerações; uma animação mostra o jogo como ele é. O módulo `matplotlib.animation` tem a classe `FuncAnimation`, que chama uma função sua para cada quadro. A receita tem três passos: desenhar o primeiro quadro e guardar o objeto da imagem; escrever uma função que atualiza esse objeto; e criar a animação. Aqui usamos a classe do programa do capítulo, que já traz a arma de Gosper entre os padrões:

```python
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML
from jogo_da_vida import JogoDaVida

jogo = JogoDaVida(40, 60)
jogo.adicionar("gosper", 1, 1)

fig, ax = plt.subplots(figsize=(6, 4))
imagem = ax.imshow(jogo.grade, cmap="binary", vmin=0, vmax=1)
ax.set_axis_off()


def atualizar(quadro):
    jogo.passo()
    imagem.set_data(jogo.grade)
    ax.set_title(f"geração {jogo.geracao}, população {jogo.populacao()}")
    return [imagem]


animacao = FuncAnimation(fig, atualizar, frames=120, interval=80)
plt.close(fig)                      # evita mostrar também a figura parada
HTML(animacao.to_jshtml())
```

`imshow` desenha a matriz como uma imagem, com `cmap="binary"` (0 branco, 1 preto); `vmin=0, vmax=1` fixam a escala de cores, para que ela não seja recalculada a partir do primeiro quadro. A função `atualizar` recebe o número do quadro (aqui não usado), avança uma geração e troca os dados da imagem com `set_data`, em vez de desenhar uma figura nova a cada passo. `frames=120` pede 120 quadros, e `interval=80` põe 80 milissegundos entre eles.

No Jupyter, `animacao.to_jshtml()` transforma a animação numa página com botões de tocar, pausar e avançar quadro a quadro, que `HTML(...)` mostra no caderno (e no site do livro). Num programa rodado no terminal, troque as duas últimas linhas por `plt.show()`, que abre uma janela com a animação; é o que faz `programas/jogo_da_vida.py`. Para guardar a animação num arquivo, há `animacao.save("vida.gif")`.

(sec-c16-9)=
## 16.9 Para onde ir depois

O Jogo da Vida é uma porta de entrada para um assunto grande. @berlekamp1982 (vol. 2, cap. 25) contam, pelas mãos do próprio Conway, como padrões do jogo podem ser combinados para fazer contas, a ponto de o jogo ser capaz, em princípio, de executar qualquer programa. @wolfram2002 estuda sistematicamente os **autômatos celulares elementares**, numa só linha de células, com regras que cabem num número de 0 a 255; a regra 30 produz uma sequência tão irregular que já foi usada como gerador de números aleatórios. Variações do jogo são exercícios naturais para o código deste capítulo: outras regras de nascimento e sobrevivência (a regra de Conway, nessa notação, é B3/S23), vizinhanças diferentes, mais de dois estados, ou células que vivem num tabuleiro hexagonal. Modelos do mesmo tipo descrevem incêndios florestais, epidemias, tráfego e a formação de padrões na pele de animais.

Do lado da programação, três caminhos seguem diretamente do que você fez neste livro:

* **Testes e versões.** Os `assert` dos cadernos são o começo; a biblioteca `pytest` encontra e roda sozinha todos os testes de um projeto, e o **Git** guarda o histórico de cada mudança no código. Os dois juntos são o mínimo de qualquer projeto que dure mais de uma semana.
* **Programas maiores.** Classes, módulos e pacotes, tratados com profundidade em @ramalho2022; dicas de tipo (*type hints*), que documentam o que cada função recebe e devolve; e interfaces gráficas mais completas que o Tkinter, quando o projeto pedir.
* **Computação científica e dados.** Para simulações maiores, as mesmas ideias de vetorização deste capítulo e do Capítulo 11, e ferramentas que compilam laços em Python para código de máquina. Para dados, @mckinney2022 e @vanderplas2016 continuam de onde os Capítulos 13 e 14 pararam.

O melhor próximo passo, porém, é um projeto seu: um problema de uma disciplina, do estágio ou de um interesse pessoal, resolvido com as ferramentas deste livro, com testes desde o começo.

:::{tip} Ideia-chave
Regras locais e simples, aplicadas a todas as células ao mesmo tempo, geram comportamento global complexo (padrões parados, osciladores, naves, armas). Para simular esse tipo de sistema: guarde o estado numa matriz, calcule a geração seguinte a partir de uma cópia inteira da atual, troque laços por operações sobre arrays inteiros e use os casos de resposta conhecida como testes.
:::

(sec-c16-10)=
## 16.10 Prática computacional

O caderno deste capítulo (`pratica.ipynb`, com o programa em `programas/jogo_da_vida.py`) refaz o capítulo e propõe as seguintes tarefas:

1. **As regras à mão e no computador:** prever a geração seguinte de pequenos padrões e conferir com `contar_vizinhos_laco` e `proxima_geracao`.
2. **Vetorização:** conferir que laço, fatias e convolução concordam, com bordas fixas e periódicas, e medir o tempo de cada versão.
3. **A classe `JogoDaVida`** e os testes com bloco, piscador e planador; um teste novo para o período da arma de Gosper.
4. **Bordas:** o planador num tabuleiro fixo e num periódico; a sopa aleatória e a sua população.
5. **A animação** com `FuncAnimation` e `to_jshtml`.

:::{note} Trabalhando com um assistente de programação
O Jogo da Vida é um exercício clássico, e um assistente escreve uma versão em segundos. Escreva antes os testes da [Seção 16.6.1](#sec-c16-6-1) (bloco estável, piscador de período 2, planador deslocado (1, 1) em 4 gerações) e o teste de concordância entre a versão com laços e a vetorizada, com bordas fixas **e** periódicas. Erros típicos dos assistentes neste assunto: atualizar o tabuleiro no lugar enquanto conta os vizinhos; contar a própria célula como vizinha (somar o quadrado $3\times3$ inteiro sem descontar o centro); usar `np.roll` para contar vizinhos e chamar o resultado de "bordas fixas" (o `np.roll` dá a volta no tabuleiro, ou seja, bordas **periódicas**); usar `and` no lugar de `&`; e, na animação, esquecer `vmin` e `vmax` no `imshow`, o que faz a primeira imagem sair toda de uma cor.
:::

## Resumo do capítulo

1. O Jogo da Vida de Conway é um autômato celular: uma grade de células vivas ou mortas, atualizadas todas ao mesmo tempo. Uma célula morta com 3 vizinhas vivas nasce; uma viva com 2 ou 3 sobrevive; as outras morrem ou continuam mortas.
2. O tabuleiro é uma matriz do NumPy. A geração seguinte se calcula em duas etapas: contar os vizinhos de todas as células na geração atual, e só depois aplicar a regra. Atualizar no lugar mistura gerações e dá resultados errados.
3. A regra cabe numa linha com comparações elemento a elemento e `&`, `|` (nunca `and`, `or` com arrays), entre parênteses.
4. Contar vizinhos com laços em Python é claro e lento; somar oito fatias deslocadas de uma matriz emoldurada (`np.pad`), ou fazer a convolução com o núcleo $3\times3$ de uns com zero no centro (`convolve2d`), dá o mesmo resultado dezenas a centenas de vezes mais rápido.
5. A classe `JogoDaVida` guarda a grade, o tipo de borda e a geração; os padrões clássicos (bloco estável, piscador de período 2, planador que se desloca (1, 1) a cada 4 gerações) são os seus testes. A arma de Gosper cresce sem limite; uma sopa aleatória termina em padrões estáveis.
6. Bordas fixas (fora é morto, `mode="constant"`) e periódicas (o tabuleiro é um toro, `mode="wrap"`) dão resultados diferentes perto das bordas.
7. `FuncAnimation` anima uma simulação chamando uma função por quadro; no Jupyter, `to_jshtml()` mostra a animação com controles.

## Glossário

**Arma de planadores:** padrão que oscila e emite planadores periodicamente; a de Gosper tem período 30. **Autômato celular:** modelo com uma grade de células, cada uma num estado entre poucos possíveis, atualizadas ao mesmo tempo por uma regra que depende só da vizinhança. **Bordas fixas:** as células fora do tabuleiro contam como mortas. **Bordas periódicas:** o tabuleiro se fecha sobre si mesmo, como um toro; a vizinha de uma borda é a célula da borda oposta. **Convolução:** soma ponderada dos vizinhos de cada posição, com os pesos dados por um núcleo (Capítulo 11). **Geração:** um passo de tempo do autômato. **Nave (*spaceship*):** padrão que reaparece deslocado depois de um certo número de gerações. **Oscilador:** padrão que volta ao estado inicial depois de um número fixo de gerações, o período. **Planador (*glider*):** a menor nave do Jogo da Vida, com 5 células e período 4. **População:** número de células vivas. **Vetorização:** trocar laços em Python por operações sobre arrays inteiros. **Vida parada (*still life*):** padrão que não muda. **Vizinhança de Moore:** as oito células em volta de uma célula, incluindo as diagonais.

## Exercícios

**Conceituais**

1. Desenhe à mão as gerações 1 e 2 do padrão em forma de "L" com 3 células (`["#.", "##"]`). Que padrão aparece, e por que ele não muda mais?
2. Um padrão com uma ou duas células vivas pode sobreviver? Justifique com as regras.
3. Explique por que a contagem de vizinhos deve ser feita numa matriz separada. Dê um exemplo em que atualizar no lugar muda o resultado.
4. Num tabuleiro periódico de $20\times30$, depois de quantas gerações um planador volta exatamente à posição inicial? (Dica: ele precisa dar um número inteiro de voltas nas duas direções ao mesmo tempo.)
5. Por que um tabuleiro finito com bordas fixas, qualquer que seja o padrão inicial, acaba repetindo um estado já visto? (Dica: quantos estados diferentes existem?)

**Leia o código**

6. O que imprime `print(contar_vizinhos(np.ones((3, 3), dtype=int)))`? E com `periodica=True`? Responda sem rodar e depois confira.
7. Uma colega escreveu a contagem como `convolve2d(grade, np.ones((3, 3)), mode="same")`. O que está errado, e como corrigir a regra para continuar usando esse núcleo? (Dica: o que muda no número de vizinhos das células vivas?)

**Computacionais (no caderno do capítulo)**

8. Escreva um teste para a arma de Gosper: depois de 30 gerações, a região da arma volta a ser igual e a população aumentou exatamente 5.
9. Generalize `proxima_geracao` para regras do tipo B/S, recebendo os conjuntos de vizinhos que fazem nascer e sobreviver (Conway é `nasce={3}`, `sobrevive={2, 3}`). Rode a regra B36/S23 (*HighLife*) a partir de uma sopa e compare com a de Conway.
10. Meça o tempo de `contar_vizinhos_laco`, `contar_vizinhos` e `convolve2d` no seu computador para $n = 64$ e $n = 256$. As razões entre os tempos se parecem com as da Figura [%s](#fig-c16-2)?
11. Faça a sopa aleatória com densidades iniciais de 10%, 30%, 50% e 70% de células vivas e compare a população final e o tempo até estacionar.

## Leituras recomendadas

* @gardner1970: a coluna que apresentou o jogo, com as regras, os primeiros padrões e o desafio que levou à arma de Gosper.
* @berlekamp1982, vol. 2, cap. 25: o capítulo de Conway e coautores sobre o Jogo da Vida, incluindo a construção de computadores com planadores.
* @wolfram2002: autômatos celulares elementares e a ideia de que regras simples geram complexidade, num livro longo e polêmico, mas cheio de figuras.
* @harris2020: o artigo de referência do NumPy, que explica o modelo de arrays e a vetorização usados aqui.
* @ramalho2022: para levar classes e o resto da linguagem ao próximo nível.

## Fontes dos dados e das figuras

O capítulo não usa dados externos. As regras e os padrões (bloco, piscador, planador, arma de Gosper) são os de @gardner1970 e @berlekamp1982; o desenho da arma é o usual na literatura sobre o jogo. A Figura [%s](#fig-c16-1) é um diagrama; as demais vêm de simulações com `programas/jogo_da_vida.py` (a sopa aleatória usa a semente 2026), e a Figura [%s](#fig-c16-2) mede tempos no computador em que o livro foi preparado. Todas podem ser regeneradas com `python gerar_figuras.py`.
