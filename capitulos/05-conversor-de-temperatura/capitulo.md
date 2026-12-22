---
title: "5. Aplicativo: conversor de temperatura"
numbering:
  enumerator: "5.%s"
---

Nos Capítulos 1 a 4 você aprendeu as peças separadas: *widgets* e gerenciadores de geometria, decisões com `if`, funções, *callbacks* e eventos de teclado. Neste capítulo juntamos tudo num aplicativo pequeno, mas completo: uma janela em que o usuário digita uma temperatura em graus Fahrenheit, clica num botão e lê o valor em graus Celsius. O programa inteiro cabe em menos de cem linhas, e cada linha tem um motivo para estar lá.

O mais importante do capítulo não é o conversor em si, e sim o **modo de construí-lo**. Primeiro desenhamos a janela no papel. Depois escrevemos a **lógica** (a conversão) como funções comuns, sem nenhuma janela, e as testamos. Em seguida tratamos o que o usuário pode digitar de errado, com `try`/`except`. Só então montamos a interface, passo a passo, e ligamos o botão à lógica. Essa separação entre lógica e interface é o hábito que torna um programa fácil de testar e de modificar, e vamos usá-la em todos os aplicativos do livro (a agenda do Capítulo 8, a calculadora do Capítulo 9).

:::{important} Neste capítulo você vai aprender a:
1. planejar um aplicativo antes de programar: quais *widgets* ele precisa e como eles ficam na grade;
2. separar a lógica (funções que calculam) da interface (a janela que mostra);
3. testar funções com `assert`, inclusive quando o resultado é um número de ponto flutuante;
4. validar o que o usuário digita com `try`/`except`, sem deixar o programa parar com um erro;
5. montar a janela passo a passo, ligar o botão e a tecla Enter à lógica e organizar o programa num arquivo `.py` que pode ser importado.
:::

(sec-c05-1)=
## 5.1 O projeto: desenhar antes de programar

A Figura [%s](#fig-c05-1) mostra o aplicativo pronto. O usuário digitou 212 na caixa da esquerda, clicou na seta e leu o resultado à direita: 212 ℉ são 100 ℃, a temperatura em que a água ferve ao nível do mar.

:::{figure} figuras/fig01_janela_final.png
:label: fig-c05-1
:width: 50%

O conversor de temperatura pronto, depois de converter 212 ℉.
:::

Antes de escrever qualquer linha, vale responder duas perguntas: **quais *widgets*** a janela precisa e **onde** cada um fica. Para o conversor, bastam três elementos principais:

* uma caixa de entrada (`Entry`), `entrada_temperatura`, onde o usuário digita o valor em Fahrenheit;
* um botão (`Button`), `botao_converter`, que, ao ser clicado, lê a caixa, faz a conta e mostra o resultado;
* um rótulo (`Label`), `rotulo_resultado`, que exibe o resultado em Celsius.

Com só isso o aplicativo já funcionaria, mas seria difícil de usar: o usuário não saberia em que unidade digitar. Por isso acrescentamos um rótulo com o símbolo ℉ logo à direita da caixa de entrada, e o rótulo do resultado sempre termina com ℃. O botão leva uma seta (→), que diz "isto vira aquilo" sem precisar de palavras.

Para que a caixa e o símbolo ℉ fiquem sempre juntos, nós os agrupamos num `Frame` (o contêiner que você conheceu no Capítulo 1). A janela fica então com uma grade de **uma linha e três colunas**: o `Frame`, o botão e o rótulo do resultado (Figura [%s](#fig-c05-2)).

:::{figure} figuras/fig02_esboco_grade.png
:label: fig-c05-2
:width: 90%

O esboço da janela (ilustrativo): a grade principal tem três colunas; a primeira é um `Frame` com a sua própria grade, onde ficam a caixa de entrada e o símbolo ℉.
:::

Esse esboço pode ser feito à mão, num papel. Ele economiza tempo: quando você começar a programar, já saberá quantos *widgets* criar, que nomes dar a eles e em que `row` e `column` colocar cada um.

(sec-c05-2)=
## 5.2 A lógica: as funções de conversão

As escalas Celsius e Fahrenheit estão ligadas por uma relação linear. Na escala Celsius a água congela a 0 ℃ e ferve a 100 ℃; na Fahrenheit, a 32 ℉ e a 212 ℉. Um intervalo de 100 graus Celsius corresponde, portanto, a 180 graus Fahrenheit, e

$$F = \frac{9}{5}\,C + 32 \qquad\Longleftrightarrow\qquad C = \frac{5}{9}\,(F - 32). \label{eq-c05-conversao}$$

A Figura [%s](#fig-c05-3) mostra essa reta com alguns pontos conhecidos. Repare que ela cruza a reta $F = C$ em $-40$: é a única temperatura em que as duas escalas dão o mesmo número.

:::{figure} figuras/fig03_reta_conversao.png
:label: fig-c05-3
:width: 85%

A relação ([%s](#eq-c05-conversao)) entre as duas escalas (ilustrativo, desenhado a partir da fórmula), com quatro pontos que servem de teste.
:::

Cada direção da conversão vira uma função de uma linha (funções com `def` e `return` são o assunto do Capítulo 3):

```python
def fahrenheit_para_celsius(fahrenheit):
    """Converte uma temperatura de graus Fahrenheit para graus Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_para_fahrenheit(celsius):
    """Converte uma temperatura de graus Celsius para graus Fahrenheit."""
    return celsius * 9 / 5 + 32


print(fahrenheit_para_celsius(212))
print(fahrenheit_para_celsius(-40))
print(celsius_para_fahrenheit(36.6))
```

```text
100.0
-40.0
97.88000000000001
```

Duas coisas chamam a atenção. Os parênteses em `(fahrenheit - 32)` são indispensáveis: sem eles, o Python faz a multiplicação e a divisão antes da subtração, e `5 / 9 * fahrenheit - 32` com 212 dá 85,78 em vez de 100. E o último resultado não é 97,88, mas `97.88000000000001`. Voltaremos a ele na próxima subseção.

Essas funções **não sabem nada de janelas**: recebem um número e devolvem um número. É exatamente isso que queremos. Uma função assim pode ser testada no Jupyter, usada num programa de terminal, num aplicativo com janela ou num gráfico (a Figura [%s](#fig-c05-3) foi desenhada com `celsius_para_fahrenheit`).

(sec-c05-2-1)=
### 5.2.1 Testar com `assert`

Como saber se a função está certa? Comparando com respostas que você conhece de antemão. A instrução `assert` faz isso: ela avalia uma condição e, se a condição for falsa, para o programa com um erro. Se for verdadeira, não faz nada.

```python
from conversor import fahrenheit_para_celsius

assert fahrenheit_para_celsius(32) == 0
assert fahrenheit_para_celsius(212) == 100
assert fahrenheit_para_celsius(212) == 99
```

```text
Traceback (most recent call last):
  File ".../testes.py", line 5, in <module>
    assert fahrenheit_para_celsius(212) == 99
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError
```

Este arquivo, `testes.py`, importa a função do programa completo (veremos como na [Seção 5.6](#sec-c05-6)). Os dois primeiros `assert` passaram em silêncio; o terceiro (de propósito, errado) parou o programa e apontou a linha culpada. Um bom conjunto de testes usa os pontos da Figura [%s](#fig-c05-3): o ponto de congelamento, o de ebulição e o cruzamento em $-40$. São valores que você sabe de cor e que pegam os erros mais comuns (um sinal trocado, um parêntese esquecido, a fração $5/9$ invertida).

**Números de ponto flutuante.** O computador guarda um `float` em binário, com um número fixo de algarismos, e a maioria das frações decimais (como 0,1 ou 36,6) não tem representação binária exata. Por isso aparecem resultados como

```python
print(0.1 + 0.2)
print(36.6 * 9 / 5 + 32 == 97.88)
```

```text
0.30000000000000004
False
```

Isso não é um defeito do Python; toda linguagem que usa o padrão de ponto flutuante dos processadores se comporta assim. A consequência prática é uma regra: **não compare `float` com `==`** nos testes, a não ser quando o resultado é exato (como 0 e 100 acima). Use `math.isclose`, que aceita uma diferença minúscula:

```python
import math

print(math.isclose(36.6 * 9 / 5 + 32, 97.88))
assert math.isclose(fahrenheit_para_celsius(celsius_para_fahrenheit(36.6)), 36.6)
```

```text
True
```

O segundo teste é de outro tipo, e muito útil: **ida e volta**. Converter de Celsius para Fahrenheit e de volta tem de devolver o valor original, seja qual for. Com um laço `for` (Capítulo 2) você testa muitos valores de uma vez.

:::{tip} Ideia-chave
Escreva a lógica do programa como funções que recebem dados e devolvem dados, sem `print`, sem `input` e sem janelas. Funções assim podem ser testadas com `assert` em segundos, antes de existir qualquer interface.
:::

(sec-c05-3)=
## 5.3 Validar a entrada com `try`/`except`

A caixa de entrada não entrega um número. O método `get()` de um `Entry` devolve sempre um **texto** (`str`), mesmo que o usuário tenha digitado algarismos. Na janela pronta, o usuário digita `212` e o programa recebe `"212"`.

:::{warning} Erro comum
Fazer conta diretamente com o que veio do `Entry`:

```python
texto = entrada_temperatura.get()   # "212"
celsius = (texto - 32) * 5 / 9
```

O Python responde

```text
TypeError: unsupported operand type(s) for -: 'str' and 'int'
```

ou seja, não sabe subtrair um inteiro de um texto. **Correção:** converta o texto antes da conta, com `float(texto)` (ou `int(texto)`, se só fizerem sentido inteiros), como no Capítulo 2 se fazia com o resultado de `input()`.
:::

A conversão com `float()` resolve o caso feliz, mas cria um problema novo: e se o usuário digitar `abc`, ou deixar a caixa vazia, ou escrever `36,6` com vírgula, como se escreve no Brasil? Nos três casos o `float()` não consegue converter e **levanta uma exceção**:

```python
float("36,6")
```

```text
ValueError: could not convert string to float: '36,6'
```

Uma **exceção** é a forma de o Python avisar que algo deu errado durante a execução. Se ninguém a trata, o programa para e mostra a mensagem. Num aplicativo com janela isso é péssimo: o usuário digitou uma letra por engano e a conversão simplesmente não acontece, sem nenhuma explicação na tela.

(sec-c05-3-1)=
### 5.3.1 Tratar a exceção

O bloco `try`/`except` permite **tentar** uma operação e dizer o que fazer se ela levantar uma exceção:

```python
texto = "quarenta"
try:
    numero = float(texto)
    print("Li o número", numero)
except ValueError:
    print("Isso não é um número:", texto)
```

```text
Isso não é um número: quarenta
```

O Python executa o bloco do `try`. Se tudo correr bem, o bloco do `except` é pulado. Se alguma linha levantar um `ValueError`, o resto do `try` é abandonado (o primeiro `print` não acontece) e o Python executa o bloco do `except`. O programa continua normalmente depois.

> **Diga qual exceção você espera.** É possível escrever só `except:`, sem o nome da exceção, mas isso captura **qualquer** erro, inclusive um nome de variável digitado errado no seu próprio código, e esconde o problema. Escreva `except ValueError:` e deixe os outros erros aparecerem.

(sec-c05-3-2)=
### 5.3.2 Aceitar a vírgula decimal

Dois métodos de texto deixam a leitura mais tolerante. `strip()` tira os espaços do começo e do fim (o usuário pode ter apertado a barra de espaço sem querer), e `replace(",", ".")` troca a vírgula pelo ponto:

```python
texto = " 36,6 "
print(texto.strip())
print(texto.strip().replace(",", "."))
print(float(texto.strip().replace(",", ".")))
```

```text
36,6
36.6
36.6
```

Os métodos são chamados um depois do outro, da esquerda para a direita: `strip()` devolve um texto novo, e é desse texto novo que `replace()` é chamado. Juntando tudo, a função que a janela vai usar recebe o texto da caixa e devolve o texto do resultado:

```python
ZERO_ABSOLUTO_F = -459.67  # a menor temperatura possível, em graus Fahrenheit


def ler_numero(texto):
    """Transforma o texto digitado num float; aceita vírgula decimal ("36,6")."""
    return float(texto.strip().replace(",", "."))


def converter_texto(texto):
    """Recebe o texto da caixa de entrada (em °F) e devolve o texto do resultado (em °C)."""
    try:
        fahrenheit = ler_numero(texto)
    except ValueError:
        return "Digite um número"
    if fahrenheit < ZERO_ABSOLUTO_F:
        return "Abaixo do zero absoluto"
    celsius = fahrenheit_para_celsius(fahrenheit)
    return f"{celsius:.1f} \N{DEGREE CELSIUS}".replace(".", ",")
```

Há três novidades pequenas. A exceção levantada dentro de `ler_numero` "sobe" até quem a chamou e é capturada pelo `try` de `converter_texto`. A verificação do zero absoluto ($-273{,}15$ ℃, ou $-459{,}67$ ℉) recusa valores que são números, mas não são temperaturas possíveis. E `{celsius:.1f}` dentro da *f-string* formata o número com **uma casa decimal** (o `f` é de *float*); depois trocamos o ponto pela vírgula, para o resultado sair como se escreve em português. Testando com várias entradas:

```python
for texto in ["212", "98,6", "  -40 ", "abc", "", "-500"]:
    print(repr(texto), "->", converter_texto(texto))
```

```text
'212' -> 100,0 ℃
'98,6' -> 37,0 ℃
'  -40 ' -> -40,0 ℃
'abc' -> Digite um número
'' -> Digite um número
'-500' -> Abaixo do zero absoluto
```

(A função `repr()` mostra o texto entre aspas, para que se vejam os espaços e o texto vazio.) Repare que **ainda não existe janela nenhuma**, e já sabemos que o aplicativo vai se comportar bem com todas essas entradas.

(sec-c05-4)=
## 5.4 A janela, passo a passo

Agora a interface. Vamos montá-la na ordem do esboço da Figura [%s](#fig-c05-2), rodando o programa a cada passo para ver o efeito.

(sec-c05-4-1)=
### 5.4.1 A janela e o título

```python
import tkinter as tk

janela = tk.Tk()
janela.title("Conversor de temperatura")
janela.mainloop()
```

O método `title()` define o texto da barra de título. Rodando só isso, aparece uma janela vazia (Figura [%s](#fig-c05-4)). Nos passos seguintes, o código novo entra **antes** do `mainloop()`, que deve ser sempre a última linha: enquanto a janela está aberta, o programa fica parado nele, atendendo aos cliques.

:::{figure} figuras/fig04_janela_vazia.png
:label: fig-c05-4
:width: 45%

Passo 1: a janela só com o título.
:::

(sec-c05-4-2)=
### 5.4.2 A caixa de entrada e o símbolo ℉

```python
quadro_entrada = tk.Frame(master=janela)
entrada_temperatura = tk.Entry(master=quadro_entrada, width=10)
rotulo_unidade = tk.Label(master=quadro_entrada, text="\N{DEGREE FAHRENHEIT}")

entrada_temperatura.grid(row=0, column=0, sticky="e")
rotulo_unidade.grid(row=0, column=1, sticky="w")
```

A caixa e o rótulo têm como `master` o `quadro_entrada`, e não a janela: eles são posicionados na grade **do quadro**, que tem uma linha e duas colunas. O parâmetro `sticky` "gruda" o *widget* num lado da sua célula, com as letras dos pontos cardeais em inglês: `"e"` (*east*, direita) para a caixa e `"w"` (*west*, esquerda) para o rótulo. Assim o símbolo fica sempre colado à caixa, mesmo que as células fiquem mais largas.

O texto `"\N{DEGREE FAHRENHEIT}"` é a forma de escrever um caractere Unicode pelo seu nome oficial; o Python o troca pelo símbolo ℉. O mesmo caractere pode ser escrito pelo código, `"\u2109"`. Usaremos ainda `"\N{DEGREE CELSIUS}"` (℃, `"\u2103"`) e `"\N{RIGHTWARDS ARROW}"` (→, `"\u2192"`). Os nomes e códigos de todos os caracteres estão na tabela Unicode, que se encontra facilmente na internet.

(sec-c05-4-3)=
### 5.4.3 O botão, o resultado e a grade principal

```python
botao_converter = tk.Button(master=janela, text="\N{RIGHTWARDS ARROW}")

resultado = tk.StringVar(value="\N{DEGREE CELSIUS}")
rotulo_resultado = tk.Label(master=janela, textvariable=resultado, width=22)

quadro_entrada.grid(row=0, column=0, padx=10)
botao_converter.grid(row=0, column=1, pady=10)
rotulo_resultado.grid(row=0, column=2, padx=10)
```

O rótulo do resultado não recebe um `text` fixo, e sim uma `StringVar` (Capítulo 1): quando o programa mudar o valor de `resultado` com `resultado.set(...)`, o rótulo se atualiza sozinho. O valor inicial é só o símbolo ℃. A largura `width=22` (em caracteres) reserva espaço para a mensagem mais longa, para que a janela não mude de tamanho a cada conversão. Os três *widgets* da janela vão para a grade principal, uma linha e três colunas, com `padx` e `pady` dando uma margem em volta (em *pixels*). Com o `mainloop()` no fim, a janela fica como na Figura [%s](#fig-c05-5).

:::{figure} figuras/fig05_janela_montada.png
:label: fig-c05-5
:width: 50%

Passo 2: todos os *widgets* no lugar. A janela já tem a aparência final, mas o botão ainda não faz nada.
:::

:::{warning} Erro comum
Escrever errado o nome de uma opção de *widget*, por exemplo `textvariabel=` em vez de `textvariable=`. O Tkinter não adivinha:

```text
_tkinter.TclError: unknown option "-textvariabel"
```

**Correção:** confira a grafia da opção citada na mensagem (o hífen no começo é da linguagem Tcl, que o Tkinter usa por baixo). A lista de opções de cada *widget* está na documentação do Tkinter.
:::

(sec-c05-5)=
## 5.5 Ligando o botão à lógica

Falta o *callback*: a função que o botão chama quando é clicado (Capítulos 3 e 4). Como a lógica já está pronta e testada, ele é curtíssimo:

```python
def converter(evento=None):
    """Lê a caixa de entrada e mostra o resultado no rótulo."""
    resultado.set(converter_texto(entrada_temperatura.get()))


botao_converter = tk.Button(master=janela, text="\N{RIGHTWARDS ARROW}",
                            command=converter)
entrada_temperatura.bind("<Return>", converter)
```

A função faz três coisas, de dentro para fora: lê o texto da caixa com `get()`, passa-o para `converter_texto` (que nunca levanta exceção, porque já trata a entrada inválida) e coloca o texto devolvido na `StringVar`. O botão a chama pelo parâmetro `command` (escrevemos `converter`, sem parênteses: queremos passar a função, não chamá-la agora).

A última linha usa o `bind` do Capítulo 4 para que a tecla Enter, apertada dentro da caixa, também converta. Quando chamado por um evento, o Tkinter passa à função um objeto evento; quando chamado pelo botão, não passa nada. O parâmetro `evento=None` aceita os dois casos: ele tem um **valor padrão**, usado quando o argumento não é passado.

Com a entrada `abc`, a janela mostra a mensagem em vez de travar (Figura [%s](#fig-c05-6)). Uma alternativa seria abrir uma caixa de alerta com `messagebox.showerror` (Capítulo 4); para um erro tão simples, uma mensagem no próprio rótulo incomoda menos o usuário. O Exercício 11 pede a outra versão.

:::{figure} figuras/fig06_entrada_invalida.png
:label: fig-c05-6
:width: 50%

Com uma entrada inválida, o aplicativo avisa o usuário no lugar do resultado.
:::

Compare com a versão mais direta do *callback*, que faz tudo dentro da própria função:

```python
def converter():
    fahrenheit = float(entrada_temperatura.get())
    celsius = (5 / 9) * (fahrenheit - 32)
    resultado.set(f"{round(celsius, 2)} \N{DEGREE CELSIUS}")
```

Ela funciona com `212`, mas uma letra digitada por engano gera um `ValueError` (que o Tkinter imprime no terminal, sem que nada mude na janela), e não há como testar a conta sem abrir a janela e clicar. Separar a lógica resolveu os dois problemas.

(sec-c05-6)=
## 5.6 O programa completo e os seus testes

O programa completo está em `programas/conversor.py`. Ele tem duas partes, marcadas por comentários: a **lógica** (as quatro funções das Seções 5.2 e 5.3) e a **interface**, uma função `criar_janela()` que monta a janela com o código da Seção 5.4, define o *callback* e devolve a janela pronta. A interface fica dentro de uma função por um motivo que vamos ver já. O fim do arquivo é:

```python
if __name__ == "__main__":
    criar_janela().mainloop()
```

Toda vez que o Python executa um arquivo, ele cria uma variável especial chamada `__name__`. Se o arquivo foi rodado diretamente (`python conversor.py`), ela vale `"__main__"`, e a janela abre. Se o arquivo foi **importado** por outro programa (`import conversor`), ela vale `"conversor"`, e a janela **não** abre: o outro programa recebe só as funções. Esse `if` é o que permite reaproveitar a lógica sem a interface.

Quem aproveita isso é o segundo arquivo, `programas/testar_conversor.py`, que importa as funções e as testa:

```python
import math

from conversor import celsius_para_fahrenheit, converter_texto, fahrenheit_para_celsius

assert fahrenheit_para_celsius(32) == 0          # água congela
assert fahrenheit_para_celsius(212) == 100       # água ferve (ao nível do mar)
assert fahrenheit_para_celsius(-40) == -40       # as escalas se cruzam
assert math.isclose(fahrenheit_para_celsius(98.6), 37)  # corpo humano

for c in [-273.15, -40, 0, 36.6, 100, 1000]:     # ida e volta
    assert math.isclose(fahrenheit_para_celsius(celsius_para_fahrenheit(c)), c, abs_tol=1e-9)

assert converter_texto("212") == "100,0 \N{DEGREE CELSIUS}"
assert converter_texto(" 98,6 ") == "37,0 \N{DEGREE CELSIUS}"
assert converter_texto("abc") == "Digite um número"
assert converter_texto("-500") == "Abaixo do zero absoluto"
print("Todos os testes passaram.")
```

```text
Todos os testes passaram.
```

O teste de ida e volta usa `abs_tol=1e-9` (tolerância absoluta) porque, perto de zero, a tolerância relativa do `math.isclose` é pequena demais. Rode os testes **toda vez** que mudar a lógica: eles levam uma fração de segundo e pegam na hora o que você quebrou sem querer. Para distribuir o aplicativo a quem não tem Python instalado, use o PyInstaller, como no Capítulo 3, sobre o `conversor.py`.

(sec-c05-7)=
## 5.7 Prática computacional

O caderno Jupyter deste capítulo (`pratica.ipynb`) refaz o aplicativo na ordem do texto: primeiro a lógica, com testes, e só no fim a janela. As tarefas são:

1. **Funções de conversão:** escrever e testar `fahrenheit_para_celsius` e `celsius_para_fahrenheit`, inclusive com o teste de ida e volta.
2. **Leitura tolerante:** `ler_numero` e `converter_texto`, com `try`/`except`, testadas contra uma lista de entradas boas e ruins.
3. **Kelvin:** acrescentar as conversões para a escala Kelvin e testá-las.
4. **Tabela de conversão:** imprimir uma tabela de −40 ℉ a 220 ℉ com um laço `for`.
5. **A janela:** montar e abrir o conversor (célula que só roda no seu computador, porque abre uma janela).

:::{note} Trabalhando com um assistente de programação
Peça ao assistente funções de conversão e de leitura da entrada, mas **escreva você os testes antes**: os pontos fixos (32 ℉ = 0 ℃, 212 ℉ = 100 ℃, −40 = −40), a ida e volta com `math.isclose`, as entradas `"abc"`, `""`, `"36,6"` e `" 212 "`, e um valor abaixo do zero absoluto. Erros típicos dos assistentes neste assunto: esquecer os parênteses em `(f - 32)`, comparar `float` com `==` nos testes, usar `except:` ou `except Exception:` genéricos que escondem erros de programação, misturar a fórmula dentro do *callback* da janela (o que impede os testes) e chamar a função no `command` com parênteses (`command=converter()`), o que a executa uma única vez, ao criar o botão. Peça também que a lógica fique fora de qualquer função que use `tk`.
:::

## Resumo do capítulo

1. Planeje antes de programar: liste os *widgets*, dê nomes a eles e desenhe a grade (linhas, colunas e os `Frame`s que agrupam elementos).
2. **Separe a lógica da interface.** As conversões são funções que recebem e devolvem dados, sem janela; o *callback* do botão só lê a entrada, chama a lógica e mostra o resultado.
3. `assert condição` para o programa com `AssertionError` se a condição for falsa. Teste com valores conhecidos (pontos fixos, casos limite) e com propriedades (ida e volta).
4. Números `float` não são exatos: `0.1 + 0.2` dá `0.30000000000000004`. Nos testes, use `math.isclose` em vez de `==`.
5. O `get()` de um `Entry` devolve sempre um `str`; converta com `float()` antes de fazer contas.
6. `try`/`except ValueError` trata a entrada inválida sem parar o programa. Diga sempre qual exceção você espera.
7. `strip()`, `replace()` e a formatação `{x:.1f}` deixam a entrada e a saída adequadas ao usuário brasileiro.
8. `if __name__ == "__main__":` permite que o mesmo arquivo seja um programa (abre a janela) e um módulo importável (só as funções), o que torna a lógica testável num arquivo separado.

## Glossário

**`assert`:** instrução que interrompe o programa com `AssertionError` se a condição for falsa; usada em testes. **Callback:** função passada a um *widget* para ser chamada mais tarde, num clique ou evento. **Exceção:** objeto que o Python cria ao encontrar um erro durante a execução (por exemplo, `ValueError`, `TypeError`); se não for tratada, o programa para. **f-string com formato:** `f"{x:.1f}"` escreve `x` com uma casa decimal. **Interface:** a parte do programa que conversa com o usuário (janela, botões, rótulos). **Lógica:** a parte do programa que calcula, independente da interface. **`math.isclose`:** compara dois `float`s com uma tolerância. **Módulo:** arquivo `.py` cujas funções podem ser importadas por outro programa. **Ponto flutuante:** a representação binária aproximada dos números reais no computador. **`__name__`:** variável que vale `"__main__"` no arquivo executado diretamente e o nome do módulo quando ele é importado. **`sticky`:** opção do `grid` que gruda o *widget* num lado da célula (`"n"`, `"s"`, `"e"`, `"w"`). **`try`/`except`:** bloco que tenta executar um código e define o que fazer se ele levantar uma exceção. **Unicode:** tabela que dá um número e um nome a cada caractere de todas as escritas; `"\N{nome}"` e `"\uXXXX"` inserem um caractere pelo nome ou pelo código. **Valor padrão:** valor que um parâmetro assume quando o argumento não é passado (`evento=None`).

## Exercícios

**Conceituais**

1. Liste três vantagens de escrever as conversões como funções separadas da janela, em vez de fazer a conta dentro do *callback* do botão.
2. Por que o teste `assert celsius_para_fahrenheit(36.6) == 97.88` falha, mesmo com a fórmula certa? Como reescrevê-lo?
3. Qual a diferença entre `command=converter` e `command=converter()`? O que acontece em cada caso quando a janela é criada e quando o botão é clicado?
4. O *callback* `converter(evento=None)` é chamado pelo botão e pela tecla Enter. Por que o parâmetro precisa de um valor padrão? O que aconteceria sem ele, ao apertar Enter?
5. Por que é má ideia escrever `except:` sem o nome da exceção? Dê um exemplo de erro de programação que ele esconderia.

**Leia o código**

6. Sem rodar, diga o que cada linha imprime: `print(float("1e3"))`, `print(float(" 7 "))`, `print(converter_texto("1.000,5"))`. Depois confira no caderno.
7. Encontre o erro: `def fahrenheit_para_celsius(f): return 5 / 9 * f - 32`. Que teste da [Seção 5.2.1](#sec-c05-2-1) o pegaria?
8. O que este trecho imprime, e por quê?
   ```python
   try:
       x = float("abc")
       print("ok")
   except ValueError:
       print("erro")
   print("fim")
   ```
9. Um colega escreveu `rotulo_resultado = tk.Label(master=janela, text=resultado)`, com uma `StringVar` em `text` em vez de `textvariable`. O que aparece no rótulo, e por que ele não se atualiza?

**Computacionais (no caderno do capítulo)**

10. Acrescente à lógica as funções `celsius_para_kelvin` e `fahrenheit_para_kelvin`, com testes (0 ℃ = 273,15 K; o zero absoluto vale 0 K nas duas). Depois acrescente à janela um segundo rótulo de resultado, em kelvins.
11. Mude o conversor para que uma entrada inválida abra uma caixa `messagebox.showerror` (Capítulo 4) em vez de escrever no rótulo. A função `converter_texto` precisa mudar? O que isso diz sobre a separação entre lógica e interface?
12. Faça o conversor funcionar nos dois sentidos: um botão "⇄" troca a direção (Fahrenheit → Celsius ou Celsius → Fahrenheit), e os símbolos dos rótulos mudam de acordo. Escreva primeiro uma função de lógica `converter_texto(texto, sentido)` com testes.
13. Use `celsius_para_fahrenheit` e uma *list comprehension* (Capítulo 3) para montar a lista das temperaturas de −40 ℃ a 100 ℃, de 10 em 10, em Fahrenheit, e imprima uma tabela alinhada com duas colunas.

## Leituras recomendadas

* @tkinterdocs: a documentação oficial do Tkinter, com a lista de opções de cada *widget* e do `grid`.
* @pythondocs, capítulo 8 ("Erros e exceções"): `try`, `except`, `else` e `finally`, com exemplos curtos; há tradução para o português.
* @matthes2023, capítulos 10 e 11: exceções, ler arquivos e escrever testes, num livro de projetos para iniciantes.
* @sweigart2019, capítulo sobre depuração: `assert`, exceções e o hábito de verificar o programa enquanto ele é escrito.

## Fontes dos dados e das figuras

O capítulo não usa dados externos. As Figuras [%s](#fig-c05-1), [%s](#fig-c05-4), [%s](#fig-c05-5) e [%s](#fig-c05-6) são capturas reais das janelas do programa `programas/conversor.py`, feitas com `ferramentas/captura_tk.py`; a aparência das janelas depende do sistema operacional e do gerenciador de janelas. As Figuras [%s](#fig-c05-2) e [%s](#fig-c05-3) foram desenhadas com Matplotlib a partir do esboço e da fórmula ([%s](#eq-c05-conversao)). Todas podem ser regeneradas com `gerar_figuras.py` (o cabeçalho do arquivo traz o comando, que usa uma tela virtual).

A ideia do conversor de temperatura vem do tutorial de @amos2024 no Real Python; o texto e o código foram reescritos para este livro.
