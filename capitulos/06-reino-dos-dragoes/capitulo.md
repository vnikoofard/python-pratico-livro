---
title: "6. Laços com while: o jogo O Reino dos Dragões"
numbering:
  enumerator: "6.%s"
---

No Capítulo 2 você repetiu instruções com o `for`, que percorre uma sequência conhecida de antemão: os números de um `range`, os itens de uma lista. Muitas repetições, porém, não têm um número de voltas definido. Um jogo continua **enquanto** o jogador quiser jogar; uma pergunta é refeita **enquanto** a resposta for inválida; uma simulação roda **até** acontecer um evento. Para isso o Python tem um segundo laço, o `while`, que é o assunto deste capítulo.

O projeto é um jogo de texto, O Reino dos Dragões, adaptado de um dos primeiros jogos do livro de @sweigart2016. O jogador está diante de duas cavernas; numa vive um dragão amigável, na outra um dragão faminto, e ele precisa escolher em qual entrar. O jogo é bobo de propósito: o interesse está na estrutura. Ele tem dois laços `while` (um para validar a escolha, outro para jogar de novo), pausas de suspense com `time.sleep`, um sorteio com `random` e um código organizado em funções, com a lógica separada da interação, como fizemos com o conversor do Capítulo 5. No fim, o mesmo jogo ganha uma janela, e veremos por que, numa janela, a pausa não pode ser feita com `time.sleep`.

:::{important} Neste capítulo você vai aprender a:
1. repetir um bloco de código enquanto uma condição for verdadeira, com `while`, e escolher entre `while` e `for`;
2. evitar e interromper laços infinitos;
3. controlar um laço por dentro, com `break` e `continue`;
4. fazer pausas com `time.sleep` e agendar ações numa janela com `after`;
5. organizar um jogo de texto em funções, testar a sua lógica sem `input()` e simulá-lo milhares de vezes.
:::

(sec-c06-1)=
## 6.1 O jogo

O jogo começa contando a história e fazendo uma pergunta:

> Você está numa terra cheia de dragões. À sua frente há duas cavernas. Numa delas vive um dragão amigável, que divide o seu tesouro com quem chega. Na outra vive um dragão ganancioso e faminto, que devora qualquer visitante.
>
> **Em qual caverna você vai entrar? (1 ou 2)**

O jogador digita 1 ou 2. O programa mostra três frases de suspense, com uma pausa entre elas, sorteia qual das cavernas é a do dragão amigável e anuncia o desfecho. Depois pergunta se o jogador quer jogar de novo. A Figura [%s](#fig-c06-3), mais adiante, mostra duas partidas completas.

Antes de escrever o jogo, precisamos da ferramenta que falta: um laço que se repete sem saber de antemão quantas vezes.

(sec-c06-2)=
## 6.2 Repetir enquanto: o laço `while`

O `while` ("enquanto", em inglês) testa uma condição; se ela for verdadeira, executa o bloco indentado e **volta a testar a condição**. Quando a condição fica falsa, o programa segue para a linha depois do bloco. É como um `if` que se repete:

```python
i = 0
while i < 5:
    print(i)
    i = i + 1
print("fim do laço, i =", i)
```

```text
0
1
2
3
4
fim do laço, i = 5
```

A Figura [%s](#fig-c06-1) mostra o caminho que o programa percorre, e a Tabela [%s](#tab-c06-traco) acompanha as variáveis volta a volta. Vale a pena fazer essa tabela à mão sempre que um laço não se comportar como você espera.

:::{figure} figuras/fig01_fluxograma_while.png
:label: fig-c06-1
:width: 75%

O fluxograma do laço `while` (ilustrativo): a condição é testada antes de cada volta; o corpo se repete enquanto ela for verdadeira.
:::

:::{table} O laço do início da seção, volta a volta.
:label: tab-c06-traco

| Volta | `i` antes | `i < 5`? | Imprime | `i` depois |
|---|---|---|---|---|
| 1 | 0 | verdadeiro | 0 | 1 |
| 2 | 1 | verdadeiro | 1 | 2 |
| 3 | 2 | verdadeiro | 2 | 3 |
| 4 | 3 | verdadeiro | 3 | 4 |
| 5 | 4 | verdadeiro | 4 | 5 |
| — | 5 | **falso** | (sai do laço) | — |
:::

Três observações:

1. A condição é testada **antes** de cada volta. Se ela já começar falsa (por exemplo, com `i = 10`), o corpo não roda nenhuma vez.
2. Alguma coisa **dentro** do corpo precisa mudar a condição; aqui, `i = i + 1`. (Essa linha também pode ser escrita `i += 1`, que é a forma abreviada mais usada.)
3. Depois do laço, `i` vale 5: foi esse valor que tornou a condição falsa.

Este laço em particular seria mais simples com `for i in range(5):`. O `while` mostra a sua utilidade quando o número de voltas não é conhecido, como nas próximas seções.

(sec-c06-2-1)=
### 6.2.1 O laço infinito

Se nada dentro do corpo torna a condição falsa, o laço não termina nunca. Um exemplo extremo é `while 1 < 2:`, cuja condição é sempre verdadeira. O caso comum é mais discreto: esquecer a linha que atualiza a variável.

:::{warning} Erro comum
Esquecer de atualizar a variável da condição:

```python
i = 0
while i < 5:
    print("Ainda dentro do laço")
```

`i` continua valendo 0 para sempre, e o programa imprime a mesma frase sem parar. Para interrompê-lo, aperte **Ctrl+C** no terminal (no Jupyter, o botão ■ de interromper o *kernel*). O Python então para e mostra

```text
Traceback (most recent call last):
  File ".../laco_infinito.py", line 3, in <module>
    print("Ainda dentro do laço")
KeyboardInterrupt
```

**Correção:** garanta que o corpo do laço mude alguma variável da condição (aqui, `i = i + 1`) e, antes de rodar, pergunte-se: "o que faz este laço parar?".
:::

(sec-c06-3)=
## 6.3 Perguntar até a resposta ser válida

Eis um uso típico do `while`: refazer uma pergunta enquanto a resposta não servir. No jogo, só fazem sentido as respostas `"1"` e `"2"`:

```python
caverna = ""
while caverna != "1" and caverna != "2":
    caverna = input("Em qual caverna você vai entrar? (1 ou 2) ")
print("Você escolheu a caverna", caverna)
```

Numa execução em que o jogador digitou `3`, depois `dois` e por fim `2`, a tela fica assim:

```text
Em qual caverna você vai entrar? (1 ou 2) 3
Em qual caverna você vai entrar? (1 ou 2) dois
Em qual caverna você vai entrar? (1 ou 2) 2
Você escolheu a caverna 2
```

Repare no truque da primeira linha: `caverna` começa com o texto vazio, que não é nem `"1"` nem `"2"`, só para que a condição seja verdadeira na primeira vez e a pergunta seja feita. A condição usa `and`: a resposta é inválida se for diferente de `"1"` **e** diferente de `"2"` (Capítulo 2). Ninguém sabe quantas voltas esse laço vai dar; depende do jogador. É exatamente o caso em que o `for` não serve.

> **Os valores são textos.** `input()` devolve sempre um `str`, por isso a comparação é com `"1"`, entre aspas. Comparar com o número `1` daria sempre "diferente" (`"1" == 1` é `False`), e o laço nunca terminaria, por mais que o jogador digitasse 1.

A Tabela [%s](#tab-c06-for-while) resume quando usar cada laço.

:::{table} `for` ou `while`?
:label: tab-c06-for-while

| Situação | Laço | Exemplo |
|---|---|---|
| percorrer uma sequência conhecida | `for` | `for nome in nomes:`, `for i in range(10):` |
| repetir um número conhecido de vezes | `for` | `for _ in range(3):` |
| repetir até uma condição mudar | `while` | perguntar até a resposta ser válida |
| repetir até o usuário mandar parar | `while` | "quer jogar de novo?" |
| repetir até um evento aleatório acontecer | `while` | jogar até ganhar ([Seção 6.6.2](#sec-c06-6-2)) |
:::

(sec-c06-4)=
## 6.4 Controlando o laço por dentro: `break` e `continue`

Às vezes a decisão de parar fica mais natural **no meio** do corpo do laço, e não no começo. Para isso existem duas instruções.

**`break`** encerra o laço imediatamente; o programa segue para a primeira linha depois dele. Ele costuma aparecer com `while True:`, um laço cuja condição é sempre verdadeira e que, portanto, só termina pelo `break`:

```python
n = 1
while True:
    if n * n > 50:
        break
    n = n + 1
print(n)
```

```text
8
```

O programa procura o menor inteiro cujo quadrado passa de 50: testa 1, 2, ..., 7 (49) e para em 8 (64). Ler `while True:` assusta no começo, mas é um padrão comum e claro: "repita, e eu digo lá dentro quando parar". A regra é que todo `while True:` tenha um `break` (ou um `return`, dentro de uma função) alcançável.

**`continue`** pula o resto do corpo **nesta volta** e volta direto para o teste da condição. O exemplo imprime os números de 1 a 10, pulando os múltiplos de 3 (o operador `%` dá o resto da divisão: `9 % 3` é 0; `7 % 3` é 1):

```python
n = 0
while n < 10:
    n = n + 1
    if n % 3 == 0:
        continue
    print(n, end=" ")
```

```text
1 2 4 5 7 8 10 
```

(O argumento `end=" "` faz o `print` terminar com um espaço em vez de pular a linha.) Repare que `n = n + 1` vem **antes** do `continue`. Se viesse depois, ao chegar em 3 o programa pularia a atualização, `n` ficaria em 3 para sempre e teríamos de novo um laço infinito. `break` e `continue` também funcionam dentro de um `for`.

(sec-c06-5)=
## 6.5 Pausas com `time.sleep`

O suspense do jogo vem de pausas entre as frases. O módulo `time`, da biblioteca padrão, tem a função `time.sleep(segundos)`, que simplesmente para o programa pelo tempo pedido (aceita frações, como `0.5`). O mesmo módulo tem `time.time()`, que devolve o número de segundos desde uma data fixa (1º de janeiro de 1970); a diferença entre duas chamadas mede um intervalo de tempo:

```python
import time

inicio = time.time()
for frase in ["três...", "dois...", "um..."]:
    print(frase)
    time.sleep(1)
print("Já!", round(time.time() - inicio, 1), "segundos")
```

```text
três...
dois...
um...
Já! 3.0 segundos
```

Durante o `time.sleep`, o programa **não faz mais nada**: não lê o teclado, não redesenha nada. Num programa de terminal isso é exatamente o que se quer. Numa janela, como veremos na [Seção 6.7](#sec-c06-7), é um problema.

(sec-c06-6)=
## 6.6 O jogo organizado em funções

Com `while`, `time.sleep` e o `random` do Capítulo 2, temos tudo. O programa completo está em `programas/reino_dos_dragoes.py`; a Figura [%s](#fig-c06-2) mostra o seu fluxograma, com os dois laços.

:::{figure} figuras/fig02_fluxograma_jogo.png
:label: fig-c06-2
:width: 80%

O fluxograma do jogo (ilustrativo). O laço da esquerda repete a pergunta até a resposta ser válida; o da direita repete a partida enquanto o jogador quiser.
:::

Seguindo a lição do Capítulo 5, o programa tem duas partes. A primeira é a **lógica**: funções pequenas que recebem valores e devolvem valores, sem `input()`, `print()` ou pausas.

```python
import random


def caverna_valida(texto):
    """True se o texto digitado é uma escolha válida ("1" ou "2")."""
    return texto == "1" or texto == "2"


def sortear_caverna():
    """Sorteia o número da caverna do dragão amigável."""
    return random.randint(1, 2)


def resultado(escolhida, amigavel):
    """O desfecho da aventura: as duas cavernas são números inteiros."""
    if escolhida == amigavel:
        return "Ele divide o tesouro com você!"
    return "Ele devora você numa só mordida!"


def resposta_sim(texto):
    """True se o jogador respondeu sim ("sim", "Sim", "s", " SIM "...)."""
    return texto.strip().lower() in ["s", "sim"]
```

A última função usa duas coisas novas. O método `lower()` devolve o texto com todas as letras minúsculas (o `strip()` você conheceu no Capítulo 5), e o operador `in` verifica se um valor está numa lista. Assim o jogador pode responder `sim`, `Sim`, `s` ou `SIM`, com ou sem espaços. Essas funções podem ser testadas sem jogar:

```python
print(resultado(1, 1))
print(resultado(1, 2))
print(caverna_valida("2"), caverna_valida("3"), caverna_valida(" 1"))
print(resposta_sim(" SIM "), resposta_sim("não"))
```

```text
Ele divide o tesouro com você!
Ele devora você numa só mordida!
True False False
True False
```

A segunda parte é a **interação com o jogador**. A função que pergunta a caverna usa `while True` com um `return` dentro: a função termina, e o laço com ela, assim que a resposta é válida.

```python
def escolher_caverna():
    """Pergunta até receber 1 ou 2; devolve a escolha como inteiro."""
    while True:
        texto = input("Em qual caverna você vai entrar? (1 ou 2) ")
        if caverna_valida(texto):
            return int(texto)
        print("Responda 1 ou 2.")


def explorar_caverna(escolhida):
    """Mostra as frases de suspense, sorteia a caverna amigável e o desfecho."""
    for frase in SUSPENSE:
        print(frase)
        time.sleep(PAUSA)
    amigavel = sortear_caverna()
    print(resultado(escolhida, amigavel))
```

`SUSPENSE` é uma lista com as três frases e `PAUSA` vale 2 (segundos); as duas ficam no começo do arquivo, escritas em maiúsculas, a convenção do Python para valores fixos do programa (as **constantes**). Mudar o ritmo do jogo é mudar um único número. Por fim, a função principal junta as peças no laço da partida:

```python
def main():
    while True:
        mostrar_introducao()
        caverna = escolher_caverna()
        explorar_caverna(caverna)
        if not resposta_sim(input("Você quer jogar de novo? (sim ou não) ")):
            break
        print()
    print("Até a próxima!")
```

O programa termina com o `if __name__ == "__main__": main()` do Capítulo 5, para que outro programa (o da janela, na [Seção 6.7](#sec-c06-7)) possa importar as funções sem começar uma partida. A Figura [%s](#fig-c06-3) mostra duas partidas reais, com as respostas do jogador em verde.

:::{figure} figuras/fig03_partida.png
:label: fig-c06-3
:width: 85%

Duas partidas no terminal. Na primeira, o jogador digitou uma resposta inválida (3), escolheu a caverna 1 e perdeu; na segunda, escolheu a 2 e ganhou.
:::

:::{warning} Erro comum
Comparar o texto do `input()` com o número sorteado. A versão original do jogo converte o sorteio em texto antes de comparar (`escolhida == str(amigavel)`), o que funciona. Mas é fácil esquecer a conversão:

```python
escolhida = input("Em qual caverna você vai entrar? (1 ou 2) ")  # "1"
amigavel = random.randint(1, 2)                                    # 1
print(escolhida == amigavel)
```

```text
False
```

O Python **não dá mensagem de erro nenhuma**: comparar um `str` com um `int` é permitido e dá sempre `False`. O jogador perderia todas as partidas e você levaria um bom tempo para descobrir por quê. **Correção:** converta antes de comparar (`int(escolhida)`, como faz `escolher_caverna`) e teste a lógica com valores conhecidos: o teste `resultado(1, 1)` pegaria o erro na hora.
:::

(sec-c06-6-1)=
### 6.6.1 Testar um jogo que pede `input()`

As funções `escolher_caverna`, `explorar_caverna` e `main` pedem respostas pelo teclado e fazem pausas, por isso não dá para testá-las com `assert` como as outras. É por isso que a lógica foi separada: tudo o que **decide** algo no jogo (se a resposta é válida, quem ganha, se o jogador quer continuar) está nas quatro funções de lógica, que se testam em milissegundos. As funções de interação ficam tão curtas que um erro nelas aparece na primeira partida.

No caderno do capítulo há ainda um recurso útil: `random.seed(n)` fixa o ponto de partida do gerador de números aleatórios, de modo que a mesma sequência de sorteios se repete toda vez que o programa roda. Com a semente fixa, um teste que envolve sorteio dá sempre o mesmo resultado.

(sec-c06-6-2)=
### 6.6.2 Quantas partidas até ganhar?

Como a lógica é feita de funções, podemos fazer algo que nenhum jogador humano faria: jogar dez mil vezes. Quantas partidas, em média, um jogador precisa até a primeira vitória? Ninguém sabe de antemão quantas voltas o laço vai dar, então ele é um `while`:

```python
def partidas_ate_vencer():
    """Joga sempre na caverna 1 até vencer; devolve o número de partidas."""
    partidas = 0
    while True:
        partidas = partidas + 1
        if sortear_caverna() == 1:
            return partidas


random.seed(2026)
amostra = [partidas_ate_vencer() for _ in range(10_000)]
print("média:", sum(amostra) / len(amostra))
print("máximo:", max(amostra))
```

```text
média: 1.9924
máximo: 15
```

(O `_` no lugar da variável do `for` indica que o valor dela não será usado, e o número `10_000` pode ser escrito com o sublinhado separando os milhares.) A cada partida a chance de ganhar é 1/2, então a chance de a primeira vitória vir exatamente na partida $k$ é a de perder $k-1$ vezes e ganhar na seguinte:

$$P(k) = \left(\frac{1}{2}\right)^{k-1}\cdot\frac{1}{2} = \left(\frac{1}{2}\right)^{k}, \qquad k = 1, 2, 3, \dots \label{eq-c06-geometrica}$$

A média dessa distribuição (chamada **geométrica**) é 2 partidas, e a simulação deu 1,99. A Figura [%s](#fig-c06-4) compara as frequências simuladas com a fórmula ([%s](#eq-c06-geometrica)). Um dos dez mil jogadores levou 15 partidas para ganhar; a fórmula diz que isso acontece com probabilidade $(1/2)^{15} \approx 0{,}003\%$, ou seja, cerca de 0,3 jogador em dez mil.

:::{figure} figuras/fig04_partidas_ate_vencer.png
:label: fig-c06-4
:width: 85%

Simulação (ilustrativo): número de partidas até a primeira vitória para 10.000 jogadores, contra a fórmula $(1/2)^k$, em escala log. Nos valores grandes de $k$ há poucos jogadores, e as barras oscilam em torno da fórmula.
:::

(sec-c06-7)=
## 6.7 O jogo com uma janela

O jogo também pode ganhar uma janela com Tkinter: o texto da história num rótulo, dois botões para as cavernas e rótulos para as frases de suspense e o desfecho (Figura [%s](#fig-c06-5)). O programa está em `programas/reino_dos_dragoes_janela.py` e **importa** a lógica do jogo de terminal; não há uma única regra do jogo repetida.

```python
from reino_dos_dragoes import INTRODUCAO, SUSPENSE, resultado, sortear_caverna
```

:::{figure} figuras/fig05_janela_inicio.png
:label: fig-c06-5
:width: 60%

O Reino dos Dragões com janela, no início da partida.
:::

A tentação é escrever o *callback* do botão como a função `explorar_caverna`, com `time.sleep` entre as frases. Não funciona: enquanto o *callback* está parado no `sleep`, o `mainloop` não roda, e a janela **congela**. Ela não redesenha os rótulos, não responde a cliques, e o sistema operacional pode até avisar que o programa "não está respondendo". As três frases apareceriam todas juntas, no fim, seis segundos depois do clique.

A solução do Tkinter é **agendar** em vez de esperar. O método `janela.after(ms, funcao, argumentos...)` pede ao `mainloop` que chame `funcao(argumentos...)` daqui a `ms` milissegundos e devolve o controle imediatamente. O *callback* agenda as três frases e o desfecho, e termina; o `mainloop` continua livre e cumpre a agenda na hora certa:

```python
def entrar(escolhida):
    """Callback dos botões: agenda as frases, uma a cada pausa_ms."""
    botao1.config(state="disabled")  # nada de cliques durante o suspense
    botao2.config(state="disabled")
    desfecho.set("")
    for i in range(3):
        frases[i].set("")
        janela.after((i + 1) * pausa_ms, frases[i].set, SUSPENSE[i])
    janela.after(4 * pausa_ms, terminar, escolhida)
```

Aqui `frases` é uma lista com três `StringVar`, uma para cada rótulo de suspense, e `frases[i].set` é a função que muda o texto do rótulo $i$; o `after` a chamará com o argumento `SUSPENSE[i]`. Os tempos são contados a partir do clique: a primeira frase depois de `pausa_ms`, a segunda depois de `2 * pausa_ms`, e assim por diante. A função `terminar` sorteia a caverna, mostra o desfecho e reativa os botões, que ficaram desativados (`state="disabled"`) durante o suspense para que um segundo clique não misture duas partidas. Os botões chamam `entrar` com o número da caverna por meio de um `lambda` (Capítulo 3):

```python
botao1 = tk.Button(janela, text="Caverna 1", padx=15, pady=10, command=lambda: entrar(1))
botao2 = tk.Button(janela, text="Caverna 2", padx=15, pady=10, command=lambda: entrar(2))
```

A Figura [%s](#fig-c06-6) mostra a janela depois de uma partida.

:::{figure} figuras/fig06_janela_desfecho.png
:label: fig-c06-6
:width: 60%

A janela depois de o jogador escolher a caverna 1: as frases de suspense apareceram uma a uma, e o desfecho, em vermelho.
:::

Repare que a versão com janela **não tem `while`**. O laço do jogo agora é o próprio `mainloop`, que repete "espere um evento, chame o *callback*" até a janela ser fechada; "jogar de novo" é só clicar outra vez. Essa é uma diferença fundamental entre programas de terminal, em que o programa conduz o usuário com perguntas, e programas com janela, em que o usuário conduz e o programa reage a eventos (Capítulo 4).

:::{tip} Ideia-chave
Num programa de terminal, `while` e `time.sleep` controlam o ritmo. Numa janela, quem controla é o `mainloop`: nunca bloqueie um *callback* com `time.sleep` ou com um laço demorado; agende as ações com `after`.
:::

(sec-c06-8)=
## 6.8 Prática computacional

O caderno Jupyter deste capítulo (`pratica.ipynb`) propõe as seguintes tarefas:

1. **Laços `while`:** contagens, o laço infinito (e como interrompê-lo), `break` e `continue`.
2. **A lógica do jogo:** `caverna_valida`, `sortear_caverna`, `resultado` e `resposta_sim`, com testes `assert` e `random.seed`.
3. **O jogo completo:** jogar no próprio caderno (célula que pede `input()` e só roda no seu computador).
4. **Simulação:** quantas partidas até a primeira vitória, comparando com $(1/2)^k$; e uma variante com três cavernas.
5. **A janela:** o jogo com Tkinter e `after` (célula que abre uma janela).

:::{note} Trabalhando com um assistente de programação
Peça ao assistente uma variante do jogo (três cavernas, um placar, vidas), mas **escreva você os testes primeiro**: `caverna_valida` aceita só as respostas válidas (inclusive o caso `" 1"`, com espaço, que você decide se aceita); `resultado(c, c)` é sempre vitória; com `random.seed` fixo, o sorteio se repete; numa simulação com muitas partidas, a fração de vitórias fica perto de 1/N para N cavernas. Erros típicos dos assistentes neste assunto: comparar o `str` do `input()` com o `int` do sorteio, escrever `while True:` sem um `break` alcançável, atualizar o contador depois de um `continue`, misturar `input()` e `print()` dentro das funções de lógica (o que impede os testes) e usar `time.sleep` dentro de um *callback* do Tkinter.
:::

## Resumo do capítulo

1. `while condição:` repete o bloco enquanto a condição for verdadeira; a condição é testada antes de cada volta.
2. Use `for` quando a sequência ou o número de voltas é conhecido; `while` quando o laço depende de algo que só se descobre durante a execução (uma resposta, um sorteio, um evento).
3. Todo laço precisa de algo que o faça parar. Um laço infinito se interrompe com Ctrl+C (`KeyboardInterrupt`) ou com o botão de parar do Jupyter.
4. `break` encerra o laço; `continue` pula para a próxima volta. `while True:` com `break` (ou `return`) é o padrão para "repita até eu mandar parar".
5. `time.sleep(s)` para o programa por `s` segundos; `time.time()` mede intervalos.
6. Separe a lógica do jogo (funções sem `input`, `print` ou `sleep`) da interação: a lógica se testa com `assert`, se reaproveita na versão com janela e pode ser simulada milhares de vezes.
7. `random.seed(n)` torna os sorteios reprodutíveis, o que permite testar código aleatório.
8. Numa janela, nunca use `time.sleep` num *callback*: a janela congela. Agende ações com `janela.after(ms, funcao, argumentos...)`.

## Glossário

**`after`:** método de um *widget* do Tkinter que agenda a chamada de uma função depois de um tempo, em milissegundos, sem bloquear a janela. **`break`:** encerra o laço em que está. **Constante:** valor fixo do programa, escrito por convenção em maiúsculas (`PAUSA`). **`continue`:** pula o resto do corpo do laço e passa para a próxima volta. **Distribuição geométrica:** probabilidade de o primeiro sucesso ocorrer na tentativa $k$, $(1-p)^{k-1}p$. **Fluxograma:** desenho do caminho que um programa percorre, com caixas para ações e losangos para decisões. **`in`:** operador que verifica se um valor está numa sequência (`"s" in ["s", "sim"]`). **Laço infinito:** laço cuja condição nunca fica falsa. **`lower()`:** método que devolve o texto em minúsculas. **Semente (`random.seed`):** número que fixa a sequência de sorteios do gerador aleatório. **`time.sleep`:** para o programa por alguns segundos. **`while`:** laço que se repete enquanto uma condição for verdadeira.

## Exercícios

**Conceituais**

1. Explique a diferença entre `if` e `while`, com um exemplo em que trocar um pelo outro muda o comportamento do programa.
2. Por que, no laço da [Seção 6.3](#sec-c06-3), a variável `caverna` começa com `""`? O que aconteceria se começasse com `"1"`?
3. Reescreva o laço da [Seção 6.3](#sec-c06-3) com `while True:` e `break`. Qual das duas versões você acha mais clara? Por quê?
4. Por que `time.sleep` funciona bem no jogo de terminal e mal no jogo com janela? O que o `after` faz de diferente?
5. Por que separar `resultado(escolhida, amigavel)` de `explorar_caverna(escolhida)`? Cite duas coisas que essa separação permitiu fazer neste capítulo.

**Leia o código**

6. Sem rodar, diga o que cada trecho imprime (ou se ele nunca termina):
   ```python
   n = 10
   while n > 0:
       n = n - 3
   print(n)
   ```
   ```python
   n = 0
   while n != 7:
       n = n + 2
   print(n)
   ```
7. O que este trecho imprime? Quantas vezes o `print` é executado?
   ```python
   for i in range(1, 6):
       if i == 4:
           break
       if i == 2:
           continue
       print(i)
   ```
8. Encontre o erro (o programa trava depois de imprimir `1 2`):
   ```python
   n = 1
   while n < 10:
       if n % 3 == 0:
           continue
       print(n, end=" ")
       n = n + 1
   ```
   (Dica: o que acontece quando `n` chega a 3? Faça a tabela volta a volta, como a Tabela [%s](#tab-c06-traco).)
9. Um colega escreveu o *callback* `def entrar(c): time.sleep(2); rotulo.config(text=resultado(c, sortear_caverna()))`. Descreva o que o jogador vê ao clicar.

**Computacionais (no caderno do capítulo)**

10. Faça uma versão com três cavernas: uma com tesouro, uma com o dragão faminto e uma vazia ("A caverna está vazia. Você volta para casa."). Escreva primeiro os testes da nova função `resultado`.
11. Acrescente um placar: o jogo conta vitórias e derrotas e mostra o placar ao final de cada partida e na despedida.
12. Use a simulação da [Seção 6.6.2](#sec-c06-6-2) para estimar a média de partidas até a primeira vitória com 3, 4 e 5 cavernas. Compare com a fórmula $1/p$, em que $p$ é a probabilidade de vencer em cada partida.
13. Escreva o jogo de adivinhar um número do Capítulo 2 com `while`, de modo que o jogador tenha tentativas ilimitadas e o programa conte quantas ele usou.

## Leituras recomendadas

* @sweigart2016, capítulo 5 ("Dragon Realm"): a versão original do jogo, com a explicação linha a linha; o livro inteiro é feito de jogos de texto e está disponível gratuitamente no site do autor.
* @pythondocs, seções 3 e 4: o primeiro `while` do tutorial e, em "Mais ferramentas de controle de fluxo", `break`, `continue` e o `else` dos laços, que não usamos aqui.
* @matthes2023, capítulo 7: entrada do usuário e laços `while`, com exemplos curtos.
* @tkinterdocs: a documentação do Tkinter, incluindo o método `after` e o modelo de eventos.

## Fontes dos dados e das figuras

O capítulo não usa dados externos. O jogo é uma adaptação de "Dragon Realm" [@sweigart2016]. As Figuras [%s](#fig-c06-1) e [%s](#fig-c06-2) são fluxogramas desenhados com Matplotlib. A Figura [%s](#fig-c06-3) é a saída real de `programas/reino_dos_dragoes.py`, executado com as respostas do jogador fixas, sem as pausas e com a semente aleatória escolhida para mostrar uma derrota e uma vitória. A Figura [%s](#fig-c06-4) é uma simulação com 10.000 jogadores (semente 2026). As Figuras [%s](#fig-c06-5) e [%s](#fig-c06-6) são capturas reais das janelas de `programas/reino_dos_dragoes_janela.py`, feitas com `ferramentas/captura_tk.py`. Todas podem ser regeneradas com `gerar_figuras.py` (o cabeçalho do arquivo traz o comando, que usa uma tela virtual).
