---
title: "11. NumPy e processamento de imagens"
numbering:
  enumerator: "11.%s"
---

Para o computador, uma foto não tem pessoas nem paisagens: é uma tabela de números. Cada ponto da imagem, o **pixel**, guarda a intensidade de vermelho, de verde e de azul, e a imagem inteira é um bloco retangular desses números, com altura, largura e três camadas de cor. Quem sabe manipular tabelas de números sabe, portanto, cortar, girar, clarear e filtrar fotos.

A ferramenta para isso é o **NumPy**, a biblioteca que dá ao Python vetores e matrizes rápidos. Neste capítulo você parte das listas de listas que já conhece (Capítulo 1), troca-as pelo `array` do NumPy, mede com o relógio por que vale a pena trocar e então trata uma foto como um array: separa as cores, corta um rosto, endireita uma foto que saiu deitada, converte para tons de cinza, cria imagens do zero, muda o contraste e aplica filtros de desfoque e de detecção de bordas com a operação de **convolução**. No fim, usa as mesmas matrizes para fazer álgebra linear e mostra as imagens processadas numa janela do Tkinter.

O NumPy é a base de quase todo o Python científico: o SciPy do Capítulo 12, o Pandas do Capítulo 13 e o scikit-learn do Capítulo 14 são construídos sobre ele, e a convolução volta no Capítulo 16, no Jogo da Vida.

:::{important} Neste capítulo você vai aprender a:
1. criar arrays do NumPy, ler sua forma (`shape`) e seu tipo (`dtype`), indexar e fatiar em várias dimensões;
2. operar sobre um array inteiro de uma vez (*broadcasting*) e mostrar, com tempos medidos, por que isso é muito mais rápido que um laço sobre uma lista;
3. tratar uma imagem como um array (altura, largura, 3) e cortá-la, girá-la, convertê-la para tons de cinza e mudar o seu contraste;
4. implementar a convolução de uma imagem com um *kernel* e usar kernels de desfoque, nitidez e detecção de bordas;
5. resolver sistemas lineares e calcular determinante, inversa e autovalores com `np.linalg`, e mostrar um array como imagem numa janela Tkinter.
:::

(sec-c11-1)=
## 11.1 Matrizes como listas de listas

Com o que você já sabe de Python, a forma natural de guardar uma matriz é uma lista cujos elementos são as linhas, cada linha também uma lista. Um bloco de três dimensões, que chamaremos de **tensor**, é uma lista de matrizes:

```python
a = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
b = [[[1, 2, 3], [4, 5, 6]], [[7, 8, 9], [10, 11, 12]], [[13, 14, 15], [16, 17, 18]]]
print(a[1], a[1][0])
print(b[1], b[1][1])
```

```text
[4, 5, 6] 4
[[7, 8, 9], [10, 11, 12]] [10, 11, 12]
```

Os colchetes duplos (`[[`) ou triplos (`[[[`) no início indicam listas dentro de listas. Para chegar ao número 4 são dois passos: `a[1]` escolhe a segunda linha (os índices começam em 0) e `[0]` o primeiro elemento dessa linha. Isso funciona, mas tem dois problemas. Faltam ferramentas: não há como somar duas dessas "matrizes" ou tirar a média de uma coluna sem escrever laços. E é lento, como veremos na [Seção 11.3](#sec-c11-3).

(sec-c11-2)=
## 11.2 NumPy: o array

O **NumPy** (*Numerical Python*) é uma coleção de funções matemáticas escritas em C, com uma interface em Python. Elas trabalham sobre um único tipo de objeto, o **array** (`numpy.ndarray`, de *n-dimensional array*): uma tabela retangular de números, todos do mesmo tipo. Ele já vem com o Anaconda; em outras instalações, `pip install numpy`. Por convenção, importa-se com o apelido `np`.

(sec-c11-2-1)=
### 11.2.1 Criar e inspecionar

A função `np.array` transforma uma lista (ou lista de listas) num array, e a partir daí há dezenas de métodos prontos:

```python
import numpy as np

arr = np.array([1, 2, 3, 4, 5])
print(arr, arr.mean(), arr.sum(), arr.max(), arr.argmax())
arr1 = np.array([[[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]],
                 [[13, 14, 15, 16], [17, 18, 19, 20], [21, 22, 23, 24]]])
print(arr1.shape, arr1.ndim, arr1.size, arr1.dtype)
print(arr1[1])
```

```text
[1 2 3 4 5] 3.0 15 5 4
(2, 3, 4) 3 24 int64
[[13 14 15 16]
 [17 18 19 20]
 [21 22 23 24]]
```

O array é impresso sem vírgulas: é assim que você o distingue de uma lista. O `argmax` devolve o **índice** do maior elemento (4), não o elemento. Os quatro atributos resumem o array: `shape` é a forma (2 blocos de 3 linhas por 4 colunas), `ndim` o número de dimensões, ou **eixos**, `size` o total de elementos e `dtype` o tipo dos elementos (inteiros de 64 bits; voltaremos a isso na [Seção 11.6](#sec-c11-6)). O painel (a) da Figura [%s](#fig-c11-1) desenha esse array. O mesmo array pode ser criado sem digitar os números, com `np.arange(1, 25).reshape(2, 3, 4)`: `arange` gera os inteiros de 1 a 24 e `reshape` os arruma na forma pedida.

:::{figure} figuras/fig01_eixos_array.png
:label: fig-c11-1
:width: 95%

(a) Um array de forma (2, 3, 4): dois blocos (eixo 0), cada um com 3 linhas (eixo 1) e 4 colunas (eixo 2). (b) Uma imagem colorida é um array de forma (altura, largura, 3): cada pixel é um vetor com as intensidades de vermelho, verde e azul, e cada uma dessas três "camadas" é uma matriz do tamanho da imagem.
:::

(sec-c11-2-2)=
### 11.2.2 Índices e fatias

Num array, os índices de cada eixo vão **no mesmo colchete**, separados por vírgula: `arr1[1, 0]` em vez de `arr1[1][0]` (as duas formas funcionam, mas a primeira é a usual). Uma **fatia** (*slice*) `início:fim` pega os índices de `início` até `fim - 1`; omitir um dos lados significa "desde o começo" ou "até o fim", e um terceiro número dá o passo. O `:` sozinho significa "todos os índices deste eixo", e índices negativos contam do fim:

```python
arr = np.array([1, 2, 3, 4, 5, 6])
print(arr[1:3], arr[-1], arr[-2], arr[::2], arr[::-1])
print(arr1[1, 0], arr1[:, 0, 0])   # bloco 1, linha 0;  elemento [0, 0] de cada bloco
print(arr1[0, 1:, 2:])             # bloco 0, linhas de 1 em diante, colunas de 2 em diante
```

```text
[2 3] 6 5 [1 3 5] [6 5 4 3 2 1]
[13 14 15 16] [ 1 13]
[[ 7  8]
 [11 12]]
```

(sec-c11-2-3)=
### 11.2.3 Operações elemento a elemento e *broadcasting*

A grande vantagem do array é que a aritmética e as funções do NumPy agem **em todos os elementos de uma vez**, sem laço:

```python
f = lambda x: x**2
print(np.sin(arr))
print(f(arr), arr + 10)
m = np.arange(6).reshape(2, 3)     # forma (2, 3)
linha = np.array([100, 200, 300])  # forma (3,)
coluna = np.array([[10], [20]])    # forma (2, 1)
print(m + linha)
print(m * coluna)
```

```text
[ 0.84147098  0.90929743  0.14112001 -0.7568025  -0.95892427 -0.2794155 ]
[ 1  4  9 16 25 36] [11 12 13 14 15 16]
[[100 201 302]
 [103 204 305]]
[[  0  10  20]
 [ 60  80 100]]
```

A função `f`, escrita para um número (a `lambda` do Capítulo 3), funcionou com o array inteiro, porque `x**2` eleva cada elemento ao quadrado. Em `arr + 10`, o número 10 foi "esticado" até a forma de `arr`. Esse esticamento automático se chama ***broadcasting*** e vale também entre arrays de formas diferentes, desde que, comparando as formas a partir do fim, cada par de tamanhos seja igual ou um deles seja 1. Assim, em `m + linha` a linha foi repetida para as duas linhas de `m`, e em `m * coluna` a coluna foi repetida para as três colunas. Adiante, isso vai permitir multiplicar cada canal de cor de uma imagem por um peso diferente numa única expressão.

(sec-c11-3)=
## 11.3 Array contra lista: medindo o tempo

Diz-se que o Python é lento e o NumPy é rápido. Em vez de acreditar, meça. O módulo `timeit`, da biblioteca padrão, roda uma função várias vezes e devolve os tempos; o mínimo de cinco repetições é uma estimativa robusta, livre das interrupções do sistema operacional. Vamos calcular o seno de um milhão de inteiros com um laço sobre uma lista e com o NumPy:

```python
import math
import timeit

lista = list(range(1_000_000))
vetor = np.arange(1_000_000)

def seno_lista():
    resultado = []
    for x in lista:
        resultado.append(math.sin(x))
    return resultado

def seno_array():
    return np.sin(vetor)

t_lista = min(timeit.repeat(seno_lista, number=1, repeat=5))
t_array = min(timeit.repeat(seno_array, number=1, repeat=5))
print(f"lista: {1000 * t_lista:.1f} ms   array: {1000 * t_array:.1f} ms   razão: {t_lista / t_array:.0f}")
```

```text
lista: 84.8 ms   array: 10.8 ms   razão: 8
```

No Jupyter, o comando mágico `%%timeit` no início de uma célula faz a mesma medida. A Tabela [%s](#tab-c11-tempos) resume as medidas feitas num notebook com processador Intel Core i7-10750H; no seu computador os números serão outros, mas a ordem de grandeza se repete.

:::{table} Tempo (mínimo de 5 repetições) de três operações: com um laço `for` do Python e com o NumPy.
:label: tab-c11-tempos

| Operação | Laço `for` | NumPy | Razão |
|---|---|---|---|
| seno de um milhão de números | 84,8 ms | 10,8 ms | 8 |
| soma dos quadrados de um milhão de números | 36,6 ms | 1,4 ms | 26 |
| filtro 3×3 numa imagem 300×256 ([Seção 11.8](#sec-c11-8)) | 176 ms | 0,7 ms | 250 |
:::

O ganho é menor no seno porque calcular um seno já custa caro, com ou sem NumPy, e maior quando a conta por elemento é simples e o custo do laço domina. A diferença tem duas causas. Num laço do Python, cada passo verifica o tipo de `x`, procura a função `math.sin`, cria um novo objeto número e o acrescenta à lista. No array, todos os elementos têm o mesmo tipo e estão lado a lado na memória, e o laço é feito em C, compilado, sem nenhuma dessas verificações.

:::{tip} Ideia-chave
Sempre que puder, troque o laço sobre os elementos por uma operação sobre o array inteiro. Esse estilo se chama **vetorização** e é a regra número um do NumPy: o laço continua existindo, mas é feito em C.
:::

(sec-c11-4)=
## 11.4 Uma imagem é um tensor

O Matplotlib, que você já usou para gráficos, também lê e mostra imagens: `plt.imread` lê o arquivo e devolve um array; `plt.imshow` desenha um array como imagem. Vamos usar o retrato oficial de Grace Hopper, pioneira da programação de computadores, que está na pasta `dados/` do capítulo:

```python
import matplotlib.pyplot as plt

img = plt.imread("dados/grace_hopper.jpg")
print(type(img).__name__, img.shape, img.dtype)
print(img[0, 0], img[300, 250])
vermelho = img[:, :, 0]     # todas as linhas, todas as colunas, canal 0
print(vermelho.shape)
plt.imshow(img)             # ou plt.imshow(vermelho, cmap="gray")
plt.show()
```

```text
ndarray (600, 512, 3) uint8
[21 24 77] [219 137  97]
(600, 512)
```

A foto é um array de 600 linhas, 512 colunas e 3 camadas (painel (b) da Figura [%s](#fig-c11-1)), e o tipo `uint8` quer dizer que cada número é um inteiro de 0 a 255. O pixel do canto superior esquerdo, `img[0, 0]`, é o vetor `[21, 24, 77]`: pouco vermelho, pouco verde, mais azul (é o azul-escuro da bandeira). O pixel `img[300, 250]`, no rosto, tem muito vermelho e pouco azul, como a pele.

Por que três camadas? A tela do computador forma cada cor somando três luzes: **vermelha** (R, de *red*), **verde** (G, *green*) e **azul** (B, *blue*), cada uma de 0 (apagada) a 255 (máxima). Vermelho e verde juntos dão amarelo; as três no máximo dão branco; todas apagadas, preto. Esse é o **modelo RGB**. O primeiro painel da Figura [%s](#fig-c11-2) foi feito com um array: três discos, um em cada canal, e as cores das interseções surgem da soma. Os outros painéis mostram os canais da foto, separados com fatias como `img[:, :, 0]`, a matriz 600×512 do vermelho. O argumento `cmap` (*colormap*, mapa de cores) diz como pintar uma matriz de números: com `cmap="gray"`, 0 é preto e 255 é branco; com `cmap="Reds"`, 0 é branco e 255 é vermelho-escuro. Na Figura [%s](#fig-c11-2), as listras vermelhas da bandeira são claras no canal R e escuras nos outros dois, porque têm muito vermelho e quase nada de verde e de azul; as estrelas brancas são claras nos três canais.

:::{figure} figuras/fig02_canais_rgb.png
:label: fig-c11-2
:width: 100%

À esquerda, a mistura aditiva das três luzes, feita com um array de três canais. Depois, a foto e os seus três canais, cada um em tons de cinza (claro = intenso): as listras vermelhas da bandeira são claras só no canal R; o céu azul é claro sobretudo no canal B; as estrelas brancas são claras nos três.
:::

(sec-c11-5)=
## 11.5 Cortar, girar e tons de cinza

**Cortar** uma imagem é fatiar o array. Olhando a foto com os eixos numerados (o `imshow` mostra os números das linhas e colunas), o rosto fica entre as linhas 20 e 340 e as colunas 140 e 380: `rosto = img[20:340, 140:380]`, um array de forma (320, 240, 3).

**Girar.** Muitas fotos de celular são guardadas "deitadas": o sensor grava sempre na mesma orientação, e o celular anota num campo de metadados (o EXIF) que a foto deve ser girada na hora de mostrar. Os visualizadores de fotos obedecem; o `plt.imread`, não. A foto da jarra na pasta `dados/` é um caso desses. Girar é trocar linhas por colunas, e o NumPy faz isso com `np.rot90`, que gira 90° no sentido anti-horário, `k` vezes. Com `jarra = plt.imread("dados/jarra.jpg")`, de forma (601, 800, 3), `em_pe = np.rot90(jarra, k=3)` gira três vezes 90° no sentido anti-horário, o que dá 90° no horário, e tem forma (800, 601, 3).

**Tons de cinza.** Para transformar uma foto colorida em "preto e branco", cada pixel recebe um único valor, a sua luminosidade. A média simples dos três canais funciona, mas o olho humano é mais sensível ao verde que ao vermelho, e muito menos ao azul; por isso se usa a média ponderada da recomendação ITU-R BT.601, da televisão:

$$Y = 0{,}299\,R + 0{,}587\,G + 0{,}114\,B. \label{eq-c11-cinza}$$

Com o broadcasting, a fórmula ([%s](#eq-c11-cinza)) vira uma linha:

```python
def tons_de_cinza(img):
    """Imagem RGB (altura, largura, 3) -> imagem em tons de cinza (altura, largura), uint8."""
    cinza = 0.299 * img[:, :, 0] + 0.587 * img[:, :, 1] + 0.114 * img[:, :, 2]
    return cinza.round().astype(np.uint8)

cinza = tons_de_cinza(img)
print(cinza.shape, cinza.dtype, cinza[300, 250])
```

```text
(600, 512) uint8 157
```

A conta dá números com vírgula; `round()` arredonda e `astype(np.uint8)` converte de volta para inteiros de 0 a 255. Para mostrar, `plt.imshow(cinza, cmap="gray")`: sem o `cmap`, o Matplotlib pintaria a matriz com um mapa de cores colorido. A Figura [%s](#fig-c11-3) mostra os três resultados.

:::{figure} figuras/fig03_cortar_girar_cinza.png
:label: fig-c11-3
:width: 100%

Da esquerda para a direita: o rosto recortado com uma fatia; a foto da jarra como o `plt.imread` a lê; a mesma foto girada com `np.rot90`; a foto convertida para tons de cinza com a Equação ([%s](#eq-c11-cinza)).
:::

:::{warning} Erro comum
Tentar alterar diretamente a imagem lida com `plt.imread`, por exemplo pintando de preto as 10 primeiras linhas:

```python
img[0:10, :, :] = 0
```

```text
ValueError: assignment destination is read-only
```

O array devolvido pelo `plt.imread` para arquivos JPEG é **somente leitura**. A correção é trabalhar numa cópia: `img2 = img.copy()` e depois `img2[0:10, :, :] = 0`. Fatiar não basta, porque uma fatia é uma **vista** (*view*) do mesmo array, e não uma cópia: alterar `rosto` alteraria `img`.
:::

(sec-c11-6)=
## 11.6 Criando imagens com arrays

(sec-c11-6-1)=
### 11.6.1 Bits, bytes e o tipo dos números

No nível do *hardware*, o computador só conhece 0 e 1. Essa unidade mínima de memória é o **bit**, e todo número é escrito em base 2. Para converter 17, divide-se por 2 repetidamente e anotam-se os restos: $17 = 2\cdot 8 + 1$, $8 = 2\cdot 4 + 0$, $4 = 2 \cdot 2 + 0$, $2 = 2 \cdot 1 + 0$, $1 = 2 \cdot 0 + 1$; lidos de baixo para cima, os restos dão $10001$, e o Python confere: `bin(17)` devolve `'0b10001'`. Com 8 bits (um **byte**) cabem $2^8 = 256$ valores: de 0 a 255 sem sinal (`uint8`, *unsigned integer*) ou de −128 a 127 com sinal (`int8`). É por isso que cada canal de cor vai de 0 a 255: um byte por canal, três por pixel. Todos os elementos de um array têm o mesmo tipo, escolhido no argumento `dtype` (Tabela [%s](#tab-c11-dtypes)).

:::{table} Tipos numéricos mais usados no NumPy.
:label: tab-c11-dtypes

| `dtype` | Bytes | Faixa de valores | Uso típico |
|---|---|---|---|
| `uint8` | 1 | 0 a 255 | imagens |
| `int8` | 1 | −128 a 127 | |
| `int16` | 2 | −32.768 a 32.767 | áudio |
| `int64` | 8 | cerca de ±9,2 × 10¹⁸ | padrão para inteiros |
| `float64` | 8 | cerca de ±1,8 × 10³⁰⁸, 15 a 16 algarismos | padrão para números com vírgula |
:::

E quando um número não cabe no tipo? Ao converter com `astype`, os bits que sobram são descartados e o valor "dá a volta", sem nenhum aviso. Em `uint8`, −1 vira 255 e 300 vira $300 - 256 = 44$:

```python
arr = np.array([-1, 2, 0, 300])        # int64: tudo cabe
print(arr.astype(np.uint8), arr.astype(np.int8), arr.astype(np.int16))
```

```text
[255   2   0  44] [-1  2  0 44] [ -1   2   0 300]
```

:::{warning} Erro comum
Criar diretamente um array com um valor fora da faixa do tipo:

```python
arr = np.array([-1, 2, 0, 3], dtype=np.uint8)
```

```text
OverflowError: Python integer -1 out of bounds for uint8
```

Desde a versão 2.0, o NumPy recusa criar o array (em versões antigas ele dava a volta em silêncio, e −1 virava 255). A correção depende do que você quer: use um tipo maior (`dtype=np.int16`); corte os valores na faixa com `np.clip(valores, 0, 255)` antes de converter; ou, se a volta for mesmo desejada, converta com `astype`.
:::

(sec-c11-6-2)=
### 11.6.2 Pequenas imagens feitas à mão

Para ganhar intuição, vamos fabricar uma imagem minúscula de 5 linhas, 4 colunas e 3 canais, com os números de 1 a 60, e mostrá-la com `plt.imshow`. Como os valores são pequenos (no máximo 60, de 255), ela sai quase preta (painel (a) da Figura [%s](#fig-c11-4)); multiplicada por 4, clareia (b). Para ter cor, cada canal precisa de uma escala diferente, e o broadcasting faz isso com um vetor de três fatores, um por canal:

```python
arr = np.arange(1, 61).reshape(5, 4, 3)
arr2 = arr * np.array([2, 3, 4])           # R × 2, G × 3, B × 4
arr3 = arr * np.array([5, 3, 1])           # R × 5, G × 3, B × 1
print(arr2.max(), arr3.max())
print(arr3[4, :, 0], arr3[4, :, 0].astype(np.uint8))
rng = np.random.default_rng(11)
ruido = (255 * rng.random((50, 60, 3))).astype(np.uint8)   # rng.random: números entre 0 e 1
degrade = np.linspace(0, 255, 500 * 600 * 3).reshape(500, 600, 3).astype(np.uint8)
print(degrade[0, 0], degrade[250, 0], degrade[-1, -1])
```

```text
240 290
[245 260 275 290] [245   4  19  34]
[0 0 0] [127 127 127] [254 254 255]
```

Em `arr2`, o azul, multiplicado pelo maior fator, domina (c). Em `arr3` o maior valor passa de 255, e ao converter para `uint8` os valores dão a volta (260 vira 4, 290 vira 34): três pixels da última linha perdem quase todo o vermelho e ficam verdes (d). A correção é **cortar** antes de converter: `np.clip(arr3, 0, 255)` troca tudo o que passa de 255 por 255 e tudo o que fica abaixo de 0 por 0 (e). As notas originais criavam esses arrays com `np.zeros((5, 4, 3))`, um array de zeros, preenchendo canal por canal (`arr2[:, :, 0] = arr[:, :, 0] * 2` etc.); o resultado é o mesmo.

As últimas linhas do bloco criam uma imagem aleatória e um degradê. O submódulo `np.random` sorteia arrays inteiros de uma vez (a **semente** 11 faz o sorteio sair igual a cada execução), e `np.linspace(0, 255, n)` gera `n` números igualmente espaçados de 0 a 255, que o `reshape` arruma na forma de uma imagem. A imagem aleatória é só ruído, como a TV fora do ar (f). No degradê, o `reshape` preenche a primeira linha inteira (600 pixels × 3 canais) antes de passar à segunda; por isso o valor cresce de cima para baixo e quase não muda numa mesma linha (g).

:::{figure} figuras/fig04_imagens_com_arrays.png
:label: fig-c11-4
:width: 100%

Imagens criadas com arrays (ilustrativo). (a) Os números de 1 a 60 numa forma 5×4×3: quase preto. (b) O mesmo array vezes 4. (c) Canais multiplicados por 2, 3 e 4: predomina o azul. (d) Por 5, 3 e 1, convertido para `uint8` sem cuidado: os valores acima de 255 dão a volta e três pixels ficam verdes. (e) O mesmo, cortado com `np.clip` antes da conversão. (f) Ruído aleatório 50×60. (g) Degradê com `linspace` e `reshape`.
:::

(sec-c11-7)=
## 11.7 Mudando o contraste

O **contraste** é a diferença entre as partes claras e escuras. Para aumentá-lo, afastamos cada valor do cinza médio, 128; para diminuí-lo, aproximamos. Com um fator $c$,

$$x_{\text{novo}} = 128 + c\,(x - 128), \label{eq-c11-contraste}$$

e os valores que saírem de [0, 255] precisam ser cortados. As notas originais faziam o corte com `np.where`, que devolve os **índices** dos elementos que satisfazem uma condição: com `v = np.array([1, 2, 3, 4, 5])`, `np.where(v < 4)` devolve `(array([0, 1, 2]),)`, e `v[np.where(v < 4)] = 0` zera esses elementos. Com o `np.clip` da seção anterior, a função fica mais curta:

```python
def mudar_contraste(img, fator):
    """Afasta (fator > 1) ou aproxima (fator < 1) cada valor do cinza médio 128."""
    nova = 128 + fator * (img.astype(float) - 128)
    return np.clip(nova, 0, 255).astype(np.uint8)

print(mudar_contraste(np.array([0, 100, 128, 148, 255]), 2))
print(mudar_contraste(np.array([0, 100, 128, 148, 255]), 0.5))
```

```text
[  0  72 128 168 255]
[ 64 114 128 138 191]
```

Com fator 2, o valor 148 (20 acima do meio) foi para 168 (40 acima); com fator 0,5, para 138. O `astype(float)` no início não é enfeite: sem ele, numa imagem `uint8`, `img - 128` seria calculado em `uint8`, e um pixel de valor 100 daria $100 - 128 = -28$, que "dá a volta" para 228 antes de qualquer outra conta. A Figura [%s](#fig-c11-5) mostra a Equação ([%s](#eq-c11-contraste)) como uma reta e o seu efeito na foto.

:::{figure} figuras/fig05_contraste.png
:label: fig-c11-5
:width: 100%

À esquerda, a Equação ([%s](#eq-c11-contraste)) para três fatores: com fator 2 a reta é mais inclinada e os extremos são cortados em 0 e 255. À direita, a foto com fator 0,5 (contraste menor), 1 (original) e 2 (contraste maior).
:::

(sec-c11-8)=
## 11.8 Convolução e *kernels*

(sec-c11-8-1)=
### 11.8.1 A ideia

Desfocar uma foto, realçar os seus detalhes ou achar os contornos dos objetos: todas essas operações são feitas do mesmo jeito. Cada pixel novo é uma **soma ponderada dos seus vizinhos** na imagem original, e os pesos formam uma pequena matriz, o ***kernel*** (também chamado de máscara ou matriz de convolução), em geral $N \times N$ com $N$ ímpar, para ter um centro. Com uma imagem $f$ e um kernel $\omega$ de tamanho $(2a+1) \times (2a+1)$, a imagem filtrada é

$$g(y, x) = \sum_{d_y=-a}^{a}\;\sum_{d_x=-a}^{a} \omega(d_y, d_x)\, f(y + d_y,\, x + d_x). \label{eq-c11-conv}$$

A fórmula assusta menos do que parece. Para cada pixel $(y, x)$: (1) coloque o centro do kernel sobre o pixel; (2) multiplique cada peso do kernel pelo pixel que está embaixo dele; (3) some esses produtos: o resultado é o pixel $(y, x)$ da imagem nova; (4) deslize o kernel para o próximo pixel e repita. A Figura [%s](#fig-c11-6) faz uma dessas contas à mão, com o kernel **laplaciano**, que tem $-4$ no centro e $1$ nos quatro vizinhos. Numa região uniforme a soma dá zero (quatro vizinhos iguais menos quatro vezes o centro); perto de uma mudança brusca de intensidade, uma **borda**, ela não dá zero. Por isso o laplaciano é um detector de bordas.

:::{figure} figuras/fig06_um_passo_da_convolucao.png
:label: fig-c11-6
:width: 95%

Um passo da convolução (ilustrativo). A vizinhança 3×3 do pixel (2, 2) é multiplicada elemento a elemento pelo kernel laplaciano e somada: o resultado, 70, é diferente de zero porque o pixel está ao lado de uma borda (a passagem de 10 para 80).
:::

> **Convolução ou correlação?** A Equação ([%s](#eq-c11-conv)) é, a rigor, uma **correlação**: na convolução da matemática, o kernel é espelhado antes (aparece $f(y - d_y, x - d_x)$). Em processamento de imagens os dois nomes se misturam; para kernels simétricos, como os de desfoque e o laplaciano, o resultado é o mesmo, e para o de Sobel espelhar só troca o sinal.

(sec-c11-8-2)=
### 11.8.2 Implementação com dois laços

Na borda da imagem, o kernel "sai para fora". A solução usual é aumentar a imagem com uma moldura (*padding*) de largura igual à meia largura do kernel, repetindo os pixels da borda; assim a imagem filtrada tem o mesmo tamanho da original. O NumPy faz a moldura com `np.pad(img, m, mode="edge")`: a matriz `[[1, 2], [3, 4]]` com `m = 1` vira uma 4×4 com as linhas `[1 1 2 2]`, `[1 1 2 2]`, `[3 3 4 4]` e `[3 3 4 4]`. Com a moldura, a função é uma tradução literal dos quatro passos:

```python
def correlacao_lacos(img, kernel):
    """Aplica o kernel a uma imagem cinza com dois laços sobre os pixels (lento, didático)."""
    alt, larg = img.shape
    m = kernel.shape[0] // 2                       # meia largura do kernel
    borda = np.pad(img.astype(float), m, mode="edge")
    saida = np.zeros((alt, larg))                  # array de zeros, a ser preenchido
    for y in range(alt):
        for x in range(larg):
            vizinhanca = borda[y:y + 2 * m + 1, x:x + 2 * m + 1]
            saida[y, x] = (vizinhanca * kernel).sum()
    return saida

def para_uint8(x):
    """Corta em [0, 255] e converte para uint8, para poder mostrar como imagem."""
    return np.clip(x, 0, 255).astype(np.uint8)

img5 = np.array([[10, 10, 10, 80, 80]] * 5)        # a imagem da Figura 11.6
laplaciano = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]])
print(correlacao_lacos(img5, laplaciano)[2])
```

```text
[  0.   0.  70. -70.   0.]
```

Como a moldura desloca tudo de `m` posições, o pixel `(y, x)` da imagem original está em `(y + m, x + m)` em `borda`, e a sua vizinhança é a fatia de `y` a `y + 2m`. A conta da Figura [%s](#fig-c11-6) aparece na terceira posição (70); o pixel do outro lado da borda dá $-70$; longe da borda, zero. Como o resultado pode ser negativo ou passar de 255, a função `para_uint8` corta e converte antes de mostrar.

(sec-c11-8-3)=
### 11.8.3 Um banco de kernels

Cada kernel produz um efeito. Os sete das notas, guardados num dicionário (Capítulo 8), são:

```python
KERNELS = {
    "desfoque_pequeno": np.ones((7, 7)) / (7 * 7),
    "desfoque_grande": np.ones((21, 21)) / (21 * 21),
    "nitidez": np.array([[0, -1, 0], [-1, 5, -1], [0, -1, 0]]),
    "relevo": np.array([[-2, -1, 0], [-1, 1, 1], [0, 1, 2]]),
    "laplaciano": np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]]),
    "sobel_x": np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]]),
    "sobel_y": np.array([[-1, -2, -1], [0, 0, 0], [1, 2, 1]]),
}
pequena = tons_de_cinza(img)[::2, ::2]             # 300 × 256: uma linha e uma coluna sim, outra não
filtradas = {nome: para_uint8(correlacao_lacos(pequena, k)) for nome, k in KERNELS.items()}
```

* Os de **desfoque** têm pesos iguais que somam 1: cada pixel vira a média dos vizinhos e os detalhes se apagam; quanto maior o kernel, maior o desfoque.
* O de **nitidez** é "o pixel menos o seu laplaciano": o $5 = 1 + 4$ no centro realça o que difere da vizinhança.
* O **laplaciano** responde às bordas em todas as direções. Os de **Sobel** respondem à variação na horizontal (`sobel_x`, que acha bordas verticais) ou na vertical (`sobel_y`, bordas horizontais).
* O de **relevo** (*emboss*) é uma diferença na diagonal somada ao próprio pixel, o que dá a impressão de uma superfície iluminada de lado.

A Figura [%s](#fig-c11-7) mostra os sete resultados, calculados sobre a foto em tons de cinza reduzida à metade com a fatia `[::2, ::2]`, para que os laços não demorem.

:::{figure} figuras/fig07_kernels.png
:label: fig-c11-7
:width: 100%

Os sete kernels aplicados à foto em tons de cinza. Os de desfoque apagam os detalhes; o de nitidez os realça; o laplaciano acha as bordas em todas as direções, o Sobel X as verticais e o Sobel Y as horizontais; o relevo simula uma superfície iluminada de lado. Nos três detectores de borda, os valores negativos foram cortados para 0 (preto).
:::

(sec-c11-8-4)=
### 11.8.4 Por que é lenta, e como acelerar

Os dois laços passam por 76.800 pixels, e em cada um o Python executa a fatia, a multiplicação e a soma. Como na [Seção 11.3](#sec-c11-3), o remédio é tirar o laço grande do Python. O kernel é pequeno (9 pesos, num 3×3) e a imagem é grande; então invertemos os papéis: em vez de percorrer os pixels, percorremos os **pesos do kernel**, e para cada peso multiplicamos de uma vez uma fatia deslocada da imagem inteira:

```python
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
```

A fatia `borda[i:i + alt, j:j + larg]` é a imagem inteira deslocada de `(i - m, j - m)`; somar essas imagens deslocadas, cada uma vezes o seu peso, é a Equação ([%s](#eq-c11-conv)) para todos os pixels ao mesmo tempo. O SciPy, que conheceremos no Capítulo 12, tem a operação pronta em `scipy.ndimage.correlate`. Os três dão o mesmo resultado, e o relógio diz o resto:

```python
from scipy import ndimage

k = KERNELS["sobel_x"]
a = correlacao_lacos(pequena, k)
b = correlacao_rapida(pequena, k)
c = ndimage.correlate(pequena.astype(float), k, mode="nearest")
print(np.allclose(a, b), np.allclose(a, c))
for f in [correlacao_lacos, correlacao_rapida]:
    print(f.__name__, f"{1000 * min(timeit.repeat(lambda: f(pequena, k), number=1, repeat=3)):.1f} ms")
```

```text
True True
correlacao_lacos 176.0 ms
correlacao_rapida 0.7 ms
```

A versão vetorizada é cerca de 250 vezes mais rápida, e a do SciPy tem tempo parecido (0,75 ms). O `mode="nearest"` do SciPy é a mesma moldura que o `mode="edge"` do `np.pad`, e o `np.allclose` compara dois arrays de números com vírgula admitindo diferenças de arredondamento.

> **De kernels escolhidos a kernels aprendidos.** Aqui escolhemos os kernels à mão. As **redes neurais convolucionais**, base do reconhecimento de imagens moderno, aplicam muitas camadas de convolução e *aprendem* os pesos dos kernels a partir de exemplos: as primeiras camadas acabam parecidas com detectores de bordas como os de Sobel, e as seguintes combinam as bordas em formas cada vez mais complexas. As redes neurais aparecem no Capítulo 14.

(sec-c11-9)=
## 11.9 Álgebra linear com NumPy

Os arrays de duas dimensões são matrizes, e o submódulo `np.linalg` traz as operações da álgebra linear. O SymPy (Capítulo 7) também faz essas contas, de forma simbólica e exata; para problemas numéricos, sobretudo com matrizes grandes, o NumPy é muito mais rápido.

```python
A = np.array([[6, 1, 1], [4, -2, 5], [2, 8, 7]])
print("posto:", np.linalg.matrix_rank(A), "  traço:", np.trace(A), "  determinante:", np.linalg.det(A))
print("inversa:\n", np.linalg.inv(A).round(4))
print("A @ inversa = identidade?", np.allclose(A @ np.linalg.inv(A), np.eye(3)))
print("A ao cubo, primeira linha:", np.linalg.matrix_power(A, 3)[0])
```

```text
posto: 3   traço: 11   determinante: -306.0
inversa:
 [[ 0.1765 -0.0033 -0.0229]
 [ 0.0588 -0.1307  0.085 ]
 [-0.1176  0.1503  0.0523]]
A @ inversa = identidade? True
A ao cubo, primeira linha: [336 162 228]
```

O determinante sai como número com vírgula porque `det` é calculado com aritmética de ponto flutuante (por eliminação, e não pela fórmula dos cofatores); em outras matrizes ele pode sair com um erro na última casa, como `-306.0000000000001`. Um detalhe importante: `A * A` multiplica **elemento a elemento** (broadcasting); o **produto de matrizes** é `A @ B` (ou `np.matmul(A, B)`). Para vetores, `np.inner` é o produto escalar, `np.cross` o vetorial e `np.outer` o externo (a matriz de todos os produtos $u_i v_j$):

```python
B = np.array([[1, 1, 3, 4], [5, 2, -2, -3], [-2, 5, 7, 7]])
u, v = np.array([1, 2, 3]), np.array([4, 5, 6])
print(A @ B)
print(np.inner(u, v), np.cross(u, v), np.outer(u, v)[2])
```

```text
[[  9  13  23  28]
 [-16  25  51  57]
 [ 28  53  39  33]]
32 [-3  6 -3] [12 15 18]
```

Para **resolver um sistema linear**, escreve-se o sistema na forma $A\mathbf{x} = \mathbf{b}$:

$$
\begin{cases} x + 3y + 5z = 10 \\ 2x + 5y + z = 8 \\ 2x + 3y + 8z = 3 \end{cases}
\quad\Longleftrightarrow\quad
\begin{bmatrix} 1 & 3 & 5 \\ 2 & 5 & 1 \\ 2 & 3 & 8 \end{bmatrix}
\begin{bmatrix} x \\ y \\ z \end{bmatrix}
= \begin{bmatrix} 10 \\ 8 \\ 3 \end{bmatrix}
$$

```python
A = np.array([[1, 3, 5], [2, 5, 1], [2, 3, 8]])
b = np.array([10, 8, 3])
x = np.linalg.solve(A, b)
print(x, A @ x, np.allclose(A @ x, b))
```

```text
[-9.28  5.16  0.76] [10.  8.  3.] True
```

Sempre confira a solução substituindo-a no sistema. Use `solve`, e não `np.linalg.inv(A) @ b`: o resultado é o mesmo, mas `solve` é mais rápido e mais preciso. Por fim, os **autovalores e autovetores** ($A\mathbf{v} = \lambda \mathbf{v}$):

```python
D = np.diag([1, 2, 3])                     # matriz diagonal
print(np.linalg.eig(D).eigenvalues)
autovalores, autovetores = np.linalg.eigh(D)
v1 = autovetores[:, 1]                     # os autovetores são as COLUNAS
print(autovalores, D @ v1, autovalores[1] * v1)
```

```text
[1.+0.j 2.+0.j 3.+0.j]
[1. 2. 3.] [0. 2. 0.] [0. 2. 0.]
```

O `j` é a unidade imaginária do Python: uma matriz real pode ter autovalores complexos, e na versão do NumPy usada aqui (2.5) o `eig` devolve sempre números complexos, mesmo com parte imaginária zero. Para matrizes **simétricas**, como `D`, os autovalores são sempre reais, e a função própria é `np.linalg.eigh`, que os devolve reais e em ordem crescente. Em ambas, os autovetores estão nas **colunas** da matriz devolvida, por isso `autovetores[:, 1]`; pegar a linha `autovetores[1]` daria, numa matriz qualquer, um vetor errado (Exercício 6).

(sec-c11-10)=
## 11.10 Imagens numa janela Tkinter

Para fechar, vamos mostrar as imagens processadas numa janela, como as do Capítulo 1. O Tkinter não entende arrays do NumPy; a ponte é a biblioteca **Pillow** (importada como `PIL`), que vem com o Anaconda. São dois passos: `Image.fromarray` transforma o array numa imagem do Pillow (para abrir um arquivo direto, use `Image.open("foto.jpg")`), e `ImageTk.PhotoImage` a transforma num objeto que um `Label` sabe mostrar:

```python
# Abre uma janela: rode no seu computador.
import tkinter as tk
from PIL import Image, ImageTk

janela = tk.Tk()
janela.title("Imagem")
foto = ImageTk.PhotoImage(Image.fromarray(tons_de_cinza(img)))
tk.Label(janela, image=foto).pack()
janela.mainloop()
```

O programa `programas/visualizador_imagens.py` junta tudo: uma janela com botões que aplicam à imagem atual as funções deste capítulo (Figura [%s](#fig-c11-8)). O estado do aplicativo (a imagem original, a imagem atual, a imagem do Tkinter) fica num dicionário, `estado`. Os botões são criados num laço sobre uma lista de pares (texto, função de processamento), por exemplo `("Girar 90°", lambda img: np.rot90(img, k=3))`, e todos chamam a mesma função `aplicar`, que troca `estado["imagem"]` pelo resultado e atualiza a janela:

```python
# nao-rodar (trecho de programas/visualizador_imagens.py)
for texto, funcao in acoes:
    tk.Button(botoes, text=texto, command=lambda f=funcao: aplicar(f)).pack(side="left")
```

O `f=funcao` dentro da `lambda` congela o valor de `funcao` em cada volta do laço; sem ele, todos os botões chamariam a última função da lista, porque a `lambda` só procura a variável `funcao` quando é executada, e então o laço já terminou. O botão "Bordas" aplica o laplaciano (com `correlacao_rapida`) e toma o valor absoluto. Para rodar, na pasta do capítulo: `python programas/visualizador_imagens.py` (ou passe o caminho de outra foto).

:::{figure} figuras/fig08_visualizador.png
:label: fig-c11-8
:width: 50%

O visualizador de imagens (captura real), depois de um clique em "Cinza".
:::

:::{warning} Erro comum
A janela abre, mas a imagem não aparece: o `Label` fica vazio, sem nenhuma mensagem de erro. Isso acontece quando o `PhotoImage` é criado dentro de uma função e guardado só numa variável local:

```python
# nao-rodar
def mostrar(rotulo, img):
    foto = ImageTk.PhotoImage(Image.fromarray(img))
    rotulo.config(image=foto)       # ao sair da função, 'foto' é apagada da memória
```

O Tkinter não guarda uma referência própria à imagem: quando a função termina, o Python apaga `foto`, e a imagem some. A correção é guardar a referência num lugar que continue existindo, como o dicionário de estado do programa (`estado["foto"] = foto`) ou o próprio rótulo (`rotulo.imagem = foto`).
:::

(sec-c11-11)=
## 11.11 Prática computacional

O caderno `pratica.ipynb` deste capítulo reproduz as contas do texto, com testes `assert` de resposta conhecida, em seis partes: (1) **arrays**, broadcasting e o relógio (lista contra array com `timeit`); (2) **a imagem como tensor**: canais, corte, giro e tons de cinza; (3) **tipos e imagens sintéticas**: a "volta" do `uint8`, o `np.clip` e o degradê; (4) **contraste e convolução**: `mudar_contraste`, `correlacao_lacos` e `correlacao_rapida`, testadas contra respostas conhecidas e contra o `scipy.ndimage`, e o banco de kernels; (5) **álgebra linear**: um sistema, a inversa e os autovetores; (6) **o visualizador** em Tkinter, numa célula marcada para rodar só no seu computador.

:::{note} Trabalhando com um assistente de programação
Peça ao assistente, por exemplo, uma função que aplique um kernel a uma imagem **colorida** (canal por canal), mas **escreva você os testes antes**: (i) o kernel identidade (1 no centro, 0 no resto) devolve a imagem igual; (ii) um kernel de desfoque aplicado a uma imagem constante devolve a mesma constante; (iii) a forma da saída é igual à da entrada; (iv) o resultado coincide com `scipy.ndimage.correlate` aplicado a cada canal. Os erros mais comuns dos assistentes neste tema: fazer contas em `uint8` e deixar os valores darem a volta (esquecer o `astype(float)`); converter para `uint8` sem cortar com `np.clip`; trocar a ordem dos eixos (largura antes da altura, como em muitas bibliotecas de imagem, em vez de linha e coluna); confundir `A * B` com `A @ B`; pegar autovetores pelas linhas; e, no Tkinter, não guardar a referência ao `PhotoImage`.
:::

## Resumo do capítulo

1. O `array` do NumPy é uma tabela retangular de números do mesmo tipo, com forma (`shape`), número de eixos (`ndim`) e tipo (`dtype`). Os índices de cada eixo vão no mesmo colchete, e as fatias `início:fim:passo` funcionam em cada eixo.
2. A aritmética e as funções do NumPy agem elemento a elemento; o *broadcasting* estica números e arrays menores até a forma do maior. Trocar laços por operações sobre o array inteiro (vetorização) deixou o código de 8 a 250 vezes mais rápido nas medidas deste capítulo.
3. Uma imagem colorida é um array (altura, largura, 3) de `uint8`: um valor de 0 a 255 para cada luz, vermelha, verde e azul. Cortar é fatiar, girar é `np.rot90`, tons de cinza são a média ponderada $0{,}299R + 0{,}587G + 0{,}114B$.
4. Valores fora da faixa do tipo dão a volta ao converter com `astype` (300 vira 44 em `uint8`): faça as contas em `float` e corte com `np.clip` antes de converter.
5. A convolução substitui cada pixel por uma soma ponderada dos vizinhos, com os pesos dados por um kernel; desfoque, nitidez, relevo e detecção de bordas (laplaciano, Sobel) são só kernels diferentes.
6. `np.linalg` resolve sistemas (`solve`) e calcula determinante, inversa, posto e autovalores (`eig`, ou `eigh` para matrizes simétricas); o produto de matrizes é `@`.
7. No Tkinter, uma imagem do NumPy é mostrada com `Image.fromarray` e `ImageTk.PhotoImage`, guardando sempre uma referência ao `PhotoImage`.

## Glossário

**Array (`ndarray`):** tabela retangular de números do mesmo tipo, o objeto central do NumPy. **Bit e byte:** a menor unidade de memória (0 ou 1) e um grupo de 8 bits. **Borda:** mudança brusca de intensidade numa imagem. ***Broadcasting*:** regra que estica números e arrays menores até a forma de um array maior, para operar elemento a elemento. **Canal:** cada uma das camadas de cor (R, G ou B) de uma imagem. **Contraste:** diferença entre as partes claras e escuras de uma imagem. **Convolução:** operação que substitui cada pixel por uma soma ponderada da sua vizinhança. **`dtype`:** o tipo dos elementos de um array (`uint8`, `int64`, `float64`...). **Eixo:** cada uma das dimensões de um array; o eixo 0 é o das linhas. **Fatia (*slice*):** pedaço de um array escolhido com `início:fim:passo`. ***Kernel*:** matriz pequena de pesos usada na convolução. ***Padding* (moldura):** linhas e colunas acrescentadas em volta da imagem para que o kernel não saia dela. **Pixel:** cada ponto de uma imagem. **RGB:** modelo de cor por soma de luz vermelha, verde e azul. **Tensor:** aqui, um array de três ou mais dimensões. **Vetorização:** escrever a conta sobre o array inteiro em vez de um laço sobre os elementos. **Vista (*view*):** array que compartilha a memória de outro, como uma fatia.

## Exercícios

**Conceituais**

1. Uma foto colorida tem 3000 × 4000 pixels. Quantos bytes ela ocupa na memória como array `uint8`? E como `float64`? Por que as imagens usam `uint8`?
2. Explique, com as regras de broadcasting, por que `np.ones((5, 4, 3)) * np.array([2, 3, 4])` funciona e o que ele faz. E `np.ones((5, 4, 3)) * np.array([2, 3, 4, 5])`?
3. Por que a soma dos pesos de um kernel de desfoque deve ser 1? O que acontece com o brilho da imagem se a soma for 2? Qual a soma dos pesos do laplaciano, e o que isso diz sobre o resultado numa região uniforme?
4. Na Tabela [%s](#tab-c11-tempos), o ganho do NumPy é de 8 vezes no seno e de 26 na soma dos quadrados. Explique a diferença.

**Leia o código**

5. Sem rodar, diga o que cada expressão vale: `a = np.arange(12).reshape(3, 4)`; `a.shape`, `a[1]`, `a[:, 1]`, `a[-1, -1]` e `a[::2, ::3]`.
6. O código abaixo devia verificar que `v` é autovetor de `M`, mas imprime vetores diferentes. Ache o erro.
   ```python
   M = np.array([[2, 1], [0, 3]])
   autovalores, autovetores = np.linalg.eig(M)
   v = autovetores[0]
   print(M @ v, autovalores[0] * v)
   ```
7. O programador quis clarear uma foto somando 100 a todos os pixels com `clara = img + 100`, mas as partes mais claras ficaram escuras. Explique e corrija.

**Computacionais (no caderno do capítulo)**

8. Escreva `espelhar(img)`, que inverte a imagem da esquerda para a direita usando só fatias. Teste: espelhar duas vezes devolve a original; o pixel `[0, 0]` da espelhada é o `[0, -1]` da original.
9. Crie com arrays a bandeira de um país de três listras verticais (por exemplo, a da França ou a da Itália), com 300 × 450 pixels, e confira com `assert` a cor de um pixel de cada listra.
10. Aplique `sobel_x` e `sobel_y` à foto em tons de cinza e combine-os na **magnitude do gradiente**, $\sqrt{g_x^2 + g_y^2}$. Compare com o laplaciano: qual mostra os contornos com mais clareza?
11. Meça o tempo de `correlacao_lacos` e de `correlacao_rapida` com kernels de 3×3, 7×7 e 21×21. Como cada tempo cresce com o tamanho do kernel? Explique.
12. Acrescente ao visualizador um botão "Desfocar" (com `desfoque_pequeno`, canal por canal) e um botão "Salvar" que grave a imagem atual com `plt.imsave`.

## Leituras recomendadas

* @harris2020: o artigo que descreve o NumPy, seus arrays e o broadcasting, escrito pelos seus desenvolvedores.
* @vanderplas2016, cap. 2: introdução ao NumPy, com ótima explicação de broadcasting e de máscaras booleanas.
* @mckinney2022, cap. 4: os fundamentos do NumPy do ponto de vista de quem analisa dados.
* @gonzalez2018, caps. 2 e 3: o livro-texto clássico de processamento de imagens; o capítulo 3 trata de contraste e de filtragem espacial com kernels.
* @virtanen2020: o artigo do SciPy, cujo módulo `ndimage` faz a convolução da [Seção 11.8](#sec-c11-8) de forma eficiente.

## Fontes dos dados e das figuras

A foto de Grace Hopper (`dados/grace_hopper.jpg`) é o retrato oficial da Marinha dos Estados Unidos, em domínio público, copiado dos dados de exemplo distribuídos com o Matplotlib. A foto da jarra (`dados/jarra.jpg`, reduzida para 800 × 601 pixels) vem das notas de aula do autor. A Figura 11.1, o primeiro painel da Figura 11.2 e as Figuras 11.4 e 11.6 foram construídas com arrays (ilustrativas); a Figura 11.8 é uma captura real da janela do programa `programas/visualizador_imagens.py`. Os tempos da Tabela [%s](#tab-c11-tempos) foram medidos com `timeit` num notebook com processador Intel Core i7-10750H, Python 3.12 e NumPy 2.5. Todas as figuras podem ser regeneradas com `python gerar_figuras.py`; a origem das imagens está em `dados/LEIAME_dados.md`.
