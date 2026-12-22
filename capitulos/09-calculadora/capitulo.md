---
title: "9. Aplicativo: uma calculadora com Tkinter"
numbering:
  enumerator: "9.%s"
---

Todo aplicativo com interface gráfica é construído em duas etapas: primeiro a **interface**, isto é, as janelas, botões e caixas que o usuário vê; depois a **funcionalidade**, o que acontece quando ele clica em cada coisa. Você já fez isso em pequena escala no conversor de temperatura do Capítulo 5, com uma caixa de entrada e um botão. Neste capítulo o aplicativo é uma calculadora, com dezenove botões, e o tamanho muda o jeito de trabalhar: ninguém escreve dezenove linhas quase iguais, uma para cada botão. Os botões vão sair de um laço, a partir de uma lista que descreve o teclado.

A calculadora também traz uma pergunta nova: onde fica guardado o que o usuário já digitou? Esse é o **estado** do aplicativo, e decidir onde ele mora evita uma família inteira de erros. Por fim, a parte mais importante: para fazer a conta, a versão mais curta usa a função `eval`, que executa como Python qualquer texto. Ela funciona, mas abre uma porta para qualquer código entrar no seu programa. Vamos ver por que isso é perigoso e substituí-la por um avaliador nosso, que só aceita números, as quatro operações e parênteses, e que trata a divisão por zero com uma mensagem em vez de um erro.

:::{important} Neste capítulo você vai aprender a:
1. montar uma grade de botões com `grid`, usando `columnspan` e `sticky`, e gerá-la com um laço;
2. guardar o estado de um aplicativo, entender quando usar `global` e por que um estado só é melhor que dois;
3. ligar botões criados num laço às suas funções sem cair na armadilha do `lambda`;
4. explicar por que `eval` num texto digitado é perigoso e avaliar expressões com segurança usando o módulo `ast`;
5. tratar a divisão por zero e as entradas inválidas, e testar a lógica da calculadora sem abrir a janela.
:::

(sec-c09-1)=
## 9.1 Duas etapas: interface e funcionalidade

A Figura [%s](#fig-c09-1) mostra o aplicativo que vamos construir. No alto fica o **visor**, uma caixa de entrada (`Entry`) onde aparece a expressão; embaixo, os botões dos algarismos, do ponto decimal, das quatro operações, dos parênteses, o `C` (limpar) e o `=`. O usuário monta a expressão clicando nos botões (ou digitando no visor) e, ao apertar `=` ou a tecla Enter, vê o resultado.

:::{figure} figuras/fig01_calculadora.png
:label: fig-c09-1
:width: 70%

A calculadora deste capítulo. À esquerda, a expressão montada com os botões; à direita, o visor depois do `=`.
:::

Seguindo as duas etapas, o capítulo começa pela interface ([Seção 9.2](#sec-c09-2)), passa às funções dos botões ([Seções 9.3](#sec-c09-3) e [9.4](#sec-c09-4)) e termina com a parte que exige mais cuidado, a conta em si ([Seções 9.5](#sec-c09-5) a [9.7](#sec-c09-7)). Como no Capítulo 5, a lógica (fazer a conta) fica separada da interface (a janela), para que possa ser testada sem tela.

(sec-c09-2)=
## 9.2 A interface: uma grade de botões

(sec-c09-2-1)=
### 9.2.1 Linhas, colunas e células que se juntam

O Capítulo 1 apresentou o `grid`: a janela é dividida numa tabela invisível, e cada *widget* ocupa a célula da linha `row` e da coluna `column`. Uma calculadora é exatamente isso, uma tabela de botões. Precisamos de mais três opções do `grid`:

* `columnspan=n` faz o *widget* ocupar `n` colunas vizinhas (e `rowspan`, `n` linhas). É assim que o visor ocupa a largura toda e o `0` fica com o dobro da largura dos outros botões;
* `sticky` diz para que lados o *widget* "gruda" dentro da sua célula: `"ew"` (leste e oeste, isto é, esquerda e direita) estica na horizontal, e `"nsew"` estica nas quatro direções. Sem `sticky`, um botão menor que a célula fica centrado, com espaço sobrando em volta;
* `padx` e `pady` deixam uma margem, em *pixels*, em volta do *widget*.

O programa abaixo monta uma grade de 3 × 3 botões, cada um mostrando a sua posição, e um botão que ocupa duas colunas. O resultado está na Figura [%s](#fig-c09-2). Os nove botões saem de **dois laços aninhados**, e não de nove linhas de código; a largura `width` de um botão é medida em caracteres, e a altura `height`, em linhas de texto.

```python
import tkinter as tk

janela = tk.Tk()
for linha in range(3):
    for coluna in range(3):
        botao = tk.Button(janela, text=f"row={linha}\ncolumn={coluna}", width=10, height=2)
        botao.grid(row=linha, column=coluna, padx=1, pady=1)

largo = tk.Button(janela, text="row=3, column=0, columnspan=2", height=2)
largo.grid(row=3, column=0, columnspan=2, sticky="ew", padx=1, pady=1)
janela.mainloop()
```

:::{figure} figuras/fig02_grade.png
:label: fig-c09-2
:width: 45%

Uma grade de botões criada com dois laços `for`. O botão de baixo ocupa duas colunas (`columnspan=2`) e se estica até as bordas delas (`sticky="ew"`).
:::

(sec-c09-2-2)=
### 9.2.2 Os botões saem de um laço

As notas originais deste capítulo criavam a calculadora com uma linha por botão: dezessete chamadas a `Button(...)` quase idênticas, que diferiam no texto, na linha e na coluna. Esse estilo tem dois problemas. Para mudar a cor de todos os botões, você precisa editar dezessete linhas. E é fácil errar uma coordenada copiando e colando.

A alternativa é **descrever o teclado como dados** e deixar um laço criar os botões. Uma lista de listas, com uma lista por linha da calculadora, faz o papel de desenho:

```python
LINHAS = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="],
]
```

O laço percorre as linhas e, dentro de cada uma, as teclas. A função `enumerate` entrega, junto com cada elemento de uma lista, a sua posição; com `start=1`, a contagem começa em 1, porque a linha 0 da janela é a do visor:

```python
for l, linha in enumerate(LINHAS, start=1):
    c = 0                                   # coluna atual
    for tecla in linha:
        largura = 2 if tecla == "0" else 1  # o zero ocupa duas colunas
        botao = tk.Button(janela, text=tecla, width=4, height=2, font=("Helvetica", 16))
        botao.grid(row=l, column=c, columnspan=largura, sticky="nsew", padx=1, pady=1)
        c += largura
```

A coluna `c` não pode ser simplesmente a posição da tecla na lista: na última linha, o `.` está na posição 1, mas precisa ir para a coluna 2, porque o `0` ocupou as colunas 0 e 1. Por isso o laço soma a `c` a largura de cada botão. A expressão `2 if tecla == "0" else 1` é um `if` numa linha só: vale 2 se a condição for verdadeira e 1 se for falsa.

Acima dos botões fica o visor: uma `Entry` ligada a uma `StringVar` (Capítulo 1), alinhada à direita como numa calculadora de mão, ocupando as quatro colunas da linha 0:

```python
visor = tk.StringVar()
entrada = tk.Entry(janela, textvariable=visor, font=("Helvetica", 20),
                   justify="right", bd=8, relief="flat", bg="#eeeeee")
entrada.grid(row=0, column=0, columnspan=4, sticky="nsew", ipady=6)
```

A borda `bd=8` com `relief="flat"` não aparece como borda: ela só afasta o texto da beirada da caixa. O `ipady` (*internal padding*) deixa a caixa mais alta. A interface está pronta; falta a funcionalidade, porque nenhum botão tem ainda a opção `command`.

(sec-c09-3)=
## 9.3 O estado do aplicativo e as três funções

(sec-c09-3-1)=
### 9.3.1 Onde guardar o que foi digitado

Ao clicar em `7`, depois em `+` e depois em `2`, a calculadora precisa **lembrar** que já recebeu `7+` para acrescentar o `2`. Esse "o que o programa lembra entre um clique e outro" é o **estado** do aplicativo. As notas guardam o estado numa variável comum, criada fora de qualquer função, e usam três funções: uma para os cliques nos algarismos e operações, uma para o `C` e uma para o `=`. Traduzida e modernizada, essa primeira versão fica assim (o programa inteiro está em `programas/calculadora_eval.py`):

```python
expressao = ""   # o que foi digitado até agora

def clicar(tecla):
    global expressao
    expressao = expressao + tecla
    visor.set(expressao)

def limpar():
    global expressao
    expressao = ""
    visor.set("")

def igual():
    global expressao
    resultado = str(eval(expressao))   # perigoso: veja a Seção 9.5
    visor.set(resultado)
    expressao = ""
```

A função `eval` recebe um texto, executa esse texto como uma expressão do Python e devolve o valor; voltaremos a ela na [Seção 9.5](#sec-c09-5). A novidade aqui é a palavra `global`. Como vimos no Capítulo 3, uma variável que recebe um valor dentro de uma função é **local**: ela nasce quando a função é chamada e desaparece quando a função termina. Sem a linha `global expressao`, o `expressao = ...` dentro de `clicar` criaria uma variável local nova, e a variável de fora nunca mudaria. A declaração `global expressao` diz ao Python: "dentro desta função, `expressao` é a variável de fora; não crie outra".

:::{warning} Erro comum
Esquecer o `global` numa função que **altera** uma variável de fora:

```python
expressao = ""

def clicar(tecla):
    expressao = expressao + str(tecla)

clicar(7)
```

```text
    expressao = expressao + str(tecla)
                ^^^^^^^^^
UnboundLocalError: cannot access local variable 'expressao' where it is not associated with a value
```

Como `expressao` recebe um valor dentro da função, o Python a trata como local na função **inteira**, inclusive no lado direito do `=`, onde ela ainda não existe. A correção é declarar `global expressao` na primeira linha da função. Só **ler** uma variável de fora não exige `global`; alterá-la, sim.
:::

(sec-c09-3-2)=
### 9.3.2 Ligando os botões: a armadilha do `lambda`

Falta dizer a cada botão qual função chamar. O `C` chama `limpar`, o `=` chama `igual`, e todos os outros chamam `clicar` com a sua própria tecla. Como `command` precisa de uma função **sem argumentos**, usamos um `lambda` (Capítulo 3) que chama `clicar(tecla)`. A primeira tentativa, natural, é:

```python
        if tecla == "C":
            acao = limpar
        elif tecla == "=":
            acao = igual
        else:
            acao = lambda: clicar(tecla)   # ERRADO dentro de um laço
        botao = tk.Button(janela, text=tecla, command=acao, ...)
```

O programa abre sem nenhuma mensagem de erro, mas a calculadora não funciona: qualquer botão que você aperte escreve `=` no visor (Figura [%s](#fig-c09-3)).

:::{figure} figuras/fig03_erro_lambda.png
:label: fig-c09-3
:width: 40%

A calculadora com o erro do `lambda` dentro do laço, depois de apertar `7`, `+` e `8`: todos os botões escrevem `=`, a última tecla do laço.
:::

:::{warning} Erro comum
Criar um `lambda` dentro de um laço que usa a variável do laço. O `lambda` não guarda o **valor** que `tecla` tinha quando ele foi criado; ele guarda o **nome** `tecla` e só o consulta quando é chamado, isto é, quando o botão é clicado. Nessa hora o laço já terminou, e `tecla` vale a última tecla da lista. O efeito aparece sem a janela:

```python
acoes = []
for tecla in ["7", "8", "9"]:
    acoes.append(lambda: print(tecla))
for acao in acoes:
    acao()
```

```text
9
9
9
```

O Python não dá mensagem de erro, só o resultado errado. A correção é transformar a variável num **parâmetro com valor padrão**, `lambda t=tecla: print(t)`: o valor padrão é calculado quando o `lambda` é criado, e cada função guarda o seu. Com essa mudança, o programa acima imprime 7, 8 e 9.
:::

No laço da calculadora, então, a linha certa é

```python
            acao = lambda t=tecla: clicar(t)
```

e o botão é criado com `command=acao`. Com isso, a primeira versão da calculadora (`programas/calculadora_eval.py`) funciona: `7+2=` mostra 9.

(sec-c09-4)=
## 9.4 Um estado só: o visor

Use um pouco a primeira versão e você vai encontrar dois defeitos.

1. **O resultado se perde.** Depois de `7+2=`, o visor mostra `9`, mas a função `igual` zerou `expressao`. Se você apertar agora `*` e `2`, esperando 18, o visor mostra `*2`: a conta recomeçou do zero, sem o 9.
2. **O que se digita no visor é ignorado.** O visor é uma `Entry`, e o usuário pode clicar nele e digitar `5+5` pelo teclado. Ao apertar `=`, porém, a função `igual` calcula `expressao`, que continua vazia ou com o que veio dos botões.

Os dois defeitos têm a mesma causa: o aplicativo tem **dois estados**, a variável `expressao` e o texto do visor, que deveriam ser sempre iguais, mas que cada função atualiza por conta própria. Basta uma função esquecer de atualizar um deles para os dois se desencontrarem. A solução é ter **uma fonte só** para o que foi digitado: o próprio visor. A `StringVar` já guarda o texto, e `visor.get()` o lê a qualquer momento. As três funções ficam mais curtas, e o `global` desaparece, porque nenhuma delas atribui valor a uma variável de fora (elas só chamam métodos de `visor`):

```python
def clicar(tecla):
    visor.set(visor.get() + tecla)

def limpar():
    visor.set("")

def igual(evento=None):
    visor.set(calcular(visor.get()))
```

Agora o resultado de uma conta fica no visor e a próxima tecla continua a partir dele, e o que o usuário digita é o que o `=` calcula. O parâmetro `evento=None` permite usar `igual` também com o `bind` do Capítulo 4: `entrada.bind("<Return>", igual)` faz a tecla Enter calcular. A função `calcular`, que recebe o texto do visor e devolve o texto do resultado, é o assunto das próximas seções.

:::{tip} Ideia-chave
Guarde cada informação do aplicativo **num lugar só**. Se duas variáveis precisam estar sempre iguais, uma delas está sobrando: cedo ou tarde alguma função vai atualizar uma e esquecer a outra.
:::

(sec-c09-5)=
## 9.5 O `eval` e seus perigos

O `eval` faz parecer fácil escrever uma calculadora. Ele recebe um texto e o avalia como uma expressão do Python, respeitando a precedência (multiplicação antes de soma) e os parênteses:

```python
print(eval("2 + 3 * 4"))
print(eval("(2 + 3) * 4"))
print(eval("7 / 2"))
```

```text
14
20
3.5
```

O problema está na frase "avalia como uma expressão do Python". O `eval` não sabe que o texto deveria ser uma conta: ele executa **qualquer** expressão. E, depois da correção da [Seção 9.4](#sec-c09-4), o texto vem do visor, onde o usuário pode digitar o que quiser. Se a função `calcular` fosse só `str(eval(texto))`, bastaria digitar no visor `__import__('platform').system()` e apertar `=` para obter o mesmo que a linha abaixo:

```python
print(eval("__import__('platform').system()"))
```

```text
Linux
```

A calculadora acabou de importar um módulo e perguntar ao computador qual é o sistema operacional. Pelo mesmo caminho, o texto digitado poderia importar o módulo `os` ou o `shutil` (Capítulo 10) e listar, ler ou **apagar** arquivos, com as permissões de quem rodou a calculadora. Numa calculadora que só você usa no seu computador, o estrago se limita ao que você mesmo digitar. Mas o mesmo padrão, `eval` aplicado a um texto que vem de fora (de um formulário na internet, de um arquivo baixado, de uma mensagem), é uma das falhas de segurança mais conhecidas: quem controla o texto controla o programa. A documentação do Python alerta para isso [@pythonbuiltins].

Mesmo sem má intenção, o `eval` cria problemas numa calculadora:

* uma expressão incompleta, como `2 +`, levanta `SyntaxError: invalid syntax`; e `1/0` levanta `ZeroDivisionError: division by zero`. Na primeira versão, a mensagem de erro aparece só no terminal, e o visor continua como estava, sem nenhum aviso ao usuário;
* um texto como `08+1`, que qualquer pessoa digitaria numa calculadora, também é um erro, porque o Python não aceita zeros à esquerda em números inteiros: `SyntaxError: leading zeros in decimal integer literals are not permitted`;
* o `eval` aceita operações que a calculadora não pretende oferecer, como a potência `**`. Uma expressão curta como `9**9**9` tem centenas de milhões de algarismos, e o programa fica parado calculando (não rode isso).

Existem receitas que tentam "proteger" o `eval`, por exemplo apagando as funções embutidas que ele enxerga. Nenhuma é confiável: a linguagem tem caminhos demais para chegar aos mesmos lugares. A regra prática é simples.

> **Não use `eval` (nem o seu parente `exec`) em texto que veio do usuário, de um arquivo ou da internet.** Se o programa precisa entender um texto, escreva um leitor que aceite **só** o que você espera e recuse todo o resto.

(sec-c09-6)=
## 9.6 Um avaliador seguro com o módulo `ast`

Escrever do zero um programa que entenda expressões com precedência e parênteses dá trabalho. Felizmente, o Python já tem a peça mais difícil: o módulo `ast` (*abstract syntax tree*, árvore sintática abstrata) transforma um texto numa **árvore** que descreve a estrutura da expressão, **sem executar nada** [@pythonast]. Nós percorremos a árvore e fazemos as contas, aceitando só os tipos de nó que queremos.

(sec-c09-6-1)=
### 9.6.1 A árvore de uma expressão

A função `ast.parse` com `mode="eval"` lê um texto que deve ser uma expressão. A função `ast.dump` mostra a árvore resultante como texto:

```python
import ast
arvore = ast.parse("2 + 3 * (4 - 1)", mode="eval")
print(ast.dump(arvore.body, indent=2))
```

```text
BinOp(
  left=Constant(value=2),
  op=Add(),
  right=BinOp(
    left=Constant(value=3),
    op=Mult(),
    right=BinOp(
      left=Constant(value=4),
      op=Sub(),
      right=Constant(value=1))))
```

Cada pedaço é um **nó**. Um `Constant` é um número escrito no texto. Um `BinOp` (*binary operation*) é uma operação com dois lados, `left` e `right`, e um operador `op`: `Add` (+), `Sub` (−), `Mult` (×) ou `Div` (÷). A Figura [%s](#fig-c09-4) desenha a mesma árvore. Repare que a precedência e os parênteses já estão resolvidos na forma da árvore: a soma está no topo, porque é a última conta a ser feita; a subtração entre parênteses está no fundo, porque é a primeira.

:::{figure} figuras/fig04_arvore.png
:label: fig-c09-4
:width: 75%

A árvore que `ast.parse` devolve para `2 + 3 * (4 - 1)`. Cada operação (azul) tem dois filhos; as folhas (laranja) são os números. Calcula-se de baixo para cima: 4 − 1 = 3, depois 3 × 3 = 9, depois 2 + 9 = 11.
:::

Há ainda o `UnaryOp`, a operação com um lado só, que aparece no sinal de menos de `-7`: `UnaryOp(op=USub(), operand=Constant(value=7))`. E qualquer outra coisa vira outro tipo de nó: `__import__('os')` é um `Call` (chamada de função) com um `Name` (nome de variável) dentro. É isso que vamos recusar.

(sec-c09-6-2)=
### 9.6.2 Percorrer a árvore

Para calcular o valor de um nó, olhamos o seu tipo com `isinstance(objeto, tipo)`, que devolve `True` se o objeto é daquele tipo:

* se é um `Constant` cujo valor é `int` ou `float`, o valor é o próprio número;
* se é um `BinOp` com uma das quatro operações, calculamos o valor do lado esquerdo, o do lado direito, e fazemos a conta;
* se é um `UnaryOp` com `+` ou `-`, calculamos o valor do operando e aplicamos o sinal;
* **qualquer outra coisa** levanta um `ValueError`.

As contas ficam num dicionário (Capítulo 8) que associa cada tipo de operador a uma função `lambda`:

```python
OPERACOES = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: lambda a, b: a / b,
}
SINAIS = {ast.UAdd: lambda a: +a, ast.USub: lambda a: -a}

def valor_do_no(no):
    if isinstance(no, ast.Constant) and type(no.value) in (int, float):
        return no.value
    if isinstance(no, ast.BinOp) and type(no.op) in OPERACOES:
        conta = OPERACOES[type(no.op)]
        return conta(valor_do_no(no.left), valor_do_no(no.right))
    if isinstance(no, ast.UnaryOp) and type(no.op) in SINAIS:
        return SINAIS[type(no.op)](valor_do_no(no.operand))
    raise ValueError("só são aceitos números, + - × ÷ e parênteses")
```

Note que `valor_do_no` **chama a si mesma** para calcular os lados de um `BinOp`. Uma função que se chama é dita **recursiva**. Isso não gira para sempre porque cada chamada recebe um nó **menor**, mais perto das folhas, e nas folhas (`Constant`) a função devolve o número sem chamar mais ninguém. Para a árvore da Figura [%s](#fig-c09-4), a chamada no topo pede o valor de `2` e o valor do `BinOp` ×; este pede o valor de `3` e o do `BinOp` −; este pede `4` e `1`, que são folhas. As respostas voltam de baixo para cima.

A condição `type(no.value) in (int, float)` usa `type`, e não `isinstance`, de propósito: em Python, `True` e `False` são um tipo especial de `int`, e `isinstance(True, int)` é `True`. Com `type`, um texto como `True+1` é recusado.

Falta a função que o resto do programa usa. Como a conta não é mais feita pelo `eval`, os botões da versão final podem mostrar os símbolos da matemática, × e ÷; a função os troca pelos operadores do Python, monta a árvore e calcula o valor da raiz:

```python
def avaliar(texto):
    texto = texto.replace("×", "*").replace("÷", "/")
    arvore = ast.parse(texto, mode="eval")
    return valor_do_no(arvore.body)

print(avaliar("2+3×(4-1)"))
print(avaliar("-7÷2"))
```

```text
11
-3.5
```

(sec-c09-6-3)=
### 9.6.3 Testar o avaliador

Como no Capítulo 5, a lógica é testada sem a janela, com `assert` (o arquivo completo é `programas/testar_calculadora.py`). Os testes verificam contas de resposta conhecida, incluindo a precedência e os parênteses, e verificam que o avaliador **recusa** o que não é conta:

```python
assert avaliar("2+3×4") == 14          # × antes de +
assert avaliar("(2+3)×4") == 20        # parênteses primeiro
assert avaliar("7÷2") == 3.5
for perigoso in ["__import__('os').getcwd()", "2**10", "abs(-3)", "x+1", "True+1"]:
    try:
        avaliar(perigoso)
        print("ACEITOU:", perigoso)     # não deveria chegar aqui
    except ValueError:
        pass
```

O laço não imprime nada: nenhuma entrada perigosa foi aceita. Esse segundo grupo de testes é tão importante quanto o primeiro, porque um avaliador que acerta todas as contas, mas aceita `__import__('os')`, não resolveu o problema.

(sec-c09-7)=
## 9.7 Divisão por zero e outras entradas inválidas

O avaliador ainda pode falhar de três jeitos: o texto não é uma expressão (`2+`, `08+1`, visor vazio), e `ast.parse` levanta `SyntaxError`; o texto é uma expressão, mas não uma conta, e `valor_do_no` levanta `ValueError`; ou a conta é impossível, como `1÷0`, e a divisão levanta `ZeroDivisionError`. Uma calculadora não deve fechar nem travar em nenhum desses casos: deve mostrar uma mensagem no visor. A função `calcular` usa o `try`/`except` do Capítulo 5 e devolve sempre um texto:

```python
ERROS = ("Divisão por zero", "Expressão inválida")

def calcular(texto):
    try:
        resultado = avaliar(texto)
    except ZeroDivisionError:
        return ERROS[0]
    except (SyntaxError, ValueError, OverflowError):
        return ERROS[1]
    if isinstance(resultado, float):
        return f"{resultado:.12g}"
    return str(resultado)
```

O `OverflowError` aparece em divisões de inteiros gigantescos, cujo resultado não cabe num `float`. A última parte formata o resultado. O formato `.12g` mostra no máximo 12 algarismos significativos e omite zeros inúteis: `6÷3` dá o `float` 2.0, que aparece como `2`. Ele também esconde o pequeno erro de arredondamento dos números de ponto flutuante: `0.1 + 0.2` vale, no computador, `0.30000000000000004`, porque 0,1 e 0,2 não têm representação exata em binário; com 12 algarismos, aparece `0.3`. Os resultados inteiros são mostrados com todos os algarismos, com `str`.

```python
for texto in ["6÷3", "1÷3", "0.1+0.2", "1÷0", "2+", "08+1", "__import__('os')"]:
    print(f"{texto:>18} -> {calcular(texto)}")
```

```text
               6÷3 -> 2
               1÷3 -> 0.333333333333
           0.1+0.2 -> 0.3
               1÷0 -> Divisão por zero
                2+ -> Expressão inválida
              08+1 -> Expressão inválida
  __import__('os') -> Expressão inválida
```

A Figura [%s](#fig-c09-5) mostra a calculadora diante de duas dessas entradas. Para que a próxima tecla não seja grudada na mensagem (o que daria `Divisão por zero7`), a função `clicar` da versão final verifica se o visor mostra uma das mensagens de `ERROS` e, nesse caso, recomeça do zero:

```python
def clicar(tecla):
    texto = visor.get()
    if texto in ERROS:   # depois de um erro, recomeça do zero
        texto = ""
    visor.set(texto + tecla)
```

:::{figure} figuras/fig05_erros.png
:label: fig-c09-5
:width: 70%

A versão final diante de `1÷0` (à esquerda) e de `__import__('os')` digitado no visor (à direita). Nenhuma das duas fecha o programa nem executa o código digitado.
:::

(sec-c09-8)=
## 9.8 O programa completo

O programa final está em `programas/calculadora.py` e segue a organização do conversor do Capítulo 5: primeiro a **lógica** (`valor_do_no`, `avaliar`, `calcular`), sem nenhuma janela; depois a **interface**, numa função `criar_janela()` que monta o visor e a grade, define `clicar`, `limpar` e `igual` e devolve a janela. A linha final, `if __name__ == "__main__":`, só abre a janela quando o arquivo é executado diretamente (`python calculadora.py`), e não quando outro arquivo faz `from calculadora import calcular`, como o `testar_calculadora.py`. A parte que monta os botões ficou assim:

```python
    for l, linha in enumerate(LINHAS, start=1):   # linha 0 é a do visor
        c = 0
        for tecla in linha:
            if tecla == "C":
                acao = limpar
            elif tecla == "=":
                acao = igual
            else:
                acao = lambda t=tecla: clicar(t)
            largura = 2 if tecla == "0" else 1
            botao = tk.Button(janela, text=tecla, command=acao, width=4, height=2,
                              font=("Helvetica", 16), bd=0,
                              bg="#e4e4e4" if tecla in OPERADORES else "white")
            botao.grid(row=l, column=c, columnspan=largura, sticky="nsew", padx=1, pady=1)
            c += largura
```

A cor de fundo depende de a tecla ser um operador (`OPERADORES = "C()÷×-+="`): o operador `in` procura um caractere dentro de um texto. Para mudar a aparência de todos os botões, basta mudar uma linha.

Em relação às notas originais, as mudanças foram: os botões saem de um laço, e não de uma linha para cada botão; o estado ficou só no visor, e não numa variável global e no visor ao mesmo tempo; o `eval` foi trocado por um avaliador que aceita só contas; a divisão por zero e as expressões inválidas mostram uma mensagem; o `C` passou a dividir a primeira linha com os parênteses; e a tecla Enter também calcula.

(sec-c09-9)=
## 9.9 Prática computacional

O caderno deste capítulo (`pratica.ipynb`) roda sem abrir janelas, porque toda a lógica da calculadora está em funções. Ele propõe as seguintes tarefas:

1. **`eval` contra o avaliador:** comparar os dois numa lista de entradas, inclusive as perigosas.
2. **A árvore:** usar `ast.dump` em expressões variadas e identificar os tipos de nó.
3. **O avaliador:** escrever `valor_do_no` e `avaliar` e passar nos testes.
4. **O visor sem a janela:** a função `apertar(texto, tecla)`, que devolve o novo texto do visor depois de cada tecla, permite testar sequências inteiras de cliques (como `7`, `+`, `2`, `=`, `×`, `2`, `=`) sem abrir a calculadora.
5. **Extensões:** a tecla de potência com um limite de segurança e a tecla de apagar o último caractere.

A última célula abre a calculadora; ela tem a marca `skip-execution` e deve ser rodada no seu computador.

:::{note} Trabalhando com um assistente de programação
Se pedir a um assistente uma calculadora com Tkinter, é muito provável que ele use `eval`. Peça explicitamente um avaliador que **não** use `eval` nem `exec`, e **escreva você os testes antes de aceitar o código**: (i) `2+3×4` dá 14 e `(2+3)×4` dá 20; (ii) `1÷0` devolve uma mensagem, sem levantar exceção; (iii) `__import__('os').getcwd()`, `2**10`, `abs(-3)` e `True+1` são recusados; (iv) depois de `7+2=`, apertar `×2=` dá 18. Erros típicos dos assistentes neste assunto: usar `eval` com `{"__builtins__": {}}` e chamá-lo de seguro (não é); esquecer o `t=tecla` no `lambda` dentro do laço; aceitar `ast.Pow` sem limite para o expoente; e guardar o estado em duas variáveis que se desencontram.
:::

## Resumo do capítulo

1. Um aplicativo gráfico tem duas etapas: a interface e a funcionalidade. Mantenha a lógica em funções separadas da janela, para poder testá-la.
2. No `grid`, `columnspan` (e `rowspan`) faz um *widget* ocupar várias células, `sticky` o estica dentro delas e `padx`/`pady` dão margem. Muitos botões parecidos saem de um laço sobre uma lista que descreve o teclado; `enumerate` dá a posição de cada elemento.
3. O **estado** é o que o aplicativo lembra entre um evento e outro. Para alterar uma variável de fora dentro de uma função, é preciso `global`; melhor ainda é guardar cada informação num lugar só (aqui, a `StringVar` do visor).
4. Um `lambda` criado num laço vê o valor **final** da variável do laço; use um parâmetro com valor padrão, `lambda t=tecla: clicar(t)`.
5. `eval` executa como Python qualquer texto. Nunca o use em texto que veio de fora: quem controla o texto controla o programa.
6. O módulo `ast` transforma o texto numa árvore sem executá-lo. Uma função recursiva percorre a árvore, aceita só números, + − × ÷ e parênteses e recusa todo o resto.
7. `calcular` transforma `ZeroDivisionError`, `SyntaxError` e `ValueError` em mensagens no visor e formata o resultado com `.12g`.

## Glossário

**`ast`:** módulo que transforma código Python num objeto árvore, sem executá-lo. **Árvore sintática:** representação da estrutura de uma expressão em nós; as operações ficam nos nós internos e os números, nas folhas. **`columnspan`:** opção do `grid` que faz um *widget* ocupar várias colunas. **`enumerate`:** função que entrega cada elemento de uma lista junto com a sua posição. **Estado:** o que um programa lembra entre um evento e outro. **`eval`:** função embutida que avalia um texto como expressão do Python; perigosa com texto de fora. **`global`:** declaração que faz uma função usar (e alterar) uma variável definida fora dela. **`isinstance`:** função que diz se um objeto é de um tipo. **Nó:** cada elemento de uma árvore. **Recursão:** técnica em que uma função chama a si mesma com um problema menor. **`sticky`:** opção do `grid` que diz para que lados o *widget* se estica dentro da célula. **Variável local:** variável criada dentro de uma função, que só existe enquanto ela roda.

## Exercícios

**Conceituais**

1. Explique a diferença entre a interface e a funcionalidade de um aplicativo, usando a calculadora como exemplo. Por que convém escrever a lógica em funções que não usam a janela?
2. Por que a coluna de cada botão, no laço da [Seção 9.2.2](#sec-c09-2-2), não é simplesmente a posição da tecla na lista? O que mudaria se o `0` ocupasse uma coluna só?
3. Descreva os dois defeitos da primeira versão ([Seção 9.4](#sec-c09-4)) e explique por que guardar o estado só no visor resolve os dois.
4. Um colega diz: "meu programa usa `eval`, mas é só uma calculadora, não tem perigo". Em que situação ele tem razão? Em que situação não tem?
5. Desenhe, como na Figura [%s](#fig-c09-4), a árvore de `(2 + 3) * 4` e a de `2 + 3 * 4`. O que os parênteses mudaram na árvore?
6. Por que a função `valor_do_no` não entra num ciclo infinito, apesar de chamar a si mesma?

**Leia o código**

7. Sem rodar, diga o que este programa imprime e explique:
   ```python
   total = 10
   def somar(x):
       return total + x
   print(somar(5))
   ```
   E se o corpo de `somar` fosse `total = total + x` seguido de `return total`?
8. Sem rodar, diga o que aparece no visor depois de clicar em cada um dos três botões:
   ```python
   for i, tecla in enumerate(["a", "b", "c"]):
       tk.Button(janela, text=tecla, command=lambda: visor.set(tecla)).grid(row=0, column=i)
   ```
   Corrija o código.
9. O que `calcular` devolve para cada texto: `"3×(2+1)"`, `"3(2+1)"`, `"-(-4)"`, `"5÷(2-2)"`, `"1.5.2"`? Diga qual linha da função produz cada resposta.
10. Uma pessoa trocou, em `valor_do_no`, a condição `type(no.value) in (int, float)` por `isinstance(no.value, (int, float))`. Que texto passa a ser aceito? Que valor ele dá?

**Computacionais (no caderno do capítulo)**

11. Acrescente a potência à calculadora com a tecla `^`, traduzida para `**` e tratada pelo nó `ast.Pow`. Recuse expoentes maiores que 100 em valor absoluto com uma mensagem própria, e escreva testes para `2^10`, `2^-1` e `9^999`.
12. Acrescente uma tecla `⌫` que apaga o último caractere do visor. Teste a função `apertar` com uma sequência que usa essa tecla.
13. Faça a calculadora aceitar a vírgula decimal (`2,5+1`), como no Brasil. Onde a troca deve ser feita para que os testes antigos continuem passando?
14. Faça `08+1` ser aceito como `8+1`. (Dica: o módulo `re`, de expressões regulares, ou um laço que percorre o texto e remove zeros à esquerda de cada número.)

## Leituras recomendadas

* @pythonast: a documentação do módulo `ast`, com a lista completa dos tipos de nó.
* @pythonbuiltins: a documentação de `eval` e `exec`, com o alerta sobre texto não confiável.
* @tkinterdocs: a documentação do Tkinter, com as opções de `grid`.
* @downey2015, cap. 5: condicionais e recursão, com exemplos curtos de funções que chamam a si mesmas.
* @ramalho2022, cap. 9: *closures* e o modo como uma função "lembra" as variáveis de fora, que explica o erro do `lambda` no laço.

## Fontes dos dados e das figuras

O capítulo não usa dados externos. As Figuras 9.1, 9.2, 9.3 e 9.5 são capturas reais das janelas montadas com o código do capítulo (os cliques foram simulados pelo próprio script), e a Figura 9.4 desenha a árvore devolvida por `ast.parse`. Todas podem ser regeneradas com `gerar_figuras.py` (o cabeçalho do arquivo traz o comando, que usa uma tela virtual). O código de partida é o das notas originais do curso, traduzido e reorganizado.
