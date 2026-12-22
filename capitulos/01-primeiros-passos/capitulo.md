---
title: "1. Primeiros passos e a primeira janela com Tkinter"
numbering:
  enumerator: "1.%s"
---

Este capítulo parte do zero. Supomos que você nunca escreveu uma linha de código: começamos instalando o Python e o Jupyter, o ambiente em que você vai escrever e rodar os programas do livro, e aprendemos as primeiras peças da linguagem: mandar o computador imprimir uma mensagem, fazer contas, guardar valores em **variáveis** e distinguir os **tipos** de valor (números inteiros, números com casas decimais, textos, verdadeiro e falso, listas).

Com essas peças já dá para construir algo que se parece com um programa de verdade: uma **janela**, com título, textos, botões e campos para o usuário digitar. Para isso usamos o **Tkinter**, a biblioteca de interfaces gráficas que vem junto com o Python. Você vai ver como os elementos de uma janela (os *widgets*) são criados, como organizá-los de três maneiras diferentes (`pack`, `grid` e `place`) e como ligar o que o usuário digita a uma variável do programa. No fim, um botão passa a fazer alguma coisa quando é clicado.

Os capítulos seguintes voltam a essas janelas várias vezes. O Capítulo 2 ensina o programa a tomar decisões e a repetir tarefas, num jogo de adivinhar números; o Capítulo 3 explica as **funções**, que aqui aparecem só como receita, e dá ao jogo uma janela.

:::{important} Neste capítulo você vai aprender a:
1. instalar o Python e o Jupyter e rodar código numa célula de um caderno;
2. usar `print`, fazer contas e guardar valores em variáveis;
3. reconhecer os tipos básicos do Python (`int`, `float`, `str`, `bool`, `list`, `tuple`) e usar `import` para trazer módulos;
4. criar uma janela com Tkinter, com rótulos, botões, campos de texto e caixas de marcar, organizados com `pack`, `grid` ou `place`;
5. ligar um *widget* a uma variável monitorada (`StringVar`, `IntVar`, `BooleanVar`) e fazer um botão executar uma ação.
:::

(sec-c01-1)=
## 1.1 Instalar o Python e o Jupyter

O **Python** é uma linguagem de programação: um conjunto de regras para escrever instruções que o computador executa. Para usá-lo, você instala no seu computador o **interpretador**, o programa que lê o que você escreveu e executa linha por linha. Há duas maneiras recomendadas de instalar (Tabela [%s](#tab-c01-instalar)), e qualquer uma serve para o livro inteiro:

:::{table} Duas maneiras de instalar o Python e o Jupyter.
:label: tab-c01-instalar

| | Anaconda | python.org |
|---|---|---|
| Onde baixar | [anaconda.com/download](https://www.anaconda.com/download) | [python.org/downloads](https://www.python.org/downloads/) |
| O que vem junto | Python, Jupyter e centenas de bibliotecas científicas (NumPy, Pandas, Matplotlib, SymPy) | só o Python; o resto você instala com `pip` |
| Instalar um pacote que falta | `conda install nome` | `pip install nome` |
:::

**Com o Anaconda**, basta baixar o instalador para o seu sistema (Windows, macOS ou Linux), aceitar as opções padrão e, ao final, abrir o **Anaconda Navigator** e clicar em *JupyterLab*. **Com o instalador do python.org**, no Windows marque a opção *Add python.exe to PATH* na primeira tela (sem ela, o comando `python` não é encontrado no terminal). Depois de instalar, abra um **terminal** (no Windows, o *Prompt de Comando* ou o *PowerShell*; no macOS e no Linux, o *Terminal*) e digite as duas linhas abaixo, uma de cada vez, apertando Enter depois de cada uma:

```text
pip install jupyterlab
jupyter lab
```

A primeira instala o JupyterLab; a segunda o abre no navegador. (No macOS e no Linux, o comando pode se chamar `pip3` e `python3`.) Para conferir a instalação, `python --version` mostra a versão instalada; todo o livro foi testado com o Python 3.12, e qualquer versão a partir da 3.10 serve.

O Tkinter, que usamos a partir da [Seção 1.5](#sec-c01-5), vem com o Python do python.org e com o Anaconda. Para testar, rode `python -m tkinter` no terminal: deve abrir uma pequena janela de demonstração. No Linux, o Python do sistema às vezes vem sem ele; no Ubuntu, instale com `sudo apt install python3-tk`.

(sec-c01-2)=
## 1.2 O caderno Jupyter: células e `print`

O **Jupyter** é um caderno eletrônico. No JupyterLab, escolha *File → New → Notebook* (e o *kernel* "Python 3", se ele perguntar). O caderno é uma sequência de **células**. Há dois tipos principais:

* **células de código**, onde você escreve Python e roda apertando **Shift+Enter**: o resultado aparece logo abaixo da célula;
* **células de texto** (*Markdown*), para escrever explicações, títulos e fórmulas, como num caderno de laboratório.

Os cadernos têm a extensão `.ipynb`. Cada capítulo deste livro tem um, chamado `pratica.ipynb`, com os exercícios do capítulo. Escreva na primeira célula:

```python
print("Olá, mundo!")
```

```text
Olá, mundo!
```

`print` é uma **função**: um comando com nome, seguido de parênteses, que recebe alguma coisa e faz algo com ela. Esta escreve na tela o que estiver dentro dos parênteses. O texto vai entre aspas (duplas `"` ou simples `'`, tanto faz) para o Python saber que é um texto, e não um nome de comando.

O Python também é uma calculadora. Numa célula, a última expressão é mostrada automaticamente, sem precisar de `print`:

```python
2 + 3 * 4
```

```text
14
```

A multiplicação é feita antes da soma, como na matemática; use parênteses para mudar a ordem: `(2 + 3) * 4` dá `20`. A Tabela [%s](#tab-c01-operadores) traz os operadores aritméticos.

:::{table} Operadores aritméticos do Python.
:label: tab-c01-operadores

| Operador | Operação | Exemplo | Resultado |
|---|---|---|---|
| `+` | soma | `7 + 2` | `9` |
| `-` | subtração | `7 - 2` | `5` |
| `*` | multiplicação | `7 * 2` | `14` |
| `/` | divisão | `7 / 2` | `3.5` |
| `//` | divisão inteira (descarta a parte fracionária) | `7 // 2` | `3` |
| `%` | resto da divisão | `7 % 2` | `1` |
| `**` | potência | `2 ** 10` | `1024` |
:::

Repare que o Python usa **ponto** como separador decimal: `3.5`, e não `3,5`. A vírgula tem outro papel, separar itens, como veremos. Tudo o que vem depois de `#` numa linha é um **comentário**: o Python ignora. Comentários, como os que aparecem nos programas deste livro, servem para explicar o código a quem lê, inclusive a você mesmo daqui a um mês.

**A ordem de execução importa.** O Jupyter executa as células na ordem em que você as roda, não na ordem em que aparecem na tela. O número entre colchetes à esquerda de cada célula, como `[3]`, diz em que ordem ela foi executada. Se o caderno ficar confuso, use *Kernel → Restart Kernel and Run All Cells* para rodar tudo de novo, de cima para baixo, a partir do zero.

(sec-c01-3)=
## 1.3 Variáveis e tipos

Uma **variável** é um nome que guarda um valor. Você cria a variável dando um valor a ela com o sinal `=`:

```python
x = 2
y = -3.004
z = "oi"
w = True
print(x)
print(y, z, w)
```

```text
2
-3.004 oi True
```

O `=` do Python não é a igualdade da matemática: ele quer dizer "guarde o valor da direita no nome da esquerda". Por isso `x = x + 1` faz sentido em Python (aumenta `x` de um), embora não faça como equação. Com vários itens separados por vírgula, `print` mostra todos na mesma linha, separados por um espaço. Os nomes de variáveis podem ter letras, dígitos e o sublinhado `_`, mas **não podem começar com dígito** (`1janela` é inválido) e **não podem ter espaço** (`primeira janela` é inválido; escreva `primeira_janela`). Letras maiúsculas e minúsculas são diferentes: `idade` e `Idade` são duas variáveis. Neste livro os nomes são em português, sem acento, e descrevem o que guardam: `numero_secreto` diz mais que `n`.

(sec-c01-3-1)=
### 1.3.1 Os tipos básicos

Cada valor tem um **tipo**, e o tipo decide o que se pode fazer com ele. Em Python você não declara o tipo: ele é descoberto pelo próprio valor. A função `type` diz qual é: com as variáveis acima, `type(x), type(y), type(z), type(w)` mostra `(int, float, str, bool)`. A Tabela [%s](#tab-c01-tipos) resume os tipos básicos.

:::{table} Os tipos básicos do Python.
:label: tab-c01-tipos

| Tipo | Nome | O que guarda | Exemplos |
|---|---|---|---|
| `int` | inteiro | números inteiros, de qualquer tamanho | `0`, `2`, `-24` |
| `float` | ponto flutuante | números com casas decimais | `2.2`, `3.0`, `-24.003` |
| `str` | *string* (cadeia de caracteres) | textos, entre aspas | `"oi"`, `'pyThOOOOn'`, `"2"` |
| `bool` | booleano | verdadeiro ou falso | `True`, `False` |
| `list` | lista | uma sequência de valores que pode ser alterada | `[7.5, 8.0, 6.0]` |
| `tuple` | tupla | uma sequência de valores que não pode ser alterada | `(3, 4)` |
:::

Repare que `"2"` é um texto, e não um número: está entre aspas. A diferença aparece quando operamos. Números se somam como esperado; textos também se "somam", mas o resultado é a **concatenação**, um texto colado no outro; e multiplicar um texto por um inteiro o repete (repare no espaço no início de `" oi"`):

```python
print(x + y)
print(z + z)
print(5 * " oi")
```

```text
-1.004
oioi
 oi oi oi oi oi
```

Um último detalhe sobre o `float`: o computador guarda esses números em binário, com um número fixo de algarismos, e por isso algumas contas simples saem com um erro minúsculo na última casa. `0.1 + 0.2` dá `0.30000000000000004`. Não é um defeito do Python, e sim da aritmética de ponto flutuante de todo computador: por isso, ao comparar dois `float`, verifica-se se estão próximos, e não se são exatamente iguais.

**O Python não vigia o tipo das variáveis.** Você pode guardar num nome um valor de outro tipo a qualquer momento: depois de `x = "oi"`, a mesma variável `x`, que guardava o inteiro 2, passa a guardar um texto, e `type(x)` dá `str`. Essa liberdade é cômoda, mas tem um preço: num programa longo, é fácil perder de vista o que uma variável guarda num dado momento. Na [Seção 1.9](#sec-c01-9) veremos que o Tkinter tem variáveis especiais que **avisam** quando o seu valor muda.

Para montar uma mensagem que mistura textos e números, a maneira mais prática é a **f-string**: um texto precedido da letra `f`, no qual o que estiver entre chaves `{ }` é calculado e inserido no lugar.

```python
nome = "Ada"
idade = 19
print(f"{nome} tem {idade} anos e daqui a 10 anos terá {idade + 10}.")
```

```text
Ada tem 19 anos e daqui a 10 anos terá 29.
```

:::{warning} Erro comum
**Somar texto com número.** Quem acabou de aprender que `+` cola textos tenta `print("Tenho " + idade + " anos")` e recebe:

```text
TypeError: can only concatenate str (not "int") to str
```

O Python não sabe "somar" um texto com um inteiro: ele não adivinha se você queria a conta ou a colagem. **Correção:** use uma f-string, `print(f"Tenho {idade} anos")`. Outro erro frequente é digitar o nome errado, por exemplo `print(Idade)` com I maiúsculo: o resultado é `NameError: name 'Idade' is not defined`. Leia sempre a **última linha** da mensagem de erro: ela diz o tipo do erro e, quase sempre, a causa.
:::

(sec-c01-3-2)=
### 1.3.2 Listas e tuplas

Uma **lista** guarda vários valores em sequência, entre colchetes e separados por vírgulas. Cada elemento tem uma posição, o **índice**, e **os índices começam do zero**: o primeiro elemento é o de índice 0.

```python
notas = [7.5, 8.0, 6.0]
print(notas[0], notas[2], len(notas))
notas[1] = 9.5          # troca o elemento de índice 1
print(notas)
```

```text
7.5 6.0 3
[7.5, 9.5, 6.0]
```

A função `len` dá o tamanho da lista, e uma lista pode misturar tipos, como `[2, 3, "vahid", "FAT", True]`. A **tupla** é parecida, mas usa parênteses e **não pode ser alterada** depois de criada. Serve para valores que andam juntos e não devem mudar, como as coordenadas de um ponto: com `ponto = (3, 4)`, `ponto[0]` vale `3`, mas tentar mudá-lo, com `ponto[0] = 10`, dá `TypeError: 'tuple' object does not support item assignment`. O Capítulo 2 mostra como percorrer uma lista elemento por elemento com o comando `for`.

(sec-c01-4)=
## 1.4 Módulos e `import`

Ninguém escreve tudo do zero. O Python vem com dezenas de **módulos** prontos (arquivos de código com funções para um assunto: matemática, números aleatórios, datas, janelas), e há centenas de milhares de **pacotes** escritos por outras pessoas e distribuídos gratuitamente. Para usar um módulo, você o traz para o seu programa com `import`:

```python
import math
print(math.sqrt(2), math.pi)
```

```text
1.4142135623730951 3.141592653589793
```

Depois do `import`, o que está dentro do módulo é acessado com **ponto**: `math.sqrt` é a função `sqrt` (raiz quadrada) do módulo `math`. Quando o nome do módulo é longo, é costume dar a ele um apelido com `as`; é o que faremos com o Tkinter: depois de `import tkinter as tk`, `tk.Tk` quer dizer `tkinter.Tk`. Módulos como `math`, `random` e `tkinter` fazem parte da **biblioteca padrão** e já vêm com o Python. Pacotes de fora precisam ser instalados uma vez, no terminal, com `pip install nome-do-pacote` (ou `conda install nome-do-pacote`, no Anaconda); depois disso, o `import` funciona. A documentação de cada pacote explica o que ele oferece e como usar; a da biblioteca padrão está em [docs.python.org](https://docs.python.org/pt-br/3/), com boa parte traduzida para o português.

(sec-c01-5)=
## 1.5 A primeira janela

Os programas que você usa no dia a dia têm uma **interface gráfica** (GUI, do inglês *graphical user interface*): janelas, botões, campos de texto, menus. O Tkinter é a biblioteca de interfaces gráficas que vem com o Python [@tkinterdocs]. Um programa Tkinter mínimo segue sempre as mesmas etapas, resumidas na Figura [%s](#fig-c01-1).

:::{figure} figuras/fig01_fluxo_tkinter.png
:label: fig-c01-1
:width: 95%

As etapas de um programa Tkinter: importar o módulo, criar a janela, dar um título (opcional), criar os *widgets*, posicioná-los e entregar o controle ao Tkinter com `mainloop()`.
:::

Em código (o programa está em `programas/primeira_janela.py`):

```python
import tkinter as tk

janela = tk.Tk()                 # cria a janela vazia
janela.title("GUI")              # título da janela (opcional)
rotulo = tk.Label(janela, text="Meu primeiro programa de Python usando Tkinter!")
rotulo.pack()                    # coloca o rótulo na janela
janela.mainloop()                # mostra a janela até o usuário fechá-la
```

O resultado está na Figura [%s](#fig-c01-2). Vamos ler o programa linha por linha.

:::{figure} figuras/fig02_primeira_janela.png
:label: fig-c01-2
:width: 50%

A primeira janela: um rótulo (`Label`) com uma frase, posicionado com `pack()`. A barra de título, com os botões de minimizar, maximizar e fechar, é desenhada pelo sistema operacional e muda de um computador para outro; nas figuras deste livro ela aparece numa versão simplificada.
:::

* `janela = tk.Tk()` cria uma janela vazia, já com os botões de fechar, maximizar e minimizar, e guarda essa janela na variável `janela`. Precisamos de um nome para ela porque vamos mexer nela depois: dar um título, colocar coisas dentro.
* `janela.title("GUI")` muda o título. Repare de novo no ponto: `title` é um **método** da janela, uma função que pertence a ela e age sobre ela.
* `tk.Label(janela, text="...")` cria um **rótulo**, um espaço com texto. Os valores entre parênteses são os **argumentos**: o primeiro diz a **qual janela** o rótulo pertence (um programa pode ter várias), e `text=` diz o que ele mostra. Argumentos escritos na forma `nome=valor` são **argumentos nomeados**; há muitos outros para o `Label`, como `bg` (cor de fundo), `fg` (cor do texto), `font`, `width` e `height`.
* `rotulo.pack()` coloca o rótulo na janela. Criar um *widget* não basta: enquanto ele não for posicionado, não aparece. O `pack` empilha os *widgets* de cima para baixo, centralizados.
* `janela.mainloop()` mostra a janela e fica esperando o usuário agir (clicar, digitar, fechar). É um laço (*loop*) que só termina quando a janela é fechada.

Trocar o rótulo por um **botão** é trocar `tk.Label` por `tk.Button`: `botao = tk.Button(janela, text="...")`, seguido de `botao.pack()`. O tamanho inicial da janela pode ser fixado com `janela.geometry("400x250")`, no formato `"larguraxaltura"`, em pixels. Por enquanto, clicar no botão não faz nada: ainda não dissemos **o que** ele deve fazer. Isso vem na [Seção 1.9](#sec-c01-9).

**Janelas no Jupyter.** Quando você roda numa célula um programa que chama `mainloop()`, a célula fica ocupada (aparece `[*]` à esquerda) até você fechar a janela; só então o caderno volta a responder. A janela às vezes abre **atrás** do navegador: procure-a na barra de tarefas. Por isso, nos cadernos do livro as células que abrem janelas levam o comentário `# Abre uma janela: rode no seu computador.` Os programas completos também estão na pasta `programas/` de cada capítulo, para rodar no terminal com `python nome_do_programa.py`; o Capítulo 3 explica como fazer isso.

(sec-c01-6)=
## 1.6 Os *widgets*

Os *widgets* são os elementos de uma janela: os mesmos que você vê em qualquer aplicativo ou página da web. A Tabela [%s](#tab-c01-widgets) traz os que usamos neste livro, e a Figura [%s](#fig-c01-3) mostra um exemplo de cada.

:::{table} Os *widgets* básicos do Tkinter. Todos são criados com `tk.Nome(pai, opções)`, em que o pai é a janela ou o quadro ao qual o *widget* pertence.
:label: tab-c01-widgets

| *Widget* | Para que serve | Opções frequentes |
|---|---|---|
| `Label` (rótulo) | mostrar um texto ou uma imagem | `text`, `font`, `fg`, `bg`, `width` |
| `Button` (botão) | executar uma ação quando é clicado | `text`, `command`, `fg`, `bg` |
| `Entry` (entrada) | receber uma linha de texto digitada | `width`, `show` (para senhas), `textvariable` |
| `Text` (texto) | receber ou mostrar várias linhas de texto | `width`, `height` (em caracteres e linhas) |
| `Checkbutton` (caixa de marcar) | ligar ou desligar uma opção | `text`, `variable`, `onvalue`, `offvalue` |
| `Canvas` (tela) | desenhar linhas, retângulos, círculos, imagens | `width`, `height`, `bg` |
| `Frame` (quadro) | agrupar outros *widgets* | `bd` (borda), `relief`, `width`, `height` |
:::

:::{figure} figuras/fig03_widgets.png
:label: fig-c01-3
:width: 45%

Um exemplo de cada *widget* básico, empilhados com `pack()` (programa `programas/vitrine_widgets.py`). No `Canvas`, um retângulo, uma elipse e uma linha; no `Frame`, um rótulo e um botão lado a lado.
:::

O programa da figura está em `programas/vitrine_widgets.py`. O texto inicial do `Entry` é posto com `entrada.insert(0, "Entry: uma linha de texto")` (o 0 é a posição, o início da linha), e o do `Text` com `texto.insert("1.0", "Text: várias linhas\nde texto,\n...")`. Os desenhos no `Canvas` são feitos com métodos `create_...`:

```python
tela = tk.Canvas(janela, width=240, height=90, bg="white")
tela.create_rectangle(10, 10, 90, 80, fill="lightblue")   # do canto (10, 10) ao (90, 80)
tela.create_oval(110, 10, 180, 80, fill="orange")         # elipse dentro desse retângulo
tela.create_line(190, 80, 230, 10, width=3)
tela.pack(pady=2)
```

O `"1.0"` do `Text` quer dizer "linha 1, coluna 0", e o `\n` dentro de um texto é uma **quebra de linha**. No `Canvas`, as coordenadas são em pixels, contadas a partir do **canto superior esquerdo**, com o eixo $y$ apontando **para baixo** (o contrário do plano cartesiano). O `pady=2` deixa 2 pixels de folga acima e abaixo de cada *widget*. A lista completa de *widgets* e opções está na documentação do Tkinter [@tkinterdocs].

(sec-c01-7)=
## 1.7 Organizar a janela: `pack` e `Frame`

Todo *widget* precisa ser posicionado por um **gerenciador de geometria**. O Tkinter tem três:

* **`pack()`**: empilha os *widgets* um depois do outro, de cima para baixo (ou da esquerda para a direita, com `side="left"`). É o mais simples, e o que usamos até aqui.
* **`grid()`**: organiza os *widgets* numa grade de linhas e colunas, como uma tabela ([Seção 1.8](#sec-c01-8)).
* **`place()`**: põe cada *widget* numa posição exata, em pixels ([Seção 1.10](#sec-c01-10)).

Para montar janelas menos triviais com `pack`, dividimos a janela em **quadros** (`Frame`): cada quadro é como uma pequena janela dentro da janela, com o seu próprio arranjo. No exemplo abaixo, um quadro de cima tem dois botões empilhados, e um quadro de baixo tem dois botões lado a lado (Figura [%s](#fig-c01-4)).

```python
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
janela.mainloop()
```

:::{figure} figuras/fig04_frames.png
:label: fig-c01-4
:width: 45%

Dois quadros (`Frame`) organizados com `pack`: no de cima, os botões 1 e 2 empilhados; no de baixo, os botões 3 e 4 lado a lado (`side="left"`). As opções `fg` e `bg` dão a cor do texto e a do fundo.
:::

O primeiro argumento de cada botão é o **pai**, o quadro em que ele vai morar. Quando o *widget* não é guardado numa variável, como os botões acima, podemos criar e posicionar na mesma linha: `tk.Button(...).pack()`. As cores podem ser dadas pelo nome em inglês (`"red"`, `"green"`, `"lightblue"`) ou pelo código hexadecimal (`"#2a6fdb"`).

:::{warning} Erro comum
**Criar e posicionar na mesma linha, e guardar o resultado.** É tentador escrever `quadro_de_cima = tk.Frame(janela).pack()`, mas o que fica guardado em `quadro_de_cima` é o valor devolvido por `pack()`, que é `None` (o "nada" do Python), e não o quadro. Os botões criados com `tk.Button(quadro_de_cima, ...)` vão parar direto na janela, fora do quadro, sem nenhum aviso; e, se você tentar usar a variável depois, por exemplo `quadro_de_cima.pack(side="bottom")`, recebe:

```text
AttributeError: 'NoneType' object has no attribute 'pack'
```

**Correção:** quando for usar o *widget* depois, crie numa linha e posicione na outra, como no exemplo acima. O encadeamento `tk.Button(...).pack()` só serve para *widgets* que você não vai mais mencionar.
:::

(sec-c01-8)=
## 1.8 Uma grade: `grid`

Daqui em diante, os trechos de código omitem as linhas que se repetem em todo programa Tkinter (`import tkinter as tk`, `janela = tk.Tk()`, o título e `janela.mainloop()`); o caderno do capítulo traz cada exemplo completo, pronto para rodar. O `grid` organiza os *widgets* como os elementos de uma matriz: cada um recebe uma linha (`row`) e uma coluna (`column`), numeradas **a partir de zero**. No exemplo abaixo, o texto de cada botão é a sua posição, linha e coluna (Figura [%s](#fig-c01-5), à esquerda):

```python
tk.Button(janela, text="00").grid(row=0, column=0)
tk.Button(janela, text="01").grid(row=0, column=1)
tk.Button(janela, text="10").grid(row=1, column=0)
tk.Button(janela, text="11").grid(row=1, column=1)
```

A grade é o arranjo natural de um **formulário**: rótulos numa coluna, campos na outra. O exemplo à direita da Figura [%s](#fig-c01-5) é uma tela de entrada com usuário e senha:

```python
tk.Label(janela, text="Usuário").grid(row=0, column=0, sticky="w")
tk.Entry(janela).grid(row=0, column=1)
tk.Label(janela, text="Senha").grid(row=1, column=0, sticky="w")
tk.Entry(janela, show="*").grid(row=1, column=1)
tk.Checkbutton(janela, text="Manter conectado").grid(row=2, column=0, columnspan=2)
```

:::{figure} figuras/fig05_grid.png
:label: fig-c01-5
:width: 75%

À esquerda, quatro botões numa grade $2\times 2$; o texto de cada um é a sua linha e a sua coluna. À direita, um formulário de entrada: rótulos na coluna 0, campos na coluna 1 e uma caixa de marcar que ocupa as duas colunas (`columnspan=2`).
:::

Três opções novas aparecem aqui. `show="*"` faz o `Entry` mostrar asteriscos no lugar das letras, como num campo de senha. `columnspan=2` faz um *widget* ocupar duas colunas (há também `rowspan`). E `sticky` diz a que lado da célula o *widget* "gruda", com os pontos cardeais em inglês: `"n"` (norte, em cima), `"s"` (sul), `"e"` (leste, direita) e `"w"` (oeste, esquerda), ou combinações como `"nw"`. Com `sticky="w"`, os rótulos ficam alinhados à esquerda. Não misture `pack` e `grid` no mesmo pai: o Tkinter recusa, com um erro. Use quadros (`Frame`) para combinar os dois.

(sec-c01-9)=
## 1.9 Variáveis monitoradas e botões que fazem alguma coisa

Na [Seção 1.3](#sec-c01-3) vimos que o Python não vigia as variáveis comuns. O Tkinter tem quatro tipos de **variável monitorada**, que guardam um valor e **avisam os widgets** quando ele muda: `tk.StringVar` (um texto, inicialmente `""`), `tk.IntVar` (um inteiro, inicialmente `0`), `tk.DoubleVar` (um `float`, inicialmente `0.0`) e `tk.BooleanVar` (um booleano, inicialmente `False`). O valor é lido com o método `get()` e mudado com `set()`; o valor inicial pode ser dado na criação, com `value=`:

```python
numero = tk.IntVar(janela, value=25)
texto = tk.StringVar(janela, value="Olá!")
print(numero.get(), texto.get())
numero.set(100)
texto.set("Python")
print(numero.get() + 1, texto.get())
```

```text
25 Olá!
101 Python
```

As variáveis monitoradas precisam de uma janela já criada: escrever `tk.StringVar()` antes de `tk.Tk()` dá `RuntimeError: Too early to create variable: no default root window`. A vantagem dessas variáveis aparece quando as ligamos a um *widget*. A opção `textvariable` de um `Label` ou de um `Entry` faz o *widget* mostrar o valor da variável, e um `Entry` ligado a uma variável **altera** essa variável quando o usuário digita. No exemplo abaixo, o rótulo e o campo de entrada compartilham a mesma `StringVar`; tudo o que você digitar no campo aparece, ao mesmo tempo, no rótulo (Figura [%s](#fig-c01-6)):

```python
texto = tk.StringVar(janela, value="olá")
tk.Label(janela, textvariable=texto).pack()
tk.Entry(janela, textvariable=texto).pack()
```

:::{figure} figuras/fig06_textvariable.png
:label: fig-c01-6
:width: 45%

Um rótulo e um campo de entrada ligados à mesma `StringVar`: o que se digita no campo aparece no rótulo.
:::

Com o `Checkbutton`, a ligação usa a opção `variable`: `tk.Checkbutton(janela, text="Machine Learning", variable=opcao)`, com `opcao = tk.IntVar(janela)`. Quando a caixa é marcada, a variável recebe o valor de `onvalue` (por padrão, `1`, que numa `BooleanVar` vira `True`); quando é desmarcada, o de `offvalue` (`0` ou `False`).

Agora o botão. Para que um botão faça alguma coisa, passamos a ele, na opção `command`, o **nome de uma função**: o Tkinter chama essa função a cada clique. Uma função é uma sequência de comandos com um nome, criada com a palavra `def`. Por enquanto, use-a como **receita**: escreva `def`, o nome, `():`, e embaixo, com quatro espaços de recuo, os comandos que o botão deve executar. O Capítulo 3 explica as funções em detalhe; o `if`/`else` dentro dela, que escolhe uma de duas mensagens, é o assunto do Capítulo 2.

O programa `programas/entrar.py` junta tudo: um formulário com um campo de usuário, uma caixa de marcar e um botão que escreve uma mensagem de boas-vindas (Figura [%s](#fig-c01-7)).

```python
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
```

:::{figure} figuras/fig07_login.png
:label: fig-c01-7
:width: 45%

O formulário de `programas/entrar.py` depois de digitar "Ada", marcar a caixa e clicar em *Entrar*: a função `entrar` lê as duas variáveis com `get()` e escreve a mensagem com `set()`.
:::

Siga o caminho de um clique: o usuário digita no `Entry`, e o texto vai para `usuario`; marca a caixa, e `lembrar` passa a valer `True`; clica no botão, e o Tkinter chama `entrar()`, que lê as duas variáveis e muda `mensagem`; como o último rótulo está ligado a `mensagem`, o texto azul muda na hora. Nenhuma linha do programa manda "redesenhar o rótulo": a variável monitorada cuida disso. Esse modo de programar, em que o programa fica parado esperando o usuário e reage a cada ação dele, chama-se **programação orientada a eventos**, e a função chamada pelo botão é um *callback*. O Capítulo 4 trata dos eventos de mouse e de teclado. Repare que escrevemos `command=entrar`, **sem parênteses**. Com parênteses, `command=entrar()` executaria a função uma vez, na hora de criar o botão, e entregaria ao botão o resultado (`None`): o botão não faria nada ao ser clicado, e nenhuma mensagem de erro apareceria.

:::{tip} Ideia-chave
Um programa com janela não é executado de cima para baixo e pronto: ele monta a interface, entrega o controle ao `mainloop()` e passa a **reagir** ao usuário. O que acontece a cada clique fica numa função ligada ao *widget* (`command=`), e as variáveis monitoradas levam os valores entre os *widgets* e essa função.
:::

(sec-c01-10)=
## 1.10 Posição exata: `place`

O terceiro gerenciador, `place`, põe cada *widget* numa posição dada em pixels: `x` é a distância à borda esquerda e `y` a distância ao topo, medidas até o **canto superior esquerdo** do *widget*. A origem, onde `x` e `y` valem zero, é o canto superior esquerdo do quadro ou da janela, como no `Canvas`.

```python
quadro = tk.Frame(janela, width=200, height=150)
quadro.pack()
rotulo1 = tk.Label(quadro, text="Estou em (0, 0)", bg="red")
rotulo1.place(x=0, y=0)
rotulo2 = tk.Label(quadro, text="Estou em (75, 75)", bg="yellow")
rotulo2.place(x=75, y=75)
```

:::{figure} figuras/fig08_place.png
:label: fig-c01-8
:width: 45%

Dois rótulos posicionados com `place` dentro de um quadro de 200 × 150 pixels. A posição é a do canto superior esquerdo de cada rótulo, medida a partir do canto superior esquerdo do quadro.
:::

O quadro precisa de `width` e `height` explícitos: com `place`, os *widgets* de dentro não "empurram" as bordas do quadro, que sem essas opções ficaria com tamanho zero. O `place` dá controle total, mas a interface não se adapta quando a janela muda de tamanho ou quando a fonte do sistema é maior. Na prática, `grid` e `pack` resolvem a maior parte dos casos, e `place` fica para ajustes finos, como um *widget* sobreposto a outro.

(sec-c01-11)=
## 1.11 Prática computacional

O caderno deste capítulo (`pratica.ipynb`) começa pelas peças da linguagem e termina nas janelas. As células que abrem janelas estão marcadas com `# Abre uma janela: rode no seu computador.`; o resto roda em qualquer lugar. A instrução `assert`, usada nos testes do caderno, recebe uma comparação: se ela for verdadeira, nada acontece; se for falsa, o programa para com um `AssertionError`. Por exemplo, `assert 2 + 2 == 4` passa em silêncio. O sinal `==`, que compara dois valores, é explicado no Capítulo 2. As tarefas:

1. **Primeiras contas:** usar o Python como calculadora (a conversão de 100 °F para Celsius, a área de um círculo com `math.pi`) e conferir os resultados com `assert`.
2. **Tipos:** prever o tipo e o valor de expressões como `7 / 2`, `7 // 2`, `"7" * 2` e `True + True`, e conferir com `type`.
3. **Listas e tuplas:** acessar e trocar elementos, medir com `len`, provocar e ler o erro de alterar uma tupla.
4. **Mensagens com f-strings:** montar a mensagem de boas-vindas da [Seção 1.9](#sec-c01-9) a partir de um nome e de um valor booleano, com testes.
5. **Janelas:** reproduzir as Figuras [%s](#fig-c01-2) a [%s](#fig-c01-8) e modificá-las (cores, fontes, posições).

:::{note} Trabalhando com um assistente de programação
Assistentes de programação (chatbots e editores com sugestões automáticas) escrevem interfaces Tkinter com facilidade, e por isso mesmo é preciso conferir. Antes de pedir uma janela, **descreva o que ela deve mostrar** (quais *widgets*, em que posição, o que cada botão faz) e diga o que você vai verificar: por exemplo, "ao clicar em Entrar com o nome Ada e a caixa marcada, o rótulo mostra `Bem-vindo, Ada! Vou lembrar de você.`". Erros típicos dos assistentes neste assunto: usar `from tkinter import *` (funciona, mas mistura os nomes do Tkinter com os seus); encadear `Frame(...).pack()` e guardar o resultado ([Seção 1.7](#sec-c01-7)); escrever `command=funcao()` com parênteses; misturar `pack` e `grid` no mesmo pai; criar `StringVar` antes de `Tk()`; e, no Jupyter, esquecer que a célula com `mainloop()` só termina quando a janela é fechada. Peça também que a lógica (montar a mensagem, fazer a conta) fique numa função separada da janela: assim você consegue testá-la sem abrir janela nenhuma, como no caderno.
:::

## Resumo do capítulo

1. O Python pode ser instalado pelo Anaconda (com Jupyter e bibliotecas científicas) ou pelo python.org (com `pip install jupyterlab`). Um caderno Jupyter é feito de células de código e de texto; Shift+Enter roda a célula.
2. `print` mostra valores na tela; numa célula, a última expressão é mostrada sozinha. Os operadores aritméticos são `+ - * / // % **`, e o separador decimal é o ponto.
3. Uma variável é um nome para um valor, criada com `=`. Os tipos básicos são `int`, `float`, `str`, `bool`, `list` e `tuple`; `type` diz o tipo. O Python não vigia o tipo das variáveis.
4. Listas e tuplas são sequências indexadas a partir de zero; listas podem ser alteradas, tuplas não. f-strings (`f"... {expressao} ..."`) montam textos com valores.
5. `import` traz um módulo (`import tkinter as tk`); pacotes de fora se instalam com `pip` ou `conda`.
6. Um programa Tkinter cria a janela (`tk.Tk()`), cria os *widgets* (`Label`, `Button`, `Entry`, `Text`, `Checkbutton`, `Canvas`, `Frame`), posiciona-os (`pack`, `grid` ou `place`) e chama `mainloop()`.
7. Variáveis monitoradas (`StringVar`, `IntVar`, `DoubleVar`, `BooleanVar`) ligam widgets e programa, com `get()`, `set()`, `textvariable` e `variable`. A opção `command` de um botão recebe o nome de uma função (sem parênteses), chamada a cada clique.

## Glossário

**Argumento:** valor passado a uma função entre os parênteses. **Argumento nomeado:** argumento na forma `nome=valor`, como `text="oi"`. ***Callback*:** função entregue a um *widget* para ser chamada quando o usuário age (por exemplo, `command=entrar`). **Célula:** unidade de um caderno Jupyter; de código ou de texto. **Comentário:** texto depois de `#`, ignorado pelo Python. **f-string:** texto precedido de `f`, em que as expressões entre chaves são calculadas e inseridas. **Gerenciador de geometria:** o mecanismo que posiciona os *widgets* (`pack`, `grid`, `place`). **Índice:** posição de um elemento numa sequência, contada a partir de zero. **Interface gráfica (GUI):** janelas, botões e campos com que o usuário interage. **Interpretador:** o programa que lê e executa código Python. ***Kernel*:** o processo que executa o código de um caderno Jupyter. **Lista:** sequência alterável de valores, entre colchetes. **Método:** função que pertence a um objeto e se chama com ponto (`janela.title(...)`). **Módulo:** arquivo de código reutilizável, trazido com `import`. **Pacote:** conjunto de módulos distribuído para instalação (`pip install`). **Programação orientada a eventos:** estilo em que o programa espera ações do usuário e reage a elas. **String (`str`):** texto, entre aspas. **Tipo:** a espécie de um valor, que decide as operações possíveis. **Tupla:** sequência não alterável de valores, entre parênteses. **Variável:** nome que guarda um valor. **Variável monitorada:** variável do Tkinter que avisa os *widgets* ligados a ela quando muda. ***Widget*:** elemento de uma janela (rótulo, botão, campo...).

## Exercícios

**Conceituais**

1. Qual a diferença entre uma célula de código e uma célula de texto num caderno Jupyter? Por que o número entre colchetes ao lado de uma célula importa?
2. Explique por que `x = x + 1` faz sentido em Python mas não como equação matemática.
3. Classifique o tipo de cada valor: `3`, `3.0`, `"3"`, `[3]`, `(3, 4)`, `True`. Quais deles podem ser somados com `3` sem erro?
4. Qual a diferença entre uma lista e uma tupla? Dê um exemplo de dado que você guardaria em cada uma.
5. Por que um programa Tkinter termina com `mainloop()`? O que acontece com as linhas escritas depois dele?
6. Compare `pack`, `grid` e `place`. Qual você usaria para uma calculadora com 16 botões em 4 linhas? E para uma barra com três botões lado a lado?
7. Qual a vantagem de ligar um `Label` a uma `StringVar` (com `textvariable`) em vez de passar o texto com `text=`?

**Leia o código**

8. Sem rodar, diga o que cada linha imprime:
   ```python
   a = 7
   b = 2
   print(a / b, a // b, a % b, a ** b)
   print("a" * b + "!")
   notas = [5, 8, 10]
   notas[0] = notas[2] - notas[1]
   print(notas, len(notas))
   ```
9. O programa abaixo deveria mostrar dois botões dentro de um quadro com borda, mas os botões aparecem fora dele. Ache o erro e corrija.
   ```python
   janela = tk.Tk()
   quadro = tk.Frame(janela, bd=3, relief="ridge").pack(padx=10, pady=10)
   tk.Button(quadro, text="Sim").pack(side="left")
   tk.Button(quadro, text="Não").pack(side="left")
   janela.mainloop()
   ```
10. Ao abrir a janela abaixo, a mensagem "Clicou!" aparece uma vez, sozinha, e clicar no botão não faz nada. Por quê? Corrija.
    ```python
    def avisar():
        print("Clicou!")

    janela = tk.Tk()
    tk.Button(janela, text="Clique", command=avisar()).pack()
    janela.mainloop()
    ```

**Computacionais (no caderno do capítulo)**

11. Escreva uma célula que guarde o raio de um círculo numa variável e imprima, com uma f-string, o perímetro e a área, com duas casas decimais (use `{area:.2f}` dentro da f-string). Teste com raio 1 (a área deve ser `3.14`).
12. Monte uma janela com um `Canvas` de 300 × 200 pixels e desenhe uma casa: um quadrado, um triângulo como telhado (`create_polygon` com as três pontas) e uma porta. Lembre-se de que o eixo $y$ do `Canvas` aponta para baixo.
13. Refaça o formulário da Figura [%s](#fig-c01-5) com um campo de senha e uma `StringVar` ligada a ele. Acrescente um botão *Mostrar* que escreve num rótulo quantos caracteres a senha tem (use `len`), sem mostrar a senha.
14. Monte com `grid` o teclado numérico de um telefone: botões de 1 a 9 em três linhas e o 0 na quarta linha, centralizado (dica: `column=1`). O Capítulo 9 usa a mesma ideia para uma calculadora.

## Leituras recomendadas

* @pythondocs: o tutorial oficial do Python, com tradução para o português; o capítulo 3 cobre números, textos e listas.
* @tkinterdocs: a documentação oficial do Tkinter, com a lista de *widgets* e de opções.
* @sweigart2019, cap. 1: uma introdução muito acessível ao Python, para quem nunca programou.
* @matthes2023, caps. 1 a 3: instalação, variáveis, tipos e listas, com exercícios curtos.
* @downey2015, caps. 1 e 2: valores, tipos e variáveis, com atenção ao vocabulário da computação.

## Fontes dos dados e das figuras

Este capítulo não usa dados externos. A Figura [%s](#fig-c01-1) é um diagrama desenhado com Matplotlib; as Figuras [%s](#fig-c01-2) a [%s](#fig-c01-8) são capturas reais das janelas Tkinter montadas com o código do texto, feitas no Linux (Tk 8.6) numa tela virtual; a barra de título, que nessa tela não existe, foi desenhada pelo script de captura com o título real de cada janela. Em outros sistemas a barra de título e as fontes mudam. Todas podem ser regeneradas com `python gerar_figuras.py`, que precisa de uma tela (real ou virtual, como o Xvfb).

O roteiro do capítulo (os widgets apresentados um a um e os três gerenciadores de geometria, `pack`, `grid` e `place`) segue a ideia do tutorial de @sharma2019, que serviu de base às notas de aula que deram origem a este livro; o texto e o código foram reescritos.
