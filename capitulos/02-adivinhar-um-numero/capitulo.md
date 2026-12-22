---
title: "2. Decisões e repetições: o jogo de adivinhar um número"
numbering:
  enumerator: "2.%s"
---

No Capítulo 1, os programas eram uma lista de instruções executadas uma vez, de cima para baixo. Um programa de verdade precisa de mais duas coisas: **decidir** (fazer uma coisa ou outra conforme uma condição) e **repetir** (fazer a mesma coisa várias vezes sem escrever o código várias vezes). Este capítulo ensina as duas, e também a conversar com o usuário: perguntar algo e usar a resposta.

O projeto do capítulo é um jogo. O computador sorteia um número inteiro de 1 a 20, e você tem três chances para adivinhá-lo. Para construí-lo, precisamos de comparações (o palpite é igual ao número?), de valores **booleanos** (`True` e `False`), da estrutura `if`/`elif`/`else`, do laço `for`, do módulo `random` para sortear o número e da função `input` para ler o palpite. No fim, melhoramos o jogo com dicas ("muito alto", "muito baixo") e medimos, com uma simulação, quanto essas dicas aumentam a chance de ganhar.

O jogo deste capítulo roda no terminal, em modo texto. No Capítulo 3, depois de aprender a escrever funções, ele ganha uma janela Tkinter; no Capítulo 6, o laço `while` permite jogar quantas vezes você quiser.

:::{important} Neste capítulo você vai aprender a:
1. comparar valores com `==`, `!=`, `<`, `>`, `<=` e `>=` e combinar condições com `and`, `or` e `not`;
2. pedir dados ao usuário com `input` e converter o texto lido em número com `int` e `float`;
3. escolher entre caminhos com `if`, `elif` e `else`, respeitando a indentação;
4. repetir instruções com `for`, percorrendo um `range`, uma lista ou um texto;
5. sortear números com o módulo `random` e tornar o sorteio reproduzível com `random.seed`.
:::

(sec-c02-1)=
## 2.1 Comparações e valores booleanos

Na lógica clássica, uma afirmação é verdadeira ou falsa, sem meio-termo. Em Python, esses dois valores são `True` e `False`, do tipo `bool` (Capítulo 1). Toda **comparação** produz um deles. Para perguntar se dois valores são iguais, usa-se `==`, com **dois** sinais de igual:

```python
x = 1
y = 2
x == y
```

```text
False
```

O `=` sozinho, como vimos no Capítulo 1, **guarda** um valor numa variável; o `==` **pergunta** se dois valores são iguais. A Tabela [%s](#tab-c02-comparacao) traz os seis operadores de comparação.

:::{table} Operadores de comparação. Todos devolvem `True` ou `False`.
:label: tab-c02-comparacao

| Operador | Pergunta | Exemplo com `x = 1`, `y = 2` | Resultado |
|---|---|---|---|
| `==` | é igual? | `x == y` | `False` |
| `!=` | é diferente? | `x != y` | `True` |
| `<` | é menor? | `x < y` | `True` |
| `>` | é maior? | `x > y` | `False` |
| `<=` | é menor ou igual? | `x <= 1` | `True` |
| `>=` | é maior ou igual? | `y >= 3` | `False` |
:::

Textos também se comparam. Dois textos são iguais só se forem idênticos, letra por letra, inclusive maiúsculas e minúsculas: `"oi" == "Oi"` é `False`. Uma comparação pode ser encadeada, como na matemática: `25 <= temperatura <= 35` pergunta se a temperatura está entre 25 e 35, inclusive.

(sec-c02-2)=
## 2.2 Combinando condições: `and`, `or` e `not`

Muitas decisões dependem de mais de uma condição. Pense em decidir se vale a pena ir à praia. Uma pessoa vai se a temperatura estiver entre 25 e 35 graus **ou** se o céu estiver nublado; outra, mais exigente, só vai se as duas coisas forem verdade ao mesmo tempo. Esse "ou" e esse "e" são operadores do Python:

```python
clima = "nublado"
temperatura = 38
clima == "nublado" or 25 <= temperatura <= 35
```

```text
True
```

A primeira pessoa vai: basta uma das condições ser verdadeira, e o céu está nublado. A segunda não vai:

```python
clima == "nublado" and 25 <= temperatura <= 35
```

```text
False
```

O terceiro operador, `not`, inverte um valor: `not True` é `False`. A Tabela [%s](#tab-c02-logica) resume os três. Quando uma expressão mistura `and` e `or`, o `and` é avaliado primeiro (como a multiplicação antes da soma); na dúvida, use parênteses.

:::{table} Tabela-verdade de `and`, `or` e `not`.
:label: tab-c02-logica

| `a` | `b` | `a and b` | `a or b` | `not a` |
|---|---|---|---|---|
| `True` | `True` | `True` | `True` | `False` |
| `True` | `False` | `False` | `True` | `False` |
| `False` | `True` | `False` | `True` | `True` |
| `False` | `False` | `False` | `False` | `True` |
:::

(sec-c02-3)=
## 2.3 Perguntar ao usuário: `input` e conversão de tipos

Até aqui, os valores estavam escritos no próprio programa. A função `input` mostra uma mensagem, espera o usuário digitar algo e apertar Enter, e **devolve o que foi digitado**:

```python
clima = input("O céu está 'nublado' ou 'ensolarado'? ")
temperatura = input("Qual é a temperatura agora? ")
```

No Jupyter, aparece um campo de texto embaixo da célula; no terminal, o cursor fica piscando depois da pergunta. O ponto importante é que `input` **sempre devolve um texto** (`str`), mesmo que o usuário digite um número. Se ele digitar `38`, a variável `temperatura` guarda `"38"`, entre aspas, e comparar esse texto com um número dá erro (veja o quadro abaixo). Para usar a resposta como número, é preciso **convertê-la**:

```python
int("38") + 2, float("36.6"), str(38) + " graus"
```

```text
(40, 36.6, '38 graus')
```

`int` converte para inteiro, `float` para número com casas decimais e `str` para texto. A pergunta da praia, com a resposta convertida, fica `clima == "nublado" and 25 <= int(temperatura) <= 35`.

:::{warning} Erro comum
**Esquecer que `input` devolve texto.** Com `temperatura = input(...)` e a resposta `38`, a comparação `temperatura <= 35` dá

```text
TypeError: '<=' not supported between instances of 'str' and 'int'
```

O Python se recusa a comparar o texto `"38"` com o número `35`. **Correção:** converta logo na leitura, `temperatura = int(input("Qual é a temperatura agora? "))`. A conversão, por sua vez, falha se o texto não for um inteiro escrito com algarismos: `int("vinte")` e `int("3.5")` dão `ValueError: invalid literal for int() with base 10: 'vinte'` (ou `'3.5'`). Para números com casas decimais, use `float`. O Capítulo 5 mostra como o programa pode tratar esse erro e pedir o número de novo, em vez de parar.
:::

(sec-c02-4)=
## 2.4 Decisões: `if`, `elif` e `else`

Na vida real, tomamos decisões assim: se amanhã estiver nublado, levo o guarda-chuva; se estiver ensolarado, visto bermuda; se estiver ventando muito, levo um casaco; fora disso, visto jeans. Em Python:

```python
clima = "ventando"

if clima == "nublado":
    print("Leve o guarda-chuva.")
elif clima == "ensolarado":
    print("Vista bermuda.")
elif clima == "ventando":
    print("Leve um casaco.")
else:
    print("Vista jeans.")
```

```text
Leve um casaco.
```

O Python testa as condições **em ordem**, de cima para baixo, e executa o bloco da **primeira** que for verdadeira; as outras nem são testadas. Se nenhuma for verdadeira, executa o bloco do `else`. A Figura [%s](#fig-c02-1) mostra esse caminho. O `elif` (contração de *else if*, "senão, se") pode aparecer quantas vezes for preciso, ou nenhuma; o `else` é opcional e, se existir, vem por último. Um `if` sozinho, sem `elif` nem `else`, também é válido: o bloco é executado se a condição for verdadeira, e pulado se for falsa.

:::{figure} figuras/fig01_fluxo_if.png
:label: fig-c02-1
:width: 85%

O caminho de um `if`/`elif`/`else`: as condições são testadas em ordem; a primeira verdadeira tem o seu bloco executado e as demais são puladas. Se nenhuma for verdadeira, executa-se o bloco do `else`. Em todos os casos, o programa continua depois da estrutura.
:::

Repare em dois detalhes de escrita, que valem para todas as estruturas do Python:

1. As linhas do `if`, do `elif` e do `else` terminam com **dois-pontos** (`:`).
2. As instruções que pertencem a cada caso ficam **recuadas** em relação a ele, com quatro espaços. Esse recuo, a **indentação**, não é enfeite: é ele que diz ao Python onde o bloco começa e termina. Muitas linguagens usam chaves `{ }` para isso; o Python usa o recuo. O Jupyter e os editores de código recuam automaticamente depois de uma linha terminada em `:`.

Um bloco pode ter várias linhas, todas com o mesmo recuo; a primeira linha sem recuo marca o fim da estrutura:

```python
nome = "Clarice"

if nome == "vahid":
    print("Olá, Vahid!")
elif nome == "bruno":
    print("Olá, Bruno!")
else:
    print("Não te conheço! Quem é você?")
```

```text
Não te conheço! Quem é você?
```

Esse programa tem um problema: se o nome for lido com `input` e o usuário digitar `Vahid`, com V maiúsculo, a comparação `nome == "vahid"` dá `False`, e ele não é reconhecido. Os textos têm **métodos** (funções que se chamam com ponto, como `janela.title` no Capítulo 1) para resolver esse tipo de coisa. `lower` devolve o texto em minúsculas, `upper` em maiúsculas e `strip` tira os espaços das pontas:

```python
"Vahid".lower(), "BRUNO".lower(), "  Ada ".strip(), "python".upper()
```

```text
('vahid', 'bruno', 'Ada', 'PYTHON')
```

Com `nome = input("Qual é o seu nome? ").strip().lower()`, tanto `Vahid` quanto ` VAHID ` viram `vahid`, e a comparação funciona.

:::{warning} Erro comum
**Esquecer o recuo, ou usar `=` no lugar de `==`.** Sem os quatro espaços,

```python
if temperatura > 30:
print("Está quente.")
```

dá `IndentationError: expected an indented block after 'if' statement on line 1`. E escrever `if x = 1:` dá `SyntaxError: invalid syntax. Maybe you meant '==' or ':=' instead of '='?`: o próprio Python sugere a correção. Também é comum esquecer os dois-pontos no fim da linha do `if`, o que dá `SyntaxError: expected ':'`. **Correção:** termine a linha do `if` com `:`, recue o bloco com quatro espaços e compare com `==`.
:::

(sec-c02-5)=
## 2.5 Repetições: `for` e `range`

O jogo dá ao jogador três chances. Poderíamos escrever o código do palpite três vezes, mas e se quiséssemos dez chances? Para repetir instruções, o Python tem o laço (*loop*) `for`:

```python
for numero in range(5):
    print(numero)
```

```text
0
1
2
3
4
```

Leia assim: "para cada `numero` em `range(5)`, execute o bloco recuado". A cada volta (ou **iteração**), a variável `numero` recebe o próximo valor da sequência, e o bloco é executado com ele. A estrutura é a mesma do `if`: dois-pontos no fim da linha e o bloco recuado.

A função `range` produz uma sequência de inteiros. Com um argumento, `range(fim)` vai de 0 até `fim - 1`; com dois, `range(inicio, fim)` começa em `inicio`; com três, `range(inicio, fim, passo)` anda de `passo` em `passo`, e o passo pode ser negativo. **O `fim` nunca entra na sequência** (Figura [%s](#fig-c02-2)):

```python
for i in range(1, 10, 2):
    print(i)
```

```text
1
3
5
7
9
```

:::{figure} figuras/fig02_range.png
:label: fig-c02-2
:width: 90%

Os inteiros produzidos por três chamadas de `range` (em azul). O valor de `fim` (círculo vazado) nunca entra; com passo negativo, a sequência anda para trás. À direita, a lista correspondente, obtida com `list(range(...))`.
:::

O `range` não guarda os números: ele os produz um de cada vez, conforme o `for` pede. Por isso, escrever `range(1, 10, 2)` numa célula mostra só `range(1, 10, 2)`. Para ver a sequência inteira, converta-a em lista: `list(range(1, 10, 2))` dá `[1, 3, 5, 7, 9]`.

O `for` não percorre só `range`: ele percorre qualquer sequência, como as listas do Capítulo 1 e até os textos, letra por letra. Objetos que o `for` sabe percorrer se chamam **iteráveis**.

```python
x = [2, 3, "vahid", "FAT"]
for item in x:
    print(item)

for letra in "UERJ":
    print(letra)
```

```text
2
3
vahid
FAT
U
E
R
J
```

A função `len`, que no Capítulo 1 media listas, também mede textos: `len("universidade")` dá `12`, e `len(list(range(10)))` dá `10`.

Um uso muito comum do `for` é **acumular** um resultado. Para somar os inteiros de 1 a 100, começamos com um total zero e, a cada volta, somamos o número da vez:

```python
total = 0
for n in range(1, 101):
    total = total + n
print(total)
```

```text
5050
```

Repare que o `print` está **fora** do `for` (sem recuo): ele roda uma vez só, depois que o laço termina. Com o `print` recuado, você veria os cem totais parciais.

(sec-c02-6)=
## 2.6 Números aleatórios: o módulo `random`

Para o jogo, o computador precisa "pensar" num número que o jogador não conhece. O módulo `random`, da biblioteca padrão, sorteia números. `random.randint(a, b)` devolve um inteiro entre `a` e `b`, **incluindo os dois** (ao contrário do `range`), todos com a mesma chance; `random.choice(sequencia)` sorteia um elemento de uma lista ou de um texto:

```python
import random
random.seed(1)
cores = ["vermelho", "verde", "azul"]
print(random.choice(cores), random.choice(cores), random.choice(cores))
```

```text
vermelho azul vermelho
```

A Figura [%s](#fig-c02-3) mostra o resultado de 20 mil sorteios com `random.randint(1, 20)`: cada número saiu perto de mil vezes, como se espera de um sorteio justo. As pequenas diferenças (de 936 a 1.069) são as flutuações normais de qualquer sorteio.

:::{figure} figuras/fig03_randint.png
:label: fig-c02-3
:width: 85%

Quantas vezes cada número saiu em 20 mil sorteios com `random.randint(1, 20)` (simulação). A linha tracejada é o valor esperado, mil vezes cada.
:::

E a linha `random.seed(1)`? O computador não sorteia de verdade: ele calcula uma sequência de números que **parece** aleatória, a partir de um número inicial, a **semente**. Por isso esses números se chamam **pseudoaleatórios**. Sem `seed`, o Python escolhe uma semente diferente a cada execução (a partir do relógio do sistema, por exemplo), e os sorteios mudam. Com a mesma semente, a sequência se repete exatamente:

```python
random.seed(42)
print(random.randint(1, 20), random.randint(1, 20), random.randint(1, 20))
random.seed(42)
print(random.randint(1, 20), random.randint(1, 20), random.randint(1, 20))
```

```text
4 1 9
4 1 9
```

Fixar a semente é essencial para **testar** um programa que sorteia (o resultado do teste não pode depender da sorte) e para que os resultados de uma simulação possam ser conferidos por outra pessoa. Num jogo, não faz sentido fixá-la: o número secreto seria sempre o mesmo. Para sorteios ligados a segurança, como senhas, o Python tem outro módulo, o `secrets`.

(sec-c02-7)=
## 2.7 O jogo

Agora temos todas as peças. O programa precisa: perguntar o nome do jogador; sortear o número secreto; repetir três vezes a leitura de um palpite e a comparação com o número; parar mais cedo se o jogador acertar; e, se ele não acertar em nenhuma das três, revelar o número. A Figura [%s](#fig-c02-4) mostra esse roteiro como fluxograma, e o programa completo está em `programas/adivinhe_o_numero.py`:

```python
import random

print("Olá! Qual é o seu nome?")
nome = input()

numero_secreto = random.randint(1, 20)
print(f"Bem, {nome}, estou pensando num número entre 1 e 20.")

for tentativa in range(1, 4):                 # tentativas 1, 2 e 3
    palpite = int(input("Seu palpite: "))     # input devolve texto; int o converte
    if palpite == numero_secreto:
        print(f"Muito bem, {nome}! Você acertou na tentativa {tentativa}.")
        break                                 # sai do for: o jogo acabou

if palpite != numero_secreto:
    print(f"Não foi desta vez. O número era {numero_secreto}.")
```

:::{figure} figuras/fig04_fluxo_jogo.png
:label: fig-c02-4
:width: 90%

Fluxograma do jogo. O laço `for` dá até três tentativas; um acerto executa o `break`, que sai do laço antes do fim. Depois do laço, um único teste decide se é preciso revelar o número secreto.
:::

Três detalhes merecem atenção:

* O `for` usa `range(1, 4)`, e não `range(3)`, para que `tentativa` valha 1, 2 e 3, e a mensagem de acerto diga "na tentativa 1" (e não "na tentativa 0").
* O comando `break` **interrompe o laço** na hora: quando o jogador acerta, não faz sentido pedir mais palpites. O programa pula para a primeira linha depois do `for`. O Capítulo 6 volta ao `break`, junto com o laço `while`.
* O teste depois do laço, `if palpite != numero_secreto`, distingue as duas maneiras de sair do `for`: pelo `break` (acertou, e o teste dá `False`) ou por ter esgotado as tentativas (errou as três, e o teste dá `True`). Ele usa a variável `palpite` criada dentro do laço: em Python, ela continua existindo depois que o `for` termina, com o último valor que recebeu.

Para jogar, rode o programa no terminal (`python adivinhe_o_numero.py`, de dentro da pasta `programas/`) ou copie-o para uma célula do Jupyter. Uma partida perdida, com o que o jogador digitou depois de cada pergunta:

```text
Olá! Qual é o seu nome?
Ada
Bem, Ada, estou pensando num número entre 1 e 20.
Seu palpite: 7
Seu palpite: 15
Seu palpite: 3
Não foi desta vez. O número era 11.
```

e uma ganha:

```text
Olá! Qual é o seu nome?
Ada
Bem, Ada, estou pensando num número entre 1 e 20.
Seu palpite: 10
Seu palpite: 8
Muito bem, Ada! Você acertou na tentativa 2.
```

(Para registrar essas duas partidas no livro, fixamos a semente do sorteio: 7 na primeira e 3 na segunda. No programa, não há `seed`, e cada partida tem um número diferente.) Se o jogador digitar algo que não é um inteiro, como `sete`, o programa para com o `ValueError` da [Seção 2.3](#sec-c02-3).

(sec-c02-8)=
## 2.8 Melhorando o jogo: dicas

Na versão acima, um palpite errado não ensina nada ao jogador, e o melhor que ele pode fazer é chutar números diferentes a cada vez: com três chances entre 20 números, ele ganha em 3 de cada 20 partidas, ou 15%. O jogo fica bem mais interessante se o programa disser, a cada erro, se o palpite foi **alto** ou **baixo**. Com três possibilidades, a estrutura natural é um `if`/`elif`/`else`.

Separamos a comparação numa **função**, `avaliar_palpite`, que recebe o palpite e o número secreto e **devolve** (`return`) uma de três palavras. Como no Capítulo 1, use o `def` como receita; o Capítulo 3 explica as funções, inclusive o `return`. A vantagem de separar essa parte é que ela pode ser **testada** sem jogar, sem `input` e sem sorteio, como faz o caderno do capítulo. O programa está em `programas/adivinhe_com_dicas.py`:

```python
MAXIMO = 20       # o número secreto vai de 1 a MAXIMO
CHANCES = 3       # quantos palpites o jogador tem

def avaliar_palpite(palpite, numero_secreto):
    if palpite == numero_secreto:
        return "acertou"
    elif palpite > numero_secreto:
        return "alto"
    else:
        return "baixo"
```

`MAXIMO` e `CHANCES` são **constantes**: valores fixados no início, escritos em maiúsculas por convenção, para que mudar as regras do jogo seja mudar uma linha. O laço principal usa a função:

```python
for tentativa in range(1, CHANCES + 1):
    palpite = int(input(f"Tentativa {tentativa} de {CHANCES}. Seu palpite: "))
    resultado = avaliar_palpite(palpite, numero_secreto)
    if resultado == "acertou":
        print(f"Muito bem, {nome}! Você acertou na tentativa {tentativa}.")
        break
    elif resultado == "alto":
        print("Muito alto.")
    else:
        print("Muito baixo.")
```

Uma partida (com a semente 3):

```text
Olá! Qual é o seu nome? Ada
Bem, Ada, estou pensando num número entre 1 e 20.
Tentativa 1 de 3. Seu palpite: 10
Muito alto.
Tentativa 2 de 3. Seu palpite: 5
Muito baixo.
Tentativa 3 de 3. Seu palpite: 8
Muito bem, Ada! Você acertou na tentativa 3.
```

Com dicas, existe uma estratégia muito melhor que o chute: palpitar sempre o **meio** do intervalo que ainda é possível. O primeiro palpite é 10; se for alto, o número está entre 1 e 9, e o próximo palpite é 5; e assim por diante. Cada palpite errado elimina metade dos candidatos. Essa estratégia se chama **bisseção** (ou busca binária); a mesma ideia, aplicada a um intervalo de números reais, é o método da bisseção do cálculo numérico, usado para achar raízes de equações. Com $k$ palpites, ela cobre no máximo $1 + 2 + 4 + \dots + 2^{k-1} = 2^k - 1$ números, de modo que a chance de ganhar num jogo de 1 a 20 é

$$P_{\text{com dicas}}(k) = \min\left(1,\; \frac{2^k - 1}{20}\right), \qquad P_{\text{sem dicas}}(k) = \frac{k}{20}.$$

A Figura [%s](#fig-c02-5) confere essas fórmulas com 20 mil partidas simuladas para cada número de chances, usando a própria função `avaliar_palpite`. Com três chances, as dicas mais que dobram a chance de ganhar (de 15% para 35%); com cinco, a vitória é garantida, porque $2^5 - 1 = 31 \geq 20$. Em geral, para garantir a vitória entre $N$ números bastam $\lceil \log_2(N+1) \rceil$ palpites: 5 para 20 números, 10 para mil, 20 para um milhão.

:::{figure} figuras/fig05_chance_vitoria.png
:label: fig-c02-5
:width: 85%

Fração de partidas ganhas, num jogo de 1 a 20, em função do número de chances (20 mil partidas simuladas por ponto). Sem dicas, a chance cresce devagar, $k/20$; com dicas e a estratégia da bisseção, ela dobra a cada chance, até chegar a 1 com cinco chances.
:::

:::{tip} Ideia-chave
Um programa que decide e repete é feito de três peças: **condições** (comparações e `and`/`or`/`not`), **desvios** (`if`/`elif`/`else`) e **laços** (`for`). Separar a parte que decide (aqui, `avaliar_palpite`) da parte que conversa com o usuário (`input`, `print`) permite testar a lógica sem jogar e reaproveitá-la, por exemplo numa simulação ou numa janela.
:::

(sec-c02-9)=
## 2.9 Prática computacional

O caderno do capítulo (`pratica.ipynb`) reproduz os exemplos e propõe as tarefas abaixo. As células que pedem `input` estão marcadas com `# Pede dados ao usuário: rode no seu computador.`; todas as outras rodam sozinhas.

1. **Condições:** escrever, como expressões booleanas, as regras da praia e outras regras do dia a dia, e testá-las com `assert`.
2. **`if`/`elif`/`else`:** a escolha da roupa conforme o clima e o cumprimento que ignora maiúsculas e espaços ([Seção 2.4](#sec-c02-4)), como funções testadas.
3. **`for`:** somas e contagens com `range`, letras de um texto, elementos de uma lista.
4. **`random`:** conferir que a mesma semente repete os sorteios e refazer a Figura [%s](#fig-c02-3).
5. **O jogo:** a função `avaliar_palpite`, uma função `jogar` que recebe o número secreto e uma lista de palpites (no lugar do `input`) e devolve em que tentativa o jogador acertou, os testes de ambas e a simulação da Figura [%s](#fig-c02-5). A versão interativa fica numa célula marcada.

:::{note} Trabalhando com um assistente de programação
Um jogo é um bom exercício para trabalhar com um assistente, porque as regras são claras e fáceis de testar. **Escreva os testes antes** de pedir o código: por exemplo, `avaliar_palpite(10, 10) == "acertou"`, `avaliar_palpite(15, 10) == "alto"`, `avaliar_palpite(1, 10) == "baixo"`; e, para a função que joga uma partida inteira, que com o número secreto 7 e os palpites `[3, 7, 9]` o jogador acerta na tentativa 2, e que com `[1, 2, 3]` ele perde. Peça que a lógica fique em funções que **não** chamam `input` nem `print`, para que os testes rodem sozinhos. Erros típicos dos assistentes neste assunto: usar `range(3)` e mostrar "tentativa 0"; confundir `random.randint(1, 20)` (inclui o 20) com `range(1, 20)` (não inclui); esquecer de converter o `input` com `int`; usar `while True` com uma variável de controle mal atualizada, o que cria um laço infinito; e fixar `random.seed` dentro do jogo, o que faz o número secreto ser sempre o mesmo.
:::

## Resumo do capítulo

1. Comparações (`==`, `!=`, `<`, `>`, `<=`, `>=`) produzem valores booleanos, `True` ou `False`. Não confunda `=` (guardar) com `==` (comparar).
2. `and` exige que as duas condições sejam verdadeiras; `or`, que pelo menos uma seja; `not` inverte.
3. `input` mostra uma pergunta e devolve o que foi digitado, **sempre como texto**; `int`, `float` e `str` convertem entre os tipos, e uma conversão impossível dá `ValueError`.
4. `if`/`elif`/`else` executa o bloco da primeira condição verdadeira (ou o do `else`). Os blocos são marcados pela indentação de quatro espaços, depois de uma linha terminada em `:`.
5. `for variavel in sequencia:` repete o bloco para cada elemento de um `range`, de uma lista ou de um texto. `range(inicio, fim, passo)` nunca inclui o `fim`; `break` interrompe o laço.
6. `random.randint(a, b)` sorteia um inteiro de `a` a `b`, incluindo os dois; `random.choice` sorteia um elemento. Os números são pseudoaleatórios, e `random.seed` torna a sequência reproduzível, o que é indispensável para testar.
7. Separar a lógica (uma função como `avaliar_palpite`) da conversa com o usuário permite testá-la e reaproveitá-la. Com dicas e a estratégia da bisseção, $\lceil\log_2(N+1)\rceil$ palpites bastam para achar um número entre $N$.

## Glossário

**Bisseção (busca binária):** estratégia que divide ao meio, a cada passo, o intervalo onde está a resposta. **Bloco:** conjunto de linhas com o mesmo recuo, que pertencem a um `if`, `elif`, `else` ou `for`. **Booleano (`bool`):** tipo com dois valores, `True` e `False`. **`break`:** comando que interrompe o laço em que está. **Condição:** expressão cujo resultado é `True` ou `False`. **Constante:** variável que não deve mudar durante o programa; por convenção, em maiúsculas. **Conversão de tipo:** transformar um valor de um tipo em outro, com `int`, `float` ou `str`. **Indentação:** recuo no início da linha; em Python, marca os blocos. **Iteração:** cada volta de um laço. **Iterável:** objeto que o `for` sabe percorrer (lista, texto, `range`). **Laço (*loop*):** estrutura que repete um bloco de instruções. **Operador de comparação:** `==`, `!=`, `<`, `>`, `<=`, `>=`. **Operador lógico:** `and`, `or`, `not`. **Pseudoaleatório:** número produzido por uma regra determinística, mas com aparência de sorteio. **Semente:** número inicial do gerador de números pseudoaleatórios; a mesma semente repete a mesma sequência. **Tabela-verdade:** tabela com o resultado de um operador lógico para todas as combinações de entradas.

## Exercícios

**Conceituais**

1. Qual a diferença entre `x = 5` e `x == 5`? Dê um exemplo de linha em que cada um aparece.
2. Escreva, como uma única expressão booleana, a regra: "a aula acontece se for dia útil e não for feriado, ou se houver reposição marcada". Use as variáveis `dia_util`, `feriado` e `reposicao`.
3. Por que `input` devolve sempre um texto? Que problemas isso causa e como resolvê-los?
4. Num `if`/`elif`/`else` com várias condições verdadeiras ao mesmo tempo, quais blocos são executados? Por que a ordem das condições importa? Dê um exemplo em que trocar a ordem muda o resultado.
5. Quantas vezes o bloco de `for i in range(2, 20, 3):` é executado, e com que valores de `i`? E o de `for i in range(10, 2):`?
6. Por que fixar a semente com `random.seed` é útil num teste e ruim num jogo?
7. Com dicas e a estratégia da bisseção, quantos palpites garantem a vitória num jogo de 1 a 100? E de 1 a 1.000.000? Explique de onde vem o logaritmo.

**Leia o código**

8. Sem rodar, diga o que é impresso:
   ```python
   nota = 6.5
   if nota >= 7:
       print("aprovado")
   elif nota >= 5:
       print("prova final")
   else:
       print("reprovado")
   print("fim")
   ```
9. Sem rodar, diga o que é impresso:
   ```python
   palavra = "banana"
   conta = 0
   for letra in palavra:
       if letra == "a":
           conta = conta + 1
   print(conta, len(palavra))
   ```
10. O programa abaixo deveria imprimir a soma de 1 a 10, mas imprime outra coisa. Ache os dois erros.
    ```python
    total = 0
    for n in range(1, 10):
        total = total + n
        print(total)
    ```
11. Este trecho deveria dizer se o usuário é maior de idade, mas para com um erro. Qual é a mensagem, e qual a correção?
    ```python
    idade = input("Sua idade: ")
    if idade >= 18:
        print("maior de idade")
    ```

**Computacionais (no caderno do capítulo)**

12. Escreva uma função `classificar_temperatura(t)` que devolve `"frio"` abaixo de 25, `"agradável"` de 25 a 35 (inclusive) e `"quente"` acima de 35. Teste com 24.9, 25, 35 e 35.1.
13. Use um `for` para contar quantos números de 1 a 1000 são divisíveis por 3 ou por 5 (use o operador `%`). Confira o resultado com uma conta à mão: quantos são divisíveis por 3, quantos por 5, quantos pelos dois?
14. Modifique o jogo para que o número secreto vá de 1 a 100 e o jogador tenha 7 chances, com dicas. Pela fórmula da [Seção 2.8](#sec-c02-8), qual a chance de vitória com a estratégia da bisseção? Confira com uma simulação.
15. Simule 10 mil lançamentos de dois dados (`random.randint(1, 6)` duas vezes) e conte quantas vezes saiu cada soma, de 2 a 12. Qual a soma mais frequente? Compare a contagem com o valor esperado, $10\,000 \times (6 - |s - 7|)/36$.

## Leituras recomendadas

* @sweigart2019, cap. 2: controle de fluxo (`if`, `for`, `while`, `break`), com exemplos curtos e muitas mensagens de erro explicadas.
* @pythondocs, seções 3.2 e 4.1 a 4.4: os primeiros passos de programação, `if`, `for`, `range` e `break` no tutorial oficial, em português.
* @matthes2023, caps. 4, 5 e 7: laços sobre listas, `if` e entrada do usuário, com muitos exercícios curtos.
* @downey2015, cap. 5: condicionais e expressões booleanas, com atenção à lógica.

## Fontes dos dados e das figuras

Este capítulo não usa dados externos. As Figuras [%s](#fig-c02-1) e [%s](#fig-c02-4) são fluxogramas e a [%s](#fig-c02-2) é um diagrama, todos desenhados com Matplotlib. As Figuras [%s](#fig-c02-3) e [%s](#fig-c02-5) vêm de simulações com o módulo `random`, com a semente 2026 (20 mil sorteios e 20 mil partidas por ponto, respectivamente). As partidas mostradas na [Seção 2.7](#sec-c02-7) e na [Seção 2.8](#sec-c02-8) são execuções reais dos programas da pasta `programas/`, com as sementes indicadas no texto. Todas as figuras podem ser regeneradas com `python gerar_figuras.py`.

O jogo de adivinhar um número segue a ideia do primeiro jogo do livro de @sweigart2016 (cap. 3, "Guess the Number"); o texto e o código foram reescritos para este livro.
