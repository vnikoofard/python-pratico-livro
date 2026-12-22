---
title: "4. Eventos de mouse e teclado e caixas de alerta"
numbering:
  enumerator: "4.%s"
---

No Capítulo 3 você viu que um programa com janela é **orientado a eventos**: ele monta a interface, entra no `mainloop()` e daí em diante só reage ao que o usuário faz. Até aqui, porém, o único evento que os seus programas sabiam tratar era o clique num botão, por meio do parâmetro `command`. Uma janela recebe muito mais do que isso: cliques com cada botão do mouse em qualquer ponto, movimentos e arrastos, teclas apertadas, a tentativa de fechar a janela.

Este capítulo mostra como ligar **qualquer evento** a uma função com o método `bind`, e como a função descobre o que aconteceu (onde foi o clique, qual tecla foi apertada) lendo o **objeto evento** que o Tkinter lhe entrega. Com isso você vai construir pequenos programas: uma janela que diz qual botão do mouse foi clicado, um quadro para desenhar com o mouse, um registro das teclas apertadas e uma bola que anda com as setas. No fim, as **caixas de alerta** do módulo `messagebox` permitem avisar o usuário e fazer perguntas de sim ou não, como a confirmação antes de fechar um programa.

:::{important} Neste capítulo você vai aprender a:
1. ligar eventos de mouse e de teclado a funções com `bind` e escrever as sequências de eventos (`<Button-1>`, `<B1-Motion>`, `<Key>`, `<Return>`);
2. usar o objeto evento para saber a posição do mouse (`x`, `y`), o botão (`num`) e a tecla (`char`, `keysym`);
3. desenhar e mover figuras num `Canvas` em resposta ao mouse e ao teclado, mantendo a lógica testável;
4. mostrar avisos e fazer perguntas com `messagebox` e tratar corretamente a resposta;
5. pedir confirmação antes de fechar uma janela.
:::

(sec-c04-1)=
## 4.1 Ligar um evento a uma função: `bind`

Um **evento** é qualquer coisa que acontece na interface e que o Tkinter percebe: um botão do mouse apertado ou solto, o mouse se movendo, uma tecla apertada, o mouse entrando num *widget*. O parâmetro `command` de um botão é um atalho para um único evento (o clique naquele botão). Para os outros, todo *widget* tem o método `bind` ("ligar"):

```python
widget.bind("<Button-1>", funcao)
```

O primeiro argumento é a **sequência do evento**, um texto entre os sinais `<` e `>` que diz qual evento interessa; o segundo é a função a chamar, sem parênteses (pelo mesmo motivo do `command`, Capítulo 3). A Tabela [%s](#tab-c04-1) lista as sequências usadas neste capítulo.

:::{table} Sequências de eventos mais usadas no Tkinter.
:label: tab-c04-1

| Sequência | Quando acontece |
|---|---|
| `<Button-1>`, `<Button-2>`, `<Button-3>` | botão esquerdo, do meio e direito do mouse apertado |
| `<ButtonRelease-1>` | botão esquerdo solto |
| `<Double-Button-1>` | clique duplo com o botão esquerdo |
| `<Motion>` | mouse se movendo sobre o *widget* |
| `<B1-Motion>` | mouse se movendo com o botão esquerdo apertado (arrastar) |
| `<Enter>`, `<Leave>` | mouse entrando no *widget* e saindo dele |
| `<Key>` | qualquer tecla apertada |
| `<Return>`, `<Escape>`, `<Up>`, `<Left>`, ... | uma tecla específica (Enter, Esc, setas) |
| `"a"`, `<Control-s>` | a tecla "a"; Ctrl junto com "s" |
:::

Há uma diferença importante entre as duas formas. A função de `command` é chamada **sem argumentos**. A função de `bind` é chamada com **um argumento**: o objeto evento, que descreve o que aconteceu. Por isso toda função usada com `bind` tem um parâmetro, que neste livro se chama `evento`.

(sec-c04-2)=
## 4.2 Cliques do mouse

O programa `programas/cliques.py` liga cada botão do mouse a uma função diferente. Cada função cria um rótulo dizendo qual botão foi clicado e onde:

```python
janela = tk.Tk()
janela.title("Cliques do mouse")
janela.geometry("320x220")
tk.Label(janela, text="Clique em qualquer lugar da janela").pack(pady=5)

def clique_esquerdo(evento):
    tk.Label(janela, text=f"Clique esquerdo em x={evento.x}, y={evento.y}").pack()

def clique_do_meio(evento):
    tk.Label(janela, text=f"Clique do meio em x={evento.x}, y={evento.y}").pack()

def clique_direito(evento):
    tk.Label(janela, text=f"Clique direito em x={evento.x}, y={evento.y}").pack()

janela.bind("<Button-1>", clique_esquerdo)
janela.bind("<Button-2>", clique_do_meio)
janela.bind("<Button-3>", clique_direito)
```

Rode o programa e clique com os três botões em vários pontos (Figura [%s](#fig-c04-1)). Como os eventos foram ligados à **janela**, eles valem para qualquer ponto dela, inclusive sobre os rótulos: um evento num *widget* também é entregue às ligações da janela que o contém. Para reagir só aos cliques num *widget* específico, chame `bind` nesse *widget*, como na [Seção 4.4](#sec-c04-4).

:::{figure} figuras/fig01_cliques.png
:label: fig-c04-1
:width: 50%

A janela de `cliques.py` depois de quatro cliques. Cada linha foi criada pela função ligada ao botão do mouse usado, com a posição do clique.
:::

Dois cuidados práticos. Em muitos *mouses* o botão do meio é a própria roda (aperte-a, não gire). E no macOS, conforme a versão do Tk, o clique com o botão direito pode chegar como `<Button-2>` em vez de `<Button-3>`; se o seu programa não reagir ao botão direito num Mac, ligue a mesma função às duas sequências.

(sec-c04-3)=
## 4.3 O objeto evento

O argumento que o Tkinter passa à função é um objeto com vários **atributos** (valores guardados dentro dele, lidos com ponto, como `evento.x`). A forma mais rápida de conhecê-lo é mostrá-lo com `print`:

```python
def mostrar_evento(evento):
    print(evento)
    print("botão:", evento.num, "| x:", evento.x, "| y:", evento.y)

janela.bind("<Button-1>", mostrar_evento)
janela.bind("<Button-3>", mostrar_evento)
```

Um clique esquerdo e depois um direito, em pontos diferentes da janela, mostram no terminal:

```text
<ButtonPress event num=1 x=57 y=112>
botão: 1 | x: 57 | y: 112
<ButtonPress event num=3 x=210 y=40>
botão: 3 | x: 210 | y: 40
```

Os números que você verá dependem de onde clicar. A Tabela [%s](#tab-c04-2) resume os atributos mais úteis.

:::{table} Atributos do objeto evento usados neste capítulo.
:label: tab-c04-2

| Atributo | O que guarda | Eventos |
|---|---|---|
| `x`, `y` | posição do mouse em pixels, a partir do canto superior esquerdo do *widget* | mouse |
| `x_root`, `y_root` | a mesma posição, mas medida a partir do canto da tela | mouse |
| `num` | qual botão do mouse (1, 2 ou 3) | cliques |
| `char` | o caractere digitado (texto vazio para teclas como as setas) | teclado |
| `keysym` | o nome da tecla (`a`, `A`, `space`, `Return`, `Up`, `Shift_L`) | teclado |
| `widget` | o *widget* que recebeu o evento | todos |
:::

Repare no sistema de coordenadas: o ponto $(0, 0)$ é o canto **superior** esquerdo, `x` cresce para a direita e `y` cresce **para baixo**, ao contrário do plano cartesiano da matemática. Todo o Tkinter, inclusive o `Canvas`, usa essa convenção.

:::{warning} Erro comum
Esquecer o parâmetro da função usada com `bind`:

```python
def clique_esquerdo():
    print("clique!")

janela.bind("<Button-1>", clique_esquerdo)
```

O programa abre normalmente, mas a cada clique o terminal mostra:

```text
Exception in Tkinter callback
Traceback (most recent call last):
  File ".../tkinter/__init__.py", line 1968, in __call__
    return self.func(*args)
           ^^^^^^^^^^^^^^^^
TypeError: clique_esquerdo() takes 0 positional arguments but 1 was given
```

O Tkinter chamou a função com um argumento (o evento), e ela não aceita nenhum. Note que o erro não fecha a janela: ele aparece no terminal (ou embaixo da célula, no Jupyter), e a janela continua aberta sem fazer o que devia. Quando uma janela "não reage", olhe o terminal. **Correção:** `def clique_esquerdo(evento):`, mesmo que a função não use o evento.
:::

O erro inverso também acontece: querer ligar a um evento uma função feita para `command`, que não tem parâmetro. Em vez de mudar a função, embrulhe-a numa `lambda` que recebe e ignora o evento. Por exemplo, no jogo de adivinhar do Capítulo 3, a linha

```python
janela.bind("<Return>", lambda evento: verificar())
```

faz a tecla Enter funcionar como o botão "Verificar", e a função `verificar` continua servindo ao botão.

(sec-c04-4)=
## 4.4 Movimento e arrasto: um quadro para desenhar

Os eventos de movimento chegam muitas vezes por segundo enquanto o mouse anda, cada um com a posição daquele instante. O programa `programas/quadro.py` usa três deles num `Canvas` (o *widget* de desenho do Capítulo 1): `<Motion>` mostra as coordenadas num rótulo, `<Button-1>` marca o início de um traço e `<B1-Motion>` desenha enquanto o botão esquerdo está apertado. O botão direito apaga tudo.

```python
ultimo = None   # último ponto desenhado (x, y), ou None se o botão está solto

def comecar(evento):
    global ultimo
    ultimo = (evento.x, evento.y)

def desenhar(evento):
    global ultimo
    if ultimo is not None:
        quadro.create_line(ultimo[0], ultimo[1], evento.x, evento.y, width=3, fill="navy")
    ultimo = (evento.x, evento.y)
    mostrar_posicao(evento)

quadro.bind("<Motion>", mostrar_posicao)
quadro.bind("<Button-1>", comecar)
quadro.bind("<B1-Motion>", desenhar)
quadro.bind("<Button-3>", apagar)
```

A ideia do desenho é ligar pontos consecutivos: a cada evento de arrasto, o programa traça uma linha reta curta do último ponto até o ponto atual e guarda o ponto atual como "último". Como os eventos chegam muito próximos uns dos outros, a sequência de retas curtas parece uma curva (Figura [%s](#fig-c04-2)). A variável `ultimo` precisa durar entre um evento e o próximo, por isso é global, e as funções que a alteram declaram `global ultimo` (Capítulo 3). A função `mostrar_posicao` só faz `posicao.set(f"x = {evento.x}, y = {evento.y}")` numa `StringVar` ligada ao rótulo, e `apagar` chama `quadro.delete("all")`, que remove todos os desenhos do `Canvas`.

:::{figure} figuras/fig02_quadro.png
:label: fig-c04-2
:width: 55%

O quadro de `quadro.py` depois de um arrasto com o botão esquerdo. O rótulo de cima mostra a posição do último evento de movimento.
:::

O valor `None` (Capítulo 3) serve aqui como marcador de "ainda não há ponto". O teste `ultimo is not None` lê-se "`ultimo` não é `None`"; para comparar com `None`, use `is` e `is not` em vez de `==` e `!=`.

(sec-c04-5)=
## 4.5 Eventos do teclado

O programa `programas/teclado.py` registra cada tecla apertada criando um rótulo com dois atributos do evento, o caractere e o nome da tecla:

```python
def tecla_apertada(evento):
    """Cria um rótulo com o caractere (char) e o nome da tecla (keysym)."""
    tk.Label(janela, text=f"char = {evento.char!r}   keysym = {evento.keysym}").pack()

janela.bind("<Key>", tecla_apertada)
```

O `!r` dentro das chaves da f-string mostra o texto com as aspas, o que deixa visível um caractere vazio ou um espaço. A Figura [%s](#fig-c04-3) mostra a janela depois de algumas teclas, e a Tabela [%s](#tab-c04-3) resume o que cada tipo de tecla produz.

:::{figure} figuras/fig03_teclado.png
:label: fig-c04-3
:width: 45%

A janela de `teclado.py` depois das teclas P maiúsculo, y, espaço, Enter, seta para cima, Shift e Esc. As setas e o Shift sozinho não produzem caractere (`char` vazio), mas têm nome (`keysym`).
:::

:::{table} O caractere (`char`) e o nome (`keysym`) de algumas teclas (Tk 9.0 no Linux).
:label: tab-c04-3

| Tecla | `evento.char` | `evento.keysym` |
|---|---|---|
| a | `'a'` | `a` |
| Shift + a | `'A'` | `A` |
| espaço | `' '` | `space` |
| Enter | `'\r'` | `Return` |
| Esc | `'\x1b'` | `Escape` |
| Backspace | `'\x08'` | `BackSpace` |
| seta para cima | `''` | `Up` |
| Shift esquerdo | `''` | `Shift_L` |
| F1 | `''` | `F1` |
:::

Use `char` quando interessa **o texto** digitado e `keysym` quando interessa **qual tecla** foi apertada (setas, Enter, Esc, teclas de função). Os códigos como `'\r'` e `'\x1b'` são caracteres de controle, sem desenho na tela.

Dois detalhes sobre o teclado. Primeiro, os eventos de tecla vão para o *widget* que tem o **foco**, o que está "selecionado" para receber o que for digitado. Ligar `<Key>` à janela funciona porque, como no mouse, os eventos de qualquer *widget* dela também chegam às ligações da janela; mas a janela precisa estar ativa (clique nela uma vez, se as teclas não fizerem efeito). Segundo, para uma tecla específica, use a sua sequência em vez de `<Key>` e um `if`: `janela.bind("<Escape>", ...)` chama a função só quando Esc é apertado.

(sec-c04-6)=
## 4.6 Mover uma figura com as setas

Juntando `keysym` e o `Canvas`, dá para mover uma figura com as setas do teclado, o começo de qualquer jogo. O programa `programas/setas.py` segue a divisão do Capítulo 3: a **lógica** fica numa função comum, que recebe a posição atual e o nome da tecla e devolve a nova posição; a **interface** desenha a bola e chama a lógica a cada tecla.

```python
LARGURA, ALTURA = 300, 200
RAIO = 15
PASSO = 20

def mover(x, y, tecla):
    """Devolve a nova posição (x, y) do centro da bola depois de apertar `tecla`."""
    if tecla == "Left":
        x = x - PASSO
    elif tecla == "Right":
        x = x + PASSO
    elif tecla == "Up":
        y = y - PASSO       # no Canvas, o eixo y cresce para baixo
    elif tecla == "Down":
        y = y + PASSO
    x = min(max(x, RAIO), LARGURA - RAIO)
    y = min(max(y, RAIO), ALTURA - RAIO)
    return x, y
```

As duas últimas contas impedem a bola de sair do quadro: `max(x, RAIO)` não deixa o centro chegar mais perto da borda esquerda que o raio, e `min(..., LARGURA - RAIO)` faz o mesmo com a borda direita. Como `mover` não depende da janela, ela se testa com `print` ou `assert`:

```python
print(mover(150, 100, "Right"))
print(mover(150, 100, "Up"))
print(mover(150, 100, "a"))
print(mover(280, 100, "Right"))
```

```text
(170, 100)
(150, 80)
(150, 100)
(285, 100)
```

A tecla "a" não muda nada, e a bola perto da borda direita para em $x = 300 - 15 = 285$. A interface cria a bola com `create_oval`, que recebe os cantos do retângulo em volta do círculo, e a cada tecla a reposiciona com o método `coords`:

```python
x, y = LARGURA // 2, ALTURA // 2
bola = quadro.create_oval(x - RAIO, y - RAIO, x + RAIO, y + RAIO, fill="orange")

def seta(evento):
    global x, y
    x, y = mover(x, y, evento.keysym)
    quadro.coords(bola, x - RAIO, y - RAIO, x + RAIO, y + RAIO)

janela.bind("<Key>", seta)
```

:::{figure} figuras/fig04_setas.png
:label: fig-c04-4
:width: 50%

A bola de `setas.py`, que começou no centro do quadro, depois de quatro toques na seta para a direita, dois na seta para cima e um na seta para a esquerda.
:::

O resultado está na Figura [%s](#fig-c04-4). O `create_oval` devolve um número que identifica a bola dentro do `Canvas`; é esse número, guardado em `bola`, que `coords` usa para saber qual desenho mover.

(sec-c04-7)=
## 4.7 Caixas de alerta: `messagebox`

Às vezes o programa precisa chamar a atenção do usuário: avisar que algo deu certo, alertar sobre um erro ou fazer uma pergunta antes de uma ação. Para isso o Tkinter tem as **caixas de alerta** do módulo `tkinter.messagebox`: pequenas janelas com uma mensagem, um ícone e botões. Esse módulo precisa ser importado à parte.

:::{warning} Erro comum
Importar só o `tkinter` e usar `tkinter.messagebox`:

```python
import tkinter

tkinter.messagebox.showinfo("Aviso", "Isso é só um aviso!")
```

```text
Traceback (most recent call last):
  File "exemplo.py", line 3, in <module>
    tkinter.messagebox.showinfo("Aviso", "Isso é só um aviso!")
    ^^^^^^^^^^^^^^^^^^
AttributeError: module 'tkinter' has no attribute 'messagebox'
```

`messagebox` é um submódulo do `tkinter`, e `import tkinter` não o carrega. (No Jupyter o mesmo código às vezes funciona, porque outra célula já o carregou; num `.py`, falha.) **Correção:** `from tkinter import messagebox` e depois `messagebox.showinfo(...)`, ou `import tkinter.messagebox`.
:::

O programa `programas/alertas.py` repete o exemplo das notas: mostra um aviso, faz uma pergunta e escreve na janela um rótulo conforme a resposta.

```python
import tkinter as tk
from tkinter import messagebox

janela = tk.Tk()
janela.title("Caixas de alerta")

messagebox.showinfo("Mensagem de aviso", "Isso é só um aviso!", parent=janela)
resposta = messagebox.askquestion("A pergunta", "Você já ama o Python?", parent=janela)

if resposta == "yes":
    tk.Label(janela, text="Sim, já me apaixonei por Python!").pack(pady=10)
else:
    tk.Label(janela, text="Não, é terrível!").pack(pady=10)
```

Cada função recebe o **título** da caixa e a **mensagem**; `parent=janela` diz a qual janela a caixa pertence, para que ela apareça sobre essa janela. As caixas são **modais**: enquanto uma está aberta, o programa para na linha que a criou e a janela principal não responde; quando o usuário clica num botão, a função devolve a resposta e o programa continua. A Figura [%s](#fig-c04-5) mostra as duas caixas, e a Figura [%s](#fig-c04-6), a janela depois de responder "sim".

:::{figure} figuras/fig05_caixas.png
:label: fig-c04-5
:width: 85%

As caixas de `alertas.py`: à esquerda, `showinfo`; à direita, `askquestion`. Os botões aparecem no idioma configurado no sistema (aqui, em português); a resposta devolvida é sempre `"yes"` ou `"no"`, qualquer que seja o idioma.
:::

:::{figure} figuras/fig06_resposta.png
:label: fig-c04-6
:width: 50%

A janela principal de `alertas.py` depois de responder "sim" à pergunta.
:::

O módulo tem uma função para cada tipo de caixa (Tabela [%s](#tab-c04-4)). As de aviso só têm o botão OK; as de pergunta devolvem a escolha do usuário, mas não todas do mesmo jeito.

:::{table} Funções de `tkinter.messagebox` e o que cada uma devolve (conferido com Python 3.12 e Tk 9.0, respondendo às caixas por código).
:label: tab-c04-4

| Função | Ícone e botões | Devolve |
|---|---|---|
| `showinfo` | informação; OK | `"ok"` |
| `showwarning` | alerta; OK | `"ok"` |
| `showerror` | erro; OK | `"ok"` |
| `askquestion` | pergunta; Sim e Não | o texto `"yes"` ou `"no"` |
| `askyesno` | pergunta; Sim e Não | `True` ou `False` |
| `askokcancel` | pergunta; OK e Cancelar | `True` ou `False` |
| `askretrycancel` | alerta; Repetir e Cancelar | `True` ou `False` |
| `askyesnocancel` | pergunta; Sim, Não e Cancelar | `True`, `False` ou `None` |
:::

A diferença entre `askquestion` e `askyesno` é uma armadilha. Com `askquestion`, escrever `if resposta:` está errado, porque qualquer texto não vazio vale como verdadeiro num `if`, inclusive `"no"`: `bool("no")` é `True`. Compare sempre com o texto, `if resposta == "yes":`, ou use `askyesno`, que devolve um booleano e permite `if messagebox.askyesno(...):`.

### Confirmar antes de fechar

Um uso clássico das caixas de pergunta é confirmar antes de fechar um programa. O "X" da barra de título também gera um evento, mas ele não se liga com `bind`, e sim com o método `protocol` da janela, que recebe o nome `"WM_DELETE_WINDOW"` e a função a chamar no lugar de fechar:

```python
def fechar():
    """Pede confirmação antes de fechar a janela."""
    if messagebox.askokcancel("Sair", "Quer mesmo fechar o programa?", parent=janela):
        janela.destroy()

tk.Button(janela, text="Sair", command=fechar).pack()
janela.protocol("WM_DELETE_WINDOW", fechar)
```

Agora o botão "Sair" e o "X" passam pela mesma função. O método `destroy` fecha a janela e encerra o `mainloop`; se o usuário clicar em Cancelar, `askokcancel` devolve `False` e nada acontece. Num programa que guarda dados (como a agenda do Capítulo 8), é aqui que se pergunta "salvar antes de sair?".

:::{tip} Ideia-chave
`command` liga um botão a uma função sem argumentos; `bind` liga **qualquer evento** de **qualquer *widget*** a uma função que recebe o objeto evento; `protocol("WM_DELETE_WINDOW", ...)` trata o fechamento da janela. As caixas de `messagebox` são modais: param o programa até o usuário responder.
:::

(sec-c04-8)=
## 4.8 Prática computacional

O caderno deste capítulo (`pratica.ipynb`) testa a lógica dos programas **sem abrir janelas**: como as funções de evento só leem alguns atributos do evento, dá para chamá-las com um "evento de mentira" criado no próprio caderno. As células que abrem janelas estão marcadas para você rodar no seu computador. As tarefas:

1. **Eventos falsos:** criar objetos com os atributos `x`, `y`, `num`, `char` e `keysym` e passá-los a funções de evento.
2. **Cliques:** escrever `descrever_clique(evento)`, que devolve o texto do rótulo de `cliques.py`, e testá-la.
3. **Teclado:** classificar teclas em letra, algarismo, seta ou outra, a partir de `char` e `keysym`.
4. **Setas:** testar `mover`, inclusive nas bordas e nos cantos, e simular uma sequência de teclas.
5. **Caixas de alerta:** escrever a função que interpreta a resposta de `askquestion` e abrir as janelas do capítulo.

:::{note} Trabalhando com um assistente de programação
Peça a um assistente uma extensão de `setas.py` (por exemplo, uma segunda bola movida com W, A, S, D, ou uma moeda que muda de lugar quando a bola a toca), mas **escreva os testes da lógica antes**: `mover(150, 100, "Right")` deve dar `(170, 100)`; nenhuma sequência de teclas pode levar o centro para fora de `[RAIO, LARGURA - RAIO]`; teclas desconhecidas não mudam a posição. Erros típicos dos assistentes neste assunto: funções de `bind` sem o parâmetro `evento`; comparar `evento.char` com `"Up"` (as setas não têm caractere; o nome está em `keysym`); esquecer que `y` cresce para baixo e inverter as setas para cima e para baixo; tratar a resposta de `askquestion` com `if resposta:`; e escrever `import tkinter` esperando que `tkinter.messagebox` exista. Rode os seus testes no código recebido antes de aceitá-lo.
:::

## Resumo do capítulo

1. `widget.bind(sequencia, funcao)` liga um evento a uma função. As sequências mais comuns são `<Button-1>` (e 2, 3), `<B1-Motion>`, `<Motion>`, `<Key>`, `<Return>` e as setas.
2. A função de `bind` recebe um argumento, o objeto evento; sem esse parâmetro, cada evento produz `TypeError ... takes 0 positional arguments but 1 was given` no terminal. Para reaproveitar uma função de `command`, use `lambda evento: funcao()`.
3. O evento traz a posição (`x`, `y`, a partir do canto superior esquerdo, com `y` para baixo), o botão (`num`), o caractere (`char`) e o nome da tecla (`keysym`).
4. Eventos ligados à janela também valem para os *widgets* dentro dela; as teclas vão para o *widget* com o foco.
5. Desenhar com o mouse é ligar pontos consecutivos de `<B1-Motion>`; mover uma figura é recalcular a posição (numa função testável) e chamar `coords`.
6. As caixas de `messagebox` (`showinfo`, `askquestion`, `askyesno`, ...) são modais. `askquestion` devolve o texto `"yes"` ou `"no"`; `askyesno` e `askokcancel` devolvem booleanos.
7. `janela.protocol("WM_DELETE_WINDOW", funcao)` troca o comportamento do "X" da janela, por exemplo para pedir confirmação.

## Glossário

**Atributo:** valor guardado dentro de um objeto e lido com ponto, como `evento.x`. **`bind`:** método que liga um evento de um *widget* a uma função. **Caixa de alerta:** pequena janela com mensagem, ícone e botões, criada com `messagebox`. **`char`:** atributo do evento de teclado com o caractere digitado. **Coordenadas da janela:** pixels a partir do canto superior esquerdo, com `y` crescendo para baixo. **Evento:** algo que acontece na interface e que o Tkinter entrega às funções ligadas a ele. **Foco:** o *widget* que recebe os eventos do teclado. **`keysym`:** atributo do evento de teclado com o nome da tecla. **Modal:** diz-se da caixa que bloqueia o programa até ser respondida. **Objeto evento:** argumento passado à função de `bind`, com os detalhes do evento. **`protocol`:** método da janela que trata pedidos do sistema, como o fechamento (`"WM_DELETE_WINDOW"`). **Sequência de evento:** texto como `<Button-1>` que identifica o tipo de evento.

## Exercícios

**Conceituais**

1. Qual a diferença entre ligar uma função a um botão com `command` e com `bind("<Button-1>", ...)`? Por que as duas funções precisam de assinaturas diferentes?
2. Por que uma função ligada à janela com `bind("<Button-1>", ...)` também é chamada quando você clica sobre um rótulo dentro da janela?
3. Um evento de mouse traz `x = 0, y = 0`. Onde foi o clique? E `x = 0, y = 200` numa janela de 200 pixels de altura?
4. Que atributo do evento você usaria para saber se o usuário apertou a seta para baixo? E para saber que letra ele digitou? Por que `char` não serve para a seta?
5. O que significa dizer que uma caixa de `messagebox` é modal? O que acontece com as linhas depois de `messagebox.showinfo(...)` enquanto a caixa está aberta?
6. Por que `if messagebox.askquestion(...):` é um erro, mas `if messagebox.askyesno(...):` não é?

**Leia o código**

7. Sem rodar, diga o que acontece ao clicar na janela e ao apertar Enter:

   ```python
   janela.bind("<Button-3>", lambda evento: print("direito", evento.x))
   janela.bind("<Return>", lambda evento: print("enter"))
   ```

8. Ache o erro: o programa abre, mas nada acontece ao apertar as setas, e o terminal fica cheio de mensagens.

   ```python
   def seta():
       print("seta!")
   janela.bind("<Up>", seta)
   ```

9. Sem rodar, diga o que `mover(10, 10, "Left")` e `mover(10, 10, "Up")` devolvem com os valores de `setas.py`.
10. Ache o erro: o rótulo "Até logo!" aparece mesmo quando o usuário responde "Não".

    ```python
    if messagebox.askquestion("Sair", "Quer sair?"):
        tk.Label(janela, text="Até logo!").pack()
    ```

**Computacionais (no caderno do capítulo)**

11. Modifique `cliques.py` para que um **clique duplo** (`<Double-Button-1>`) apague todos os rótulos criados. (Dica: guarde os rótulos numa lista e chame `destroy()` em cada um.)
12. No quadro de desenho, faça a cor do traço mudar com as teclas `r`, `g` e `b` (vermelho, verde e azul). Escreva antes uma função testável `cor_da_tecla(char, cor_atual)`.
13. Acrescente a `setas.py` uma "moeda" (um círculo menor) num lugar sorteado; quando a bola encostar nela, a moeda muda de lugar e um contador de pontos aumenta. Escreva antes a função `encostou(x1, y1, r1, x2, y2, r2)` e os testes dela (dois círculos se tocam quando a distância entre os centros é menor ou igual à soma dos raios).
14. No jogo de adivinhar do Capítulo 3, faça a tecla Enter verificar o palpite e, quando o jogo acabar, mostre o resultado numa caixa `showinfo` (ganhou) ou `showwarning` (perdeu). Depois, use `askyesno` para perguntar "Jogar de novo?".

## Leituras recomendadas

* @tkinterdocs: a documentação oficial do Tkinter, com a seção sobre ligações e eventos (*bindings and events*) e os atributos do objeto evento.
* @tkmessageboxdocs: a página oficial do módulo `tkinter.messagebox`, com todas as funções e opções das caixas.
* @tkbind: o manual do comando `bind` do Tk, a referência completa das sequências de eventos (em inglês, escrito para a linguagem Tcl, mas as sequências são as mesmas no Python).
* @matthes2023, caps. 12 a 14: um jogo completo em que o programa reage ao teclado e ao mouse, com a biblioteca Pygame; as ideias (laço de eventos, posição, colisão) são as deste capítulo.

## Fontes dos dados e das figuras

O capítulo não usa dados externos. Todas as figuras são capturas reais das janelas dos programas da pasta `programas/`, feitas com `ferramentas/captura_tk.py` no Linux (Tk 8.6), numa tela virtual (Xvfb), com a barra de título desenhada pelo script de captura e o sistema em português; no seu computador, as bordas, a barra de título e o idioma dos botões das caixas podem ser diferentes. Para as figuras, os cliques, os arrastos e as teclas foram produzidos com o método `event_generate` do Tkinter, que entrega ao programa eventos iguais aos do mouse e do teclado, e as caixas de alerta foram fotografadas abertas e respondidas por código; os detalhes estão em `gerar_figuras.py`, que regenera todas as figuras (o comando está no cabeçalho do arquivo). A Tabela [%s](#tab-c04-3) e as saídas mostradas no texto foram obtidas da mesma forma, gerando os eventos por código e imprimindo os atributos recebidos pelas funções.
