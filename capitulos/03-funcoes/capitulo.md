---
title: "3. Funções e o Tkinter em ação"
numbering:
  enumerator: "3.%s"
---

Nos dois primeiros capítulos você usou muitas funções sem escrever nenhuma: `print()`, `len()`, `range()`, `random.randint()`, `input()`. Cada uma esconde atrás de um nome curto um pedaço de código que alguém escreveu uma vez e que todo mundo reaproveita. No Capítulo 1 você também já passou uma função para um botão do Tkinter, como receita, no parâmetro `command`. Este capítulo mostra como **criar as suas próprias funções** e explica, agora com todos os detalhes, o que acontece quando um botão chama uma delas.

A primeira metade é sobre a linguagem: `def`, parâmetros, `return`, valores padrão, escopo das variáveis e duas formas compactas muito usadas em Python, as funções `lambda` e as *list comprehensions*. A segunda metade põe as funções para trabalhar numa janela: um botão que cria rótulos, um contador de cliques e, por fim, o jogo de adivinhar um número do Capítulo 2, agora com interface gráfica. O capítulo termina tirando o programa do Jupyter: você vai rodá-lo no terminal e transformá-lo num executável que abre com um duplo clique.

:::{important} Neste capítulo você vai aprender a:
1. definir funções com `def`, com parâmetros, valores padrão e `return`, e chamá-las com argumentos posicionais e nomeados;
2. distinguir variáveis locais e globais e saber quando (e por que raramente) usar `global`;
3. escrever funções curtas com `lambda` e transformar listas com *list comprehensions*;
4. ligar botões do Tkinter a funções e separar a lógica de um programa da sua interface;
5. rodar um arquivo `.py` no terminal e criar um executável com o PyInstaller.
:::

(sec-c03-1)=
## 3.1 Por que escrever funções

Uma **função** é um bloco de código com nome, que executa uma tarefa e pode ser chamado quantas vezes você quiser. A ideia é a mesma das funções do cálculo: $f(x) = x^3$ recebe um número e devolve outro. Em programação a função pode, além disso, fazer coisas que não são contas: mostrar uma mensagem, criar um rótulo numa janela, salvar um arquivo.

Há três boas razões para escrever funções. A primeira é **não repetir código**: se a mesma conta aparece em cinco lugares e tem um erro, você corrige cinco vezes; numa função, corrige uma. A segunda é **dar nome a uma ideia**: `cubo(5)` diz o que acontece, e programas com bons nomes de funções se leem quase como texto. A terceira é **testar por partes**: uma função pequena pode ser testada sozinha, com entradas cuja resposta você conhece. É assim que os cadernos deste livro trabalham, com testes `assert` para cada função.

(sec-c03-2)=
## 3.2 Definir e chamar uma função

Uma função se define com a palavra-chave `def`, seguida do nome, dos **parâmetros** entre parênteses e de dois-pontos. As linhas de baixo, recuadas com quatro espaços (a mesma indentação do `if` e do `for` do Capítulo 2), formam o **corpo** da função:

```python
def cumprimentar(nome):
    print(f"Oi, {nome}!")

cumprimentar("Vahid")
cumprimentar("Ana")
```

```text
Oi, Vahid!
Oi, Ana!
```

O `def` só **define** a função: guarda o corpo sob o nome `cumprimentar`, sem executá-lo. O corpo roda quando a função é **chamada**, escrevendo o nome seguido de parênteses com os **argumentos**. Em cada chamada, o parâmetro `nome` recebe o argumento daquela chamada: `"Vahid"` na primeira, `"Ana"` na segunda. A Figura [%s](#fig-c03-1) mostra as partes de uma definição e de uma chamada.

:::{figure} figuras/fig01_anatomia_funcao.png
:label: fig-c03-1
:width: 90%

As partes de uma função. A definição (azul) começa com `def`, o nome e o parâmetro entre parênteses; o corpo é recuado; `return` devolve o resultado. A chamada (laranja) passa o argumento 5, e o valor devolvido é guardado em `volume`.
:::

A linha entre aspas triplas logo abaixo do `def` é a **docstring**, uma frase que diz o que a função faz. Ela não muda o funcionamento, mas aparece quando alguém pede ajuda sobre a função (`help(cubo)`) e é o primeiro lugar onde um leitor procura. Os programas deste livro têm docstrings em todas as funções.

Como os nomes de variáveis, os nomes de funções vão em letras minúsculas, sem acento, com palavras separadas por `_`, e de preferência com um verbo: `cumprimentar`, `converter_temperatura`, `criar_rotulo`.

(sec-c03-3)=
## 3.3 Devolver um valor: `return`

A função `cumprimentar` mostra uma mensagem na tela, mas não entrega nada a quem a chamou. A maioria das funções úteis faz o contrário: calcula um valor e o **devolve** com `return`, para que o resto do programa o use.

```python
def cubo(numero):
    resultado = numero ** 3
    return resultado

volume = cubo(5)
print(volume)
print(cubo(2) + cubo(3))
```

```text
125
35
```

Quando o Python encontra `return`, a função termina na hora e a chamada `cubo(5)` passa a valer o que veio depois do `return`. Por isso `cubo(2) + cubo(3)` funciona: as duas chamadas viram 8 e 27 antes da soma. O operador `**` é a potência.

Uma função sem `return` devolve um valor especial, `None` ("nada"). Com `x = cumprimentar("Ana")`, a frase aparece na tela, porque o corpo tem um `print`, mas `x` fica valendo `None`.

:::{warning} Erro comum
Usar `print` onde deveria haver `return`. A função abaixo **mostra** o cubo, mas não o devolve:

```python
def cubo_errado(numero):
    print(numero ** 3)

resultado = cubo_errado(2) + 1
```

```text
8
Traceback (most recent call last):
  File "exemplo.py", line 4, in <module>
    resultado = cubo_errado(2) + 1
                ~~~~~~~~~~~~~~~^~~
TypeError: unsupported operand type(s) for +: 'NoneType' and 'int'
```

(Nas mensagens de erro deste livro, o caminho completo do arquivo foi encurtado para o nome dele.) Leia a mensagem de baixo para cima: a última linha diz o tipo do erro, e as de cima dizem em que linha ele aconteceu. O 8 aparece na tela, mas `cubo_errado(2)` vale `None`, e o Python não sabe somar `None` com 1 (`NoneType` é o tipo de `None`). **Correção:** troque `print(numero ** 3)` por `return numero ** 3`. Regra prática: uma função que calcula algo devolve o resultado; quem a chama decide se vai mostrá-lo.
:::

Uma função pode devolver mais de um valor de uma vez, separando-os por vírgula. O Python os junta numa tupla (Capítulo 1), que você pode desmontar em várias variáveis:

```python
def dividir(a, b):
    quociente = a // b
    resto = a % b
    return quociente, resto

q, r = dividir(17, 5)
```

Aqui `//` é a divisão inteira e `%` o resto; depois da chamada, `q` vale 3 e `r` vale 2, porque $17 = 3 \times 5 + 2$. O jogo da [Seção 3.11](#sec-c03-11) usa essa forma para devolver, ao mesmo tempo, a mensagem para o jogador e o número de chances que sobram.

(sec-c03-4)=
## 3.4 Parâmetros, valores padrão e argumentos nomeados

Uma função pode ter vários parâmetros, separados por vírgula. Um parâmetro pode também ter um **valor padrão**, usado quando a chamada não informa aquele argumento:

```python
def cumprimentar(nome, saudacao="Oi"):
    return f"{saudacao}, {nome}!"

print(cumprimentar("Ana"))
print(cumprimentar("Ana", "Bom dia"))
print(cumprimentar(saudacao="Boa noite", nome="Bruno"))
```

```text
Oi, Ana!
Bom dia, Ana!
Boa noite, Bruno!
```

Nas duas primeiras chamadas os argumentos são **posicionais**: o primeiro vai para `nome`, o segundo para `saudacao`. Na terceira eles são **nomeados** (`parametro=valor`), e aí a ordem não importa. Você já usou argumentos nomeados muitas vezes sem saber o nome: em `tk.Label(janela, text="Olá")`, o `text="Olá"` é um argumento nomeado da função que cria o rótulo, e os outros parâmetros do `Label` (cor, fonte, tamanho) ficam com os valores padrão.

Os parâmetros com valor padrão vêm sempre **depois** dos parâmetros sem valor padrão; `def cumprimentar(saudacao="Oi", nome)` é um erro de sintaxe.

Se a chamada tiver menos argumentos do que os parâmetros sem valor padrão, o Python para com uma mensagem que diz exatamente o que falta. Com a primeira versão de `cumprimentar`, a chamada `cumprimentar()` produz `TypeError: cumprimentar() missing 1 required positional argument: 'nome'`.

(sec-c03-5)=
## 3.5 Funções que recebem listas

Uma função pode receber uma lista e trabalhar com os seus elementos. A função abaixo multiplica por 2 cada elemento da lista que recebe:

```python
def dobrar_elementos(itens):
    for i in range(len(itens)):
        itens[i] = itens[i] * 2

numeros = [1, 2, 3, 4, 5]
resposta = dobrar_elementos(numeros)
print(numeros)
print(resposta)
```

```text
[2, 4, 6, 8, 10]
None
```

Repare em duas coisas. A função não tem `return` (por isso `resposta` é `None`), e mesmo assim a lista `numeros` mudou. Isso acontece porque o parâmetro `itens` não é uma cópia da lista: é **outro nome para a mesma lista**. Ao alterar `itens[i]`, a função altera a lista de quem a chamou. Se você chamar `dobrar_elementos([1, 2, 3])` passando a lista direto, a lista é dobrada e depois perdida, porque nenhuma variável aponta para ela.

Muitas vezes é mais seguro não mexer na lista original e **devolver uma lista nova**, montada dentro da função e entregue com `return`. Seja qual for a escolha, diga na docstring se a função altera a lista recebida. A [Seção 3.8](#sec-c03-8) mostra como montar a lista nova em uma linha.

(sec-c03-6)=
## 3.6 Escopo: variáveis locais e globais

As variáveis criadas dentro de uma função, incluindo os parâmetros, são **locais**: existem só enquanto a função roda e só lá dentro.

```python
def area_do_circulo(raio):
    pi = 3.14159
    area = pi * raio ** 2
    return area

print(area_do_circulo(2))
print(area)
```

```text
12.56636
Traceback (most recent call last):
  File "exemplo.py", line 7, in <module>
    print(area)
          ^^^^
NameError: name 'area' is not defined
```

Fora da função, `area` não existe. Isso é uma proteção: você pode usar nomes como `area`, `i` ou `resultado` dentro de várias funções sem que uma atrapalhe a outra. A região do programa onde um nome vale se chama **escopo**. As variáveis criadas fora de qualquer função são **globais**: valem no arquivo inteiro e podem ser **lidas** de dentro das funções.

Ler uma variável global é permitido; **atribuir** a ela de dentro de uma função não é, a menos que você avise. Quando o Python vê uma atribuição `chances = ...` dentro de uma função, ele conclui que `chances` é local àquela função:

:::{warning} Erro comum
Alterar uma variável global dentro de uma função sem declará-la:

```python
chances = 3

def perder_chance():
    chances = chances - 1

perder_chance()
```

```text
Traceback (most recent call last):
  File "exemplo.py", line 6, in <module>
    perder_chance()
  File "exemplo.py", line 4, in perder_chance
    chances = chances - 1
              ^^^^^^^
UnboundLocalError: cannot access local variable 'chances' where it is not associated with a value
```

Por causa da atribuição, `chances` é local em `perder_chance`; o lado direito tenta ler essa variável local antes de ela ter valor. **Correção:** declare `global chances` na primeira linha do corpo (aí, depois de duas chamadas, `chances` vale 1), ou, melhor ainda, receba o valor como parâmetro e devolva o novo valor com `return`.
:::

Use `global` com parcimônia: uma função que só conversa com o resto do programa por parâmetros e `return` é muito mais fácil de testar e de reaproveitar. Há, porém, um lugar onde `global` (ou as variáveis do Tkinter, como `IntVar`) é quase inevitável: as funções chamadas por botões, que não recebem argumentos e cujo `return` ninguém lê. Você verá isso na [Seção 3.11](#sec-c03-11).

(sec-c03-7)=
## 3.7 Funções `lambda`

Para funções de uma linha só, que apenas calculam e devolvem uma expressão, o Python tem uma forma curta, a **função `lambda`** (ou função anônima):

```python
dobro = lambda x: 2 * x
print(dobro(3))
```

```text
6
```

Antes dos dois-pontos vêm os parâmetros; depois, a expressão devolvida (sem escrever `return`). `dobro = lambda x: 2 * x` equivale a `def dobro(x): return 2 * x`. Para dar nome a uma função, prefira `def`, que permite docstring e várias linhas. A `lambda` brilha quando a função é passada **como argumento** para outra e só é usada ali. Por exemplo, `sorted` ordena uma lista e aceita, no parâmetro `key`, uma função que diz qual valor usar na comparação:

```python
notas = [("Ana", 7.5), ("Bruno", 9.0), ("Carla", 6.0)]
print(sorted(notas, key=lambda aluno: aluno[1]))
```

```text
[('Carla', 6.0), ('Ana', 7.5), ('Bruno', 9.0)]
```

Cada elemento é uma tupla `(nome, nota)`, e a `lambda` diz a `sorted` que compare pelas notas (o elemento de índice 1). Você vai usar `lambda` do mesmo jeito, como argumento, nos botões da [Seção 3.9](#sec-c03-9).

(sec-c03-8)=
## 3.8 *List comprehension*

Criar uma lista nova aplicando uma operação a cada elemento de outra é tão comum que o Python tem uma sintaxe própria para isso, a ***list comprehension*** (algo como "lista por compreensão"):

```python
lista1 = [1, 2, 3, 4, 5, 6]
lista2 = [2 * x for x in lista1]
print(lista2)
```

```text
[2, 4, 6, 8, 10, 12]
```

Leia da esquerda para a direita: "a lista de `2 * x` para cada `x` em `lista1`". O resultado é uma lista nova; `lista1` não muda (compare com `dobrar_elementos`, da [Seção 3.5](#sec-c03-5)). A Tabela [%s](#tab-c03-1) compara as duas formas.

:::{table} O mesmo cálculo com um laço `for` e com uma *list comprehension*.
:label: tab-c03-1

| Tarefa | Com `for` e `append` | Com *list comprehension* |
|---|---|---|
| dobrar | `nova = []`, depois `for x in lista1:` e, recuado, `nova.append(2 * x)` | `[2 * x for x in lista1]` |
| só os pares | o mesmo, com `if x % 2 == 0:` antes do `append` | `[x for x in lista1 if x % 2 == 0]` |
:::

Um `if` no fim filtra os elementos: só entram na lista nova os que satisfazem a condição. Com `lista1` acima, `[x for x in lista1 if x % 2 == 0]` vale `[2, 4, 6]`. A expressão da frente pode ser qualquer conta, inclusive uma chamada de função, como em `[cubo(n) for n in range(1, 6)]`.

No começo a sintaxe parece estranha; depois de algum uso, você vai preferi-la ao laço sempre que o objetivo for **montar uma lista**. Para laços que fazem outras coisas (mostrar mensagens, mudar uma janela), continue usando o `for`.

(sec-c03-9)=
## 3.9 Botões que chamam funções

Agora as funções vão trabalhar numa janela. No Capítulo 1 você criou botões com `tk.Button` e viu, como receita, o parâmetro `command`. Com o que você sabe agora, a receita fica clara: `command` recebe **uma função**, e o Tkinter a chama a cada clique. Uma função passada a outra para ser chamada mais tarde se chama ***callback*** (função de retorno). O programa `programas/botao_rotulo.py` cria um rótulo novo a cada clique:

```python
import tkinter as tk

janela = tk.Tk()
janela.title("Botão em ação")

def criar_rotulo():
    """Cria um rótulo novo embaixo dos que já existem."""
    tk.Label(janela, text="A FAT é linda!").pack()

tk.Button(janela, text="Clique aqui!", command=criar_rotulo).pack(padx=80, pady=5)

janela.mainloop()
```

Clique várias vezes no botão: cada clique chama `criar_rotulo`, que cria e empacota mais um rótulo (Figura [%s](#fig-c03-2)).

:::{figure} figuras/fig02_botao_rotulo.png
:label: fig-c03-2
:width: 45%

A janela de `botao_rotulo.py` depois de três cliques: cada clique chamou a função `criar_rotulo`, que acrescentou um rótulo.
:::

O que acontece entre o clique e a função está na Figura [%s](#fig-c03-3). O `mainloop()` é um laço que fica esperando **eventos** (cliques, teclas, movimentos do mouse); quando um evento acontece num botão, ele chama a função daquele botão, espera ela terminar e volta a esperar. Um programa com janela não roda de cima para baixo e acaba, como os do Capítulo 2: ele prepara a janela, entra no `mainloop` e daí em diante só reage. Esse estilo se chama **programação orientada a eventos**, e o Capítulo 4 o explora com o mouse e o teclado.

:::{figure} figuras/fig03_caminho_do_clique.png
:label: fig-c03-3
:width: 90%

O caminho de um clique (ilustrativo): o `mainloop` percebe o clique, chama a função dada em `command` e, quando ela termina, volta a esperar o próximo evento.
:::

:::{warning} Erro comum
Escrever `command=criar_rotulo()`, com parênteses. Os parênteses **chamam** a função na hora em que o botão é criado: um rótulo aparece antes de qualquer clique, e `command` recebe o valor devolvido por ela, que é `None`. O botão então não faz nada, e o Python não mostra mensagem de erro. **Correção:** passe a função sem parênteses, `command=criar_rotulo`; quem vai chamá-la é o Tkinter.
:::

E se a função precisar de um argumento? `command` chama a função **sem argumentos**, então não dá para escrever `command=mostrar("Olá!")` (pelo mesmo motivo do erro acima). A solução é embrulhar a chamada numa `lambda` sem parâmetros, que só será executada no clique: `command=lambda: mostrar("Olá!")`. Assim uma só função `mostrar(texto)` pode atender vários botões, cada um com a sua `lambda` guardando o argumento daquele botão.

(sec-c03-10)=
## 3.10 Um contador de cliques

Para que uma função de botão guarde um valor entre um clique e outro, o jeito mais simples no Tkinter são as variáveis monitoradas do Capítulo 1. O programa `programas/contador.py` usa uma `IntVar` ligada a um rótulo:

```python
contagem = tk.IntVar(value=0)

def somar_um():
    """Soma 1 à contagem; o rótulo ligado a ela se atualiza sozinho."""
    contagem.set(contagem.get() + 1)

tk.Label(janela, textvariable=contagem, font=("Helvetica", 28)).pack(padx=90, pady=5)
tk.Button(janela, text="Somar 1", command=somar_um).pack(fill="x", padx=20, pady=(0, 10))
```

A função `somar_um` lê o valor atual com `get()`, soma 1 e grava com `set()`. Como o rótulo foi criado com `textvariable=contagem`, ele mostra o novo valor sem que a função precise mexer no rótulo (Figura [%s](#fig-c03-4)). Repare que `somar_um` não precisa de `global`: ela não atribui nada ao nome `contagem`, só chama métodos do objeto que ele guarda.

:::{figure} figuras/fig04_contador.png
:label: fig-c03-4
:width: 40%

O contador depois de sete cliques em "Somar 1". O rótulo está ligado à `IntVar` e se atualiza sozinho.
:::

(sec-c03-11)=
## 3.11 O jogo de adivinhar, agora com janela

Você já tem tudo para dar ao jogo do Capítulo 2 uma interface gráfica: o computador sorteia um número de 0 a 10, e o jogador tem três tentativas. O programa completo está em `programas/jogo_adivinhar_janela.py`. Ele é organizado em duas partes, e essa separação é a lição mais importante do capítulo.

A primeira parte é a **lógica** do jogo: uma função comum, que não sabe nada de janelas. Ela recebe o palpite, o número secreto e as chances que restam, e devolve a mensagem e as chances que sobram depois do palpite:

```python
def avaliar_palpite(palpite, numero_secreto, chances):
    """Devolve a mensagem para o jogador e quantas chances sobram depois do palpite."""
    if chances == 0:
        return "O jogo acabou. Feche a janela para jogar de novo.", 0
    if palpite == numero_secreto:
        return "Você ganhou!", 0
    chances = chances - 1
    if chances == 0:
        return f"Você perdeu! O número era {numero_secreto}.", 0
    return f"Errou! Tentativas restantes: {chances}.", chances
```

Por não depender da janela, essa função pode ser testada sozinha, no terminal ou no caderno:

```python
print(avaliar_palpite(7, 7, 3))
print(avaliar_palpite(4, 7, 3))
print(avaliar_palpite(4, 7, 1))
```

```text
('Você ganhou!', 0)
('Errou! Tentativas restantes: 2.', 2)
('Você perdeu! O número era 7.', 0)
```

A segunda parte é a **interface**: a janela e a função do botão, que lê o palpite, chama a lógica e mostra a resposta. O número secreto e as chances ficam em variáveis globais, e a função do botão usa `global chances` porque precisa atualizá-las (é o caso da [Seção 3.6](#sec-c03-6)):

```python
numero_secreto = random.randint(0, MAXIMO)
chances = TENTATIVAS

def verificar():
    """Chamada pelo botão: lê o palpite, avalia e mostra a mensagem."""
    global chances
    texto = palpite.get().strip()
    if not texto.isdigit():
        mensagem.set("Digite um número inteiro.")
        return
    resposta, chances = avaliar_palpite(int(texto), numero_secreto, chances)
    mensagem.set(resposta)
```

O campo de texto está ligado a uma `StringVar` chamada `palpite`. O método `strip()` tira espaços das pontas do texto, e `isdigit()` responde se ele é formado só por algarismos: `"12".isdigit()` é `True`, mas `"doze"`, `"-3"` e `""` dão `False`. Assim o programa não tenta converter com `int()` um texto que não é número. O `return` sozinho encerra a função ali mesmo, sem devolver nada. (O Capítulo 5 mostra uma forma mais geral de tratar entradas inválidas, com `try` e `except`.) O resto do programa monta a janela com os *widgets* do Capítulo 1: dois rótulos (um deles ligado à `StringVar` `mensagem`), o campo de texto e o botão "Verificar", com `command=verificar` (Figura [%s](#fig-c03-5)).

:::{figure} figuras/fig05_jogo.png
:label: fig-c03-5
:width: 85%

O jogo de adivinhar com janela. À esquerda, o início; à direita, depois de um palpite errado (o número sorteado era 7 e o palpite foi 4).
:::

:::{warning} Erro comum
Ligar o campo de texto a uma `IntVar` e começar com ele vazio, como em `palpite = tk.IntVar()` seguido de `palpite.set("")`. Enquanto o campo estiver vazio (ou tiver letras), `palpite.get()` não consegue produzir um inteiro, e a função do botão para com a mensagem `_tkinter.TclError: expected floating-point number but got ""`. **Correção:** ligue o campo a uma `StringVar`, leia o texto com `get()`, confira se é um número (como em `verificar`) e só então converta com `int()`.
:::

Compare o resultado com o jogo do Capítulo 2. Lá, um laço `for` pedia os palpites um a um com `input()`. Aqui não há laço: quem repete é o `mainloop`, e cada clique em "Verificar" é uma rodada. A regra do jogo, porém, é a mesma, e está inteira em `avaliar_palpite`. Se amanhã você quiser outra interface (no terminal, numa página da web), só a segunda parte muda.

:::{tip} Ideia-chave
Separe a **lógica** (funções comuns, com parâmetros e `return`, testáveis sem janela) da **interface** (as funções dos botões, que leem os *widgets*, chamam a lógica e mostram o resultado). Todos os aplicativos deste livro seguem essa divisão.
:::

(sec-c03-12)=
## 3.12 Rodar um programa fora do Jupyter

O Jupyter é ótimo para experimentar, mas ninguém quer abrir um caderno toda vez que vai usar um programa pronto. Há duas saídas comuns: rodar o arquivo `.py` no terminal ou criar um executável.

Um **arquivo `.py`** é um arquivo de texto com o código Python, nada mais. Para criá-lo, copie o código para um editor de texto (o do próprio Jupyter, o VS Code, o IDLE que vem com o Python ou qualquer editor de texto simples) e salve com a extensão `.py`. O arquivo `programas/cubos.py` define a função `cubo`, mostra os cubos de 1 a 5 num laço `for` e monta a lista deles com uma *list comprehension*.

Depois abra um **terminal** (no Windows, o Prompt de Comando, o PowerShell ou o Anaconda Prompt; no macOS e no Linux, o aplicativo Terminal), vá até a pasta do arquivo com o comando `cd` e rode:

```bash
python cubos.py
```

```text
1 ao cubo é 1
2 ao cubo é 8
3 ao cubo é 27
4 ao cubo é 64
5 ao cubo é 125
a lista dos cubos: [1, 8, 27, 64, 125]
```

Conforme a instalação, o comando pode ser `python3` (comum no macOS e no Linux) ou `py` (no Windows). Os programas com janela rodam do mesmo jeito: `python jogo_adivinhar_janela.py` abre a janela do jogo, e o terminal fica preso até você fechá-la. Todos os programas da pasta `programas/` de cada capítulo foram feitos para rodar assim.

Uma diferença em relação ao Jupyter pega muita gente: no caderno, o valor da **última linha** de uma célula aparece sozinho embaixo dela; num arquivo `.py`, não. Se `cubos.py` terminasse com `cubo(5)`, nada apareceria no terminal. Fora do caderno, o que você quer ver precisa passar por `print()`.

(sec-c03-13)=
## 3.13 Criar um executável com o PyInstaller

Rodar no terminal ainda exige que o computador tenha o Python instalado. Para entregar o jogo a alguém que não tem Python, você pode criar um **executável**: um arquivo que abre com um duplo clique, como qualquer aplicativo. Há vários pacotes para isso; um dos mais usados é o **PyInstaller** [@pyinstallerdocs]. Ele não vem com o Python e se instala no terminal com o comando `pip install pyinstaller` (dentro do Jupyter, numa célula, `!pip install pyinstaller`: o `!` manda a linha para o terminal). Depois, na pasta do programa:

```bash
pyinstaller jogo_adivinhar_janela.py
```

O PyInstaller analisa o programa, descobre de quais bibliotecas ele precisa e junta tudo, inclusive o próprio interpretador Python. O comando escreve no terminal um registro longo, cujo conteúdo varia com a versão do PyInstaller e com o sistema; o que importa é o que aparece na pasta:

* `jogo_adivinhar_janela.spec`: um arquivo de especificação, que guarda as opções usadas (para casos avançados);
* `build/`: arquivos de trabalho e registros, que podem ser apagados;
* `dist/`: **o resultado**. Dentro dela há uma pasta `jogo_adivinhar_janela/` com o executável (`jogo_adivinhar_janela.exe` no Windows) e os arquivos de que ele precisa (nas versões recentes, numa subpasta `_internal`). Para distribuir, compacte e entregue a pasta inteira.

Para programas com janela, duas opções deixam o resultado mais prático:

```bash
pyinstaller --onefile --noconsole jogo_adivinhar_janela.py
```

Com `--onefile`, o resultado em `dist/` é **um arquivo único**, mais fácil de entregar (ele demora um pouco mais para abrir, porque se descompacta a cada uso). Com `--noconsole` (ou o sinônimo `--windowed`), o programa não abre a janela preta do terminal junto com a sua janela; essa opção vale no Windows e no macOS e é ignorada no Linux.

Três cuidados. O executável é **muito maior** que o `.py`, porque leva o interpretador junto. Ele só roda no **sistema em que foi criado**: um executável feito no Linux não abre no Windows (o PyInstaller não é um compilador cruzado; para ter a versão de Windows, rode o PyInstaller no Windows). E, com `--noconsole`, mensagens de `print()` e de erro não aparecem em lugar nenhum; teste o programa com `python` no terminal antes de empacotá-lo.

(sec-c03-14)=
## 3.14 Prática computacional

O caderno deste capítulo (`pratica.ipynb`) roda sem janela, com testes `assert`, e deixa as células que abrem janelas marcadas para você rodar no seu computador. As tarefas:

1. **Primeiras funções:** escrever `cubo`, `cumprimentar` (com valor padrão) e `dividir`, com testes.
2. **Funções e listas:** comparar uma função que altera a lista recebida com uma que devolve uma lista nova.
3. **Escopo:** prever, antes de rodar, o que três pequenos programas mostram.
4. **`lambda` e *list comprehension*:** reescrever laços como *list comprehensions* e ordenar com `key`.
5. **O jogo:** testar `avaliar_palpite`, simular partidas inteiras com uma lista de palpites e abrir a janela do jogo.

:::{note} Trabalhando com um assistente de programação
Peça a um assistente uma variação do jogo (por exemplo, com dicas "maior" e "menor", ou com um botão "Novo jogo"), mas **escreva você os testes da lógica antes**: com número secreto 7 e três chances, os palpites 2, 9, 7 devem dar "menor", "maior" e "ganhou"; depois de três erros, o jogo deve informar o número; um palpite depois do fim não pode mudar nada. Erros típicos dos assistentes neste assunto: misturar a lógica com a janela (a função do botão faz tudo, e nada pode ser testado sem tela), escrever `command=funcao()` com parênteses, esquecer o `global` e receber `UnboundLocalError`, ligar o campo de texto a uma `IntVar` e quebrar com o campo vazio, e sortear o número de novo a cada clique. Rode os seus testes no código que receber antes de aceitá-lo.
:::

## Resumo do capítulo

1. Uma função se define com `def nome(parametros):` e um corpo recuado; ela só roda quando é chamada, com `nome(argumentos)`.
2. `return` encerra a função e devolve um valor; sem `return`, a função devolve `None`. Uma função que calcula algo deve **devolver** o resultado, não apenas mostrá-lo com `print`.
3. Parâmetros podem ter valores padrão; argumentos podem ser posicionais ou nomeados. Uma função pode devolver vários valores numa tupla.
4. Uma lista passada a uma função não é copiada: se a função a altera, a lista de quem chamou muda.
5. Variáveis criadas dentro de uma função são locais. Atribuir a uma variável global exige `global`; prefira parâmetros e `return`.
6. `lambda` cria funções de uma expressão, úteis como argumento (`key` de `sorted`, `command` de um botão). *List comprehensions* (`[expr for x in lista if condicao]`) montam listas em uma linha.
7. Em `command=funcao`, a função vai **sem parênteses**: o `mainloop` a chama a cada clique. Programas com janela são orientados a eventos.
8. Separe a lógica (testável) da interface. Para usar o programa fora do Jupyter, rode `python arquivo.py` no terminal ou crie um executável com `pyinstaller --onefile --noconsole arquivo.py`.

## Glossário

**Argumento:** valor passado a uma função na chamada. **Argumento nomeado:** argumento escrito como `parametro=valor`. **Callback:** função passada a outra para ser chamada mais tarde, como a de `command`. **Chamada:** execução de uma função, com `nome(argumentos)`. **Corpo:** linhas recuadas abaixo do `def`. **Docstring:** texto entre aspas triplas logo abaixo do `def`, que descreve a função. **Escopo:** região do programa onde um nome vale. **Evento:** algo que acontece na interface (clique, tecla) e que o `mainloop` repassa às funções. **Executável:** arquivo que roda com um duplo clique, sem precisar do Python instalado. **Função:** bloco de código com nome, que pode receber valores e devolver um resultado. **`global`:** declaração que permite atribuir a uma variável global dentro de uma função. **`lambda`:** função anônima de uma expressão. ***List comprehension*:** expressão que monta uma lista a partir de outra, `[expr for x in lista]`. **`None`:** valor que representa "nada", devolvido por funções sem `return`. **Parâmetro:** nome, na definição, que recebe o argumento. **PyInstaller:** pacote que cria executáveis a partir de programas Python. **`return`:** comando que encerra a função e devolve um valor. **Terminal:** programa onde se digitam comandos, como `python arquivo.py`. **Valor padrão:** valor de um parâmetro quando a chamada não o informa. **Variável global:** criada fora de qualquer função. **Variável local:** criada dentro de uma função; só existe lá.

## Exercícios

**Conceituais**

1. Qual a diferença entre **parâmetro** e **argumento**? Aponte os dois em `def area(raio): ...` e `area(3)`.
2. Explique a diferença entre uma função que mostra um resultado com `print` e uma que o devolve com `return`. Dê um exemplo em que só a segunda serve.
3. Por que `def f(a=1, b):` é um erro, mas `def f(a, b=1):` não é?
4. Uma função de botão no Tkinter não recebe argumentos e o seu `return` não é lido por ninguém. Que consequência isso tem para a forma de guardar o estado de um jogo?
5. Por que separar `avaliar_palpite` da função `verificar` facilita testar o jogo? O que seria preciso para testar o jogo se toda a lógica estivesse dentro de `verificar`?
6. Você criou um executável com o PyInstaller no Linux e enviou para um colega que usa Windows. O que vai acontecer, e como resolver?

**Leia o código**

7. Sem rodar, diga o que mostra `print(f(2), f(2, 3), f(y=1, x=5))`, se `f` foi definida como `def f(x, y=10): return x * y`.
8. A função `soma(a, b)` tem como corpo apenas `print(a + b)`. Sem rodar, diga o que aparece com `total = soma(2, 3)` seguido de `print(total)`, e explique.
9. O que vale `[x ** 2 for x in range(6) if x % 2 == 1]`?
10. Ache o erro: o botão criado com `tk.Button(janela, text="Diga oi", command=mostrar("Oi")).pack()` mostra "Oi" uma vez, quando a janela abre, e depois não faz mais nada.
11. Ache o erro e corrija de duas formas (com `global` e sem `global`):

    ```python
    pontos = 0
    def marcar():
        pontos = pontos + 10
    marcar()
    ```

**Computacionais (no caderno do capítulo)**

12. Escreva `media(lista)`, que devolve a média dos números de uma lista, e `acima_da_media(lista)`, que devolve, com uma *list comprehension*, os elementos maiores que a média. Teste com `[2, 4, 6, 8]`.
13. Acrescente ao jogo dicas "o número é maior" e "o número é menor". Mude primeiro os testes de `avaliar_palpite`, depois a função; a janela não precisa mudar.
14. Acrescente ao jogo um botão "Novo jogo", que sorteia outro número e devolve as três chances. Que variáveis a função desse botão precisa declarar como `global`?
15. Crie uma janela com cinco botões, numerados de 1 a 5, criados num laço `for`, e uma única função `mostrar(n)` que escreve num rótulo qual botão foi clicado. Use `lambda` no `command`. (Cuidado: dentro de um laço, escreva `lambda n=n: mostrar(n)`; descubra o que dá errado sem o `n=n`.)

## Leituras recomendadas

* @downey2015, caps. 3 e 6: funções, parâmetros, variáveis locais e funções que devolvem valores, explicados do zero.
* @sweigart2019, cap. 3: funções, `None`, argumentos nomeados e escopo local e global, com exemplos curtos.
* @matthes2023, cap. 8: funções, valores padrão, argumentos nomeados e funções que recebem listas.
* @pythondocs: as seções do tutorial oficial sobre definir funções (valores padrão, argumentos nomeados, `lambda`) e sobre *list comprehensions*.
* @ramalho2022, cap. 7: funções como objetos, o que explica por que uma função pode ser passada para `command` ou `key` (para aprofundamento).
* @tkinterdocs: a documentação oficial do Tkinter, com o parâmetro `command` dos botões.
* @pyinstallerdocs: o manual do PyInstaller, com todas as opções e o que fazer quando o executável não encontra um arquivo de dados.

## Fontes dos dados e das figuras

O capítulo não usa dados externos. As Figuras [%s](#fig-c03-2), [%s](#fig-c03-4) e [%s](#fig-c03-5) são capturas reais das janelas dos programas da pasta `programas/` (feitas com `ferramentas/captura_tk.py` no Linux; em outro sistema, as bordas e os botões da barra de título têm outra aparência). As Figuras [%s](#fig-c03-1) e [%s](#fig-c03-3) são diagramas desenhados com Matplotlib. Todas podem ser regeneradas com `gerar_figuras.py` (o cabeçalho do arquivo traz o comando, que usa uma tela virtual). As saídas mostradas no texto foram obtidas rodando o código com Python 3.12.
