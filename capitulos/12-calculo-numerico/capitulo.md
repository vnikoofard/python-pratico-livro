---
title: "12. Cálculo numérico: integração, equações diferenciais e caos"
numbering:
  enumerator: "12.%s"
---

No Capítulo 7, o SymPy calculou integrais e resolveu equações diferenciais com fórmulas exatas. Mas a maior parte das integrais e das equações que aparecem na engenharia e na física não tem solução em forma fechada: não existe uma fórmula para $\int_0^1 e^{-x^2}\,dx$, nem para o movimento de três corpos que se atraem. Nesses casos, o computador calcula a resposta **numericamente**: não a fórmula, mas os valores, com um erro pequeno e controlado.

Este capítulo usa o **SciPy** (*Scientific Python*), a biblioteca que reúne os algoritmos numéricos clássicos sobre os arrays do NumPy (Capítulo 11). Você vai calcular integrais definidas com `quad`, entender a ideia por trás de um integrador de equações diferenciais com o método de Euler, e resolver equações com `odeint` e com `solve_ivp`. Com essas ferramentas, vai reproduzir uma das descobertas mais famosas da ciência do século XX, o **caos** no sistema de Lorenz, e medir o **efeito borboleta**. No fim, vai pôr um satélite em órbita em torno da Terra, em duas e em três dimensões, e verificar o resultado com as leis de conservação. Para ver as soluções, conheceremos o **Plotly**, que faz gráficos interativos.

:::{important} Neste capítulo você vai aprender a:
1. fazer gráficos interativos em 2D e 3D com o Plotly;
2. calcular integrais definidas com `scipy.integrate.quad` e explicar a ideia de uma integral numérica;
3. escrever uma equação diferencial na forma $y' = f(x, y)$ e resolvê-la com o método de Euler, com `odeint` e com `solve_ivp`;
4. resolver o sistema de Lorenz e medir o crescimento exponencial da distância entre duas soluções quase iguais;
5. transformar as equações de Newton em um sistema de primeira ordem, calcular a órbita de um satélite e conferir o resultado com a conservação da energia e a terceira lei de Kepler.
:::

(sec-c12-1)=
## 12.1 Gráficos interativos com o Plotly

O Matplotlib produz imagens fixas. O **Plotly** produz gráficos interativos, feitos para o navegador e para o Jupyter: você pode aproximar, mover, ler o valor de cada ponto passando o mouse por cima e, nos gráficos 3D, girar a figura. A instalação é `pip install plotly`. O módulo `plotly.graph_objects`, importado como `go`, segue sempre o mesmo roteiro: cria-se uma figura vazia e acrescentam-se gráficos a ela.

```python
# nao-rodar (abre o gráfico no navegador ou no caderno)
import numpy as np
import plotly.graph_objects as go

fig = go.Figure()                      # uma figura vazia
fig.add_bar(x=[1, 2, 3], y=[2, 1, 3])  # um gráfico de barras dentro dela
fig.show()

x = np.linspace(0, 2 * np.pi, 100)
fig1 = go.Figure()
fig1.add_scatter(x=x, y=np.sin(x), mode="lines+markers")   # ou "lines", ou "markers"
fig1.show()

t = np.linspace(0, 10 * np.pi, 200)    # hélice: uma curva em 3D dada pela equação paramétrica
fig2 = go.Figure()
fig2.add_scatter3d(x=np.cos(t), y=np.sin(t), z=t, marker_size=3)
fig2.write_html("helice.html")         # grava um arquivo que qualquer navegador abre
```

O método `add_scatter` liga os pontos com linhas (`mode="lines"`), só marca os pontos (`"markers"`) ou faz as duas coisas (`"lines+markers"`); `add_scatter3d` faz o mesmo no espaço, com três coordenadas. No Jupyter, `fig.show()` mostra o gráfico dentro do caderno; num programa rodado no terminal, abre o navegador. O `write_html` grava o gráfico interativo num arquivo HTML.

Os gráficos do Plotly ficam no caderno do capítulo. As figuras deste livro, que precisam ser imagens fixas, são feitas com o Matplotlib: a Figura [%s](#fig-c12-1) refaz os quatro gráficos acima.

:::{figure} figuras/fig01_graficos_plotly.png
:label: fig-c12-1
:width: 100%

Os gráficos da [Seção 12.1](#sec-c12-1), refeitos com o Matplotlib (ilustrativo): barras, a função seno nos três modos de `add_scatter` e uma hélice em 3D.
:::

(sec-c12-2)=
## 12.2 Integrais definidas com `quad`

A integral definida $\int_a^b f(x)\,dx$ é a área sob a curva. A ideia mais simples para calculá-la numericamente é dividir o intervalo em $n$ pedaços e trocar a curva, em cada pedaço, por um segmento de reta: a área vira uma soma de trapézios (Figura [%s](#fig-c12-2), à esquerda). O NumPy faz essa soma com `np.trapezoid(y, x)`; com 4 trapézios, a área sob $\sin x$ de 0 a $\pi$, que vale exatamente 2, sai 1,896. O erro dessa **regra do trapézio** cai como $1/n^2$: dobrar o número de trapézios divide o erro por 4 (Figura [%s](#fig-c12-2), à direita).

O `scipy.integrate.quad` faz muito melhor: escolhe sozinho onde pôr os pontos, usando mais pontos onde a função varia mais, e devolve dois números, o valor da integral e uma **estimativa do erro**:

```python
import numpy as np
from scipy.integrate import quad

print(quad(np.sin, 0, np.pi))
print(quad(lambda x: x**2, 0, 1))
print(quad(lambda x: np.exp(-x**2), -np.inf, np.inf), np.sqrt(np.pi))
print(quad(lambda x: np.exp(-x**2), 0, 1))
```

```text
(2.0, 2.220446049250313e-14)
(0.33333333333333337, 3.700743415417189e-15)
(1.7724538509055159, 1.4202636780944923e-08) 1.7724538509055159
(0.7468241328124271, 8.291413475940725e-15)
```

As três primeiras têm resposta conhecida, e `quad` acerta todas até a penúltima casa decimal: $\int_0^\pi \sin x\,dx = 2$, $\int_0^1 x^2\,dx = 1/3$ e $\int_{-\infty}^{\infty} e^{-x^2}\,dx = \sqrt\pi$ (os limites infinitos são `np.inf`). A última, $\int_0^1 e^{-x^2}\,dx \approx 0{,}746824$, não tem fórmula com funções elementares: o SymPy a escreveria com a função especial `erf`, mas para o `quad` ela é tão fácil quanto as outras. Se a função tiver parâmetros, eles vão no argumento `args`: `quad(lambda x, a: x**a, 0, 1, args=(3,))` devolve `(0.25, ...)`.

:::{figure} figuras/fig02_integracao.png
:label: fig-c12-2
:width: 95%

À esquerda, a área sob $\sin x$ de 0 a $\pi$ aproximada por 4 trapézios: a soma dá 1,896 em vez de 2. À direita, o erro da regra do trapézio cai como $1/n^2$; o `quad` chega a um erro estimado de $2 \times 10^{-14}$ com 21 avaliações da função.
:::

(sec-c12-3)=
## 12.3 Equações diferenciais: a ideia e o `odeint`

(sec-c12-3-1)=
### 12.3.1 O método de Euler

Os integradores numéricos de equações diferenciais pedem a equação na forma

$$y'(x) = f\big(x, y(x)\big), \qquad y(x_0) = y_0, \label{eq-c12-forma}$$

isto é, a derivada isolada à esquerda e, à direita, uma função que o computador sabe calcular. A ideia mais simples para resolvê-la é a do **método de Euler**: se no ponto $x_i$ conhecemos $y_i$, a equação nos dá a inclinação da curva ali, $f(x_i, y_i)$; andando um passo $h$ em linha reta com essa inclinação,

$$y_{i+1} = y_i + h\, f(x_i, y_i).$$

Repetindo, constrói-se a solução passo a passo:

```python
def euler(f, y0, x):
    y = np.zeros(len(x))
    y[0] = y0
    for i in range(len(x) - 1):
        y[i + 1] = y[i] + (x[i + 1] - x[i]) * f(y[i], x[i])
    return y

for h in [0.5, 0.1, 0.01]:
    x = np.arange(0, 2 + h / 2, h)
    print(h, euler(lambda y, x: y, 1, x)[-1], np.exp(2))
```

```text
0.5 5.0625 7.38905609893065
0.1 6.727499949325602 7.38905609893065
0.01 7.316017851829936 7.38905609893065
```

Para $y' = y$, $y(0) = 1$, a solução exata é $e^x$, e $y(2) = 7{,}389$. Com $h = 0{,}5$ o método de Euler dá 5,06; com $h = 0{,}1$, 6,73; com $h = 0{,}01$, 7,32 (Figura [%s](#fig-c12-3), à esquerda). O erro cai na proporção do passo, devagar demais para uso prático. Os integradores profissionais usam a mesma ideia de andar passo a passo, mas estimam a inclinação combinando vários pontos dentro do passo (os métodos de **Runge-Kutta**) e ajustam o tamanho do passo sozinhos para manter o erro abaixo de uma tolerância.

(sec-c12-3-2)=
### 12.3.2 O `odeint`

A função `scipy.integrate.odeint` é um desses integradores. Ela recebe a função $f$, a condição inicial e os pontos $x$ onde queremos a solução. Atenção à ordem dos argumentos de $f$: no `odeint`, primeiro vem $y$, depois $x$. Vamos resolver $y' = x + y^2$, que tem pouca chance de ser resolvida à mão, com $y(0) = 0$, para a direita (de 0 a 1,9) e para a esquerda (de 0 a −5):

```python
from scipy.integrate import odeint

def f(y, x):
    return x + y**2

xp = np.linspace(0, 1.9, 100)      # 100 pontos de 0 a 1,9
xm = np.linspace(0, -5, 100)       # 100 pontos de 0 a -5
yp = odeint(f, 0, xp)
ym = odeint(f, 0, xm)
print(yp.shape, yp[-1], ym[-1])
yp, ym = yp.reshape(-1), ym.reshape(-1)
```

```text
(100, 1) [11.52511286] [2.18278444]
```

Os dois intervalos começam em 0, porque a condição inicial é dada em $x = 0$. O resultado tem forma (100, 1): uma coluna por incógnita (aqui, só $y$). O `reshape(-1)` o transforma num vetor simples de 100 elementos, como pedem as funções de gráfico (o `-1` quer dizer "o tamanho que couber"). Perto de $x = 0$, a solução se comporta como $x^2/2$, e o `odeint` confirma: em $x = 0{,}1$ ele dá $0{,}0050005$, e a série de Taylor dá $x^2/2 + x^5/20 = 0{,}0050005$.

Por que parar em 1,9? Porque a solução **explode**: o termo $y^2$ faz $y$ crescer cada vez mais depressa, e $y$ vai ao infinito num ponto finito, $x \approx 1{,}986$ (o valor exato vem da solução analítica, escrita com funções de Airy). Pedir ao `odeint` pontos além disso dá lixo:

```python
print(odeint(f, 0, [0, 1, 1.9, 2.5]).ravel())
```

```text
[0.00000000e+00 5.57162113e-01 1.15251151e+01 6.62978507e+07]
```

O valor em 2,5 não significa nada. O Python mostra um aviso, `ODEintWarning: Excess work done on this call`, que diz que o integrador desistiu; um aviso não interrompe o programa, e é fácil não vê-lo. A Figura [%s](#fig-c12-3), à direita, mostra a solução nos dois intervalos.

:::{figure} figuras/fig03_euler_e_riccati.png
:label: fig-c12-3
:width: 95%

À esquerda, o método de Euler para $y' = y$ com passos 0,5 e 0,1, comparado com a solução exata $e^x$: quanto menor o passo, menor o erro. À direita, a solução de $y' = x + y^2$, $y(0) = 0$, calculada com `odeint`; ela vai ao infinito em $x \approx 1{,}986$ (linha tracejada).
:::

(sec-c12-4)=
## 12.4 A interface atual: `solve_ivp`

O `odeint` é antigo e continua funcionando, mas a interface recomendada pela documentação do SciPy é `solve_ivp` (de *initial value problem*, problema de valor inicial). As diferenças práticas são quatro:

1. a função recebe os argumentos **na ordem inversa**: `f(t, y)`, primeiro o tempo, depois o estado;
2. em vez dos pontos, passa-se o intervalo `(t0, tf)`; os pontos onde se quer a solução vão, opcionalmente, em `t_eval`;
3. o resultado é um objeto com vários campos: `sol.t` (os tempos), `sol.y` (a solução, **uma linha por incógnita**, ao contrário do `odeint`), `sol.success` e `sol.message`;
4. aceita **eventos**: funções que fazem o integrador anotar, ou parar, quando alguma coisa acontece (usaremos isso no satélite).

O método padrão é o `"RK45"`, um Runge-Kutta de quarta e quinta ordens (o de Dormand e Prince), que estima o erro de cada passo comparando as duas ordens; as tolerâncias `rtol` (relativa) e `atol` (absoluta) controlam esse erro. Um teste com resposta conhecida, $y' = -y$, $y(0) = 1$, cuja solução é $e^{-t}$:

```python
from scipy.integrate import solve_ivp

sol = solve_ivp(lambda t, y: -y, (0, 5), [1], t_eval=[0, 1, 5])
print(sol.t, sol.y, sol.success)
print(np.exp(-sol.t))
sol2 = solve_ivp(lambda x, y: x + y**2, (0, 2.5), [0])
print(sol2.success, sol2.message, sol2.t[-1])
```

```text
[0 1 5] [[1.         0.36814005 0.00675601]] True
[1.         0.36787944 0.00673795]
False Required step size is less than spacing between numbers. 1.986295934931282
```

Com as tolerâncias padrão (`rtol=1e-3`), $y(1)$ sai $0{,}36814$ contra o exato $0{,}36788$: um erro relativo de 0,07%, dentro da tolerância relativa de 0,1% que foi pedida. A segunda conta repete a equação que explode: o `solve_ivp` para sozinho em $x = 1{,}9863$, com `success=False` e uma mensagem que explica o motivo. Esse é um bom motivo para preferi-lo: em vez de devolver lixo, ele avisa no próprio resultado.

> **E o `ode`?** As notas originais usavam também a classe `scipy.integrate.ode`, que avança a solução passo a passo num laço `while` (útil para atualizar um gráfico enquanto a conta é feita). Na documentação do SciPy, ela e o `odeint` aparecem como a interface antiga (*old API*), e a própria ajuda do `odeint` recomenda o `solve_ivp` para código novo; o laço que testava, a cada passo, se o satélite tinha caído na Terra é substituído pelos eventos do `solve_ivp` ([Seção 12.7](#sec-c12-7)).

:::{warning} Erro comum
Escrever a função na ordem de um integrador e usá-la no outro. Com `def lorenz(t, estado)`, pensada para o `solve_ivp`, passada ao `odeint`:

```python
def lorenz(t, estado):
    x, y, z = estado
    return [10 * (y - x), x * (28 - z) - y, x * y - 8 / 3 * z]

odeint(lorenz, [0, 0.0001, 0], np.arange(0, 1, 0.05))
```

```text
TypeError: cannot unpack non-iterable float object
```

O `odeint` chamou `lorenz(estado, t)`, e dentro da função `estado` recebeu o tempo, um número, que não pode ser desempacotado em `x, y, z`. Quando o estado tem uma só incógnita é pior: não há erro nenhum, e a resposta sai simplesmente errada. A correção: `odeint` usa `f(y, t)`; `solve_ivp` usa `f(t, y)`. Para usar a mesma função nos dois, passe uma `lambda` que inverte a ordem: `odeint(lambda e, t: lorenz(t, e), ...)`.
:::

(sec-c12-5)=
## 12.5 O sistema de Lorenz

Em 1963, o meteorologista Edward Lorenz simplificou ao extremo um modelo de convecção atmosférica (o ar aquecido por baixo, que sobe, esfria e desce) e chegou a três equações [@lorenz1963]:

$$\dot x = \sigma\,(y - x), \qquad \dot y = x\,(\rho - z) - y, \qquad \dot z = x\,y - \beta\, z, \label{eq-c12-lorenz}$$

em que o ponto indica derivada em relação ao tempo, $x$ mede a intensidade da circulação, $y$ e $z$ as diferenças de temperatura, e $\sigma$ (o número de Prandtl), $\rho$ (proporcional ao número de Rayleigh) e $\beta$ são constantes. Com os valores de Lorenz, $\sigma = 10$, $\rho = 28$ e $\beta = 8/3$, as soluções nunca se repetem e nunca se estabilizam.

As equações ([%s](#eq-c12-lorenz)) já estão na forma ([%s](#eq-c12-forma)), só que com um vetor de três incógnitas. A função recebe o estado atual $(x, y, z)$ e devolve as três derivadas:

```python
sigma, rho, beta = 10, 28, 8 / 3

def lorenz(t, estado):
    x, y, z = estado
    return [sigma * (y - x), x * (rho - z) - y, x * y - beta * z]

t = np.arange(0, 200, 0.05)
s1 = odeint(lambda e, t: lorenz(t, e), [0, 0.0001, 0], t)   # odeint: uma coluna por variável
s2 = solve_ivp(lorenz, (0, 200), [0, 0.0001, 0], t_eval=t)  # solve_ivp: uma linha por variável
print(s1.shape, s2.y.shape)
x, y, z = s1[:, 0], s1[:, 1], s1[:, 2]
```

```text
(4000, 3) (3, 4000)
```

Para desenhar a trajetória com o Plotly, basta `go.Figure().add_scatter3d(x=x, y=y, z=z, mode="lines")`. O resultado é a figura que ficou famosa como o **atrator de Lorenz**: a solução gira em torno de um centro, salta para o outro, gira algumas voltas, salta de volta, sem nunca repetir o mesmo caminho. A forma lembra as asas de uma borboleta. A Figura [%s](#fig-c12-4) refaz a comparação das notas: três condições iniciais diferentes, três trajetórias diferentes, sempre o mesmo desenho. O **atrator** é o conjunto de estados para onde as soluções são atraídas, qualquer que seja o ponto de partida.

:::{figure} figuras/fig04_lorenz.png
:label: fig-c12-4
:width: 100%

O sistema de Lorenz ($\sigma = 10$, $\rho = 28$, $\beta = 8/3$) resolvido com `odeint` de $t = 0$ a $t = 200$ a partir de três condições iniciais: as trajetórias são diferentes, mas desenham o mesmo atrator.
:::

(sec-c12-6)=
## 12.6 O efeito borboleta

As condições iniciais da Figura [%s](#fig-c12-4) são bem diferentes entre si. O que Lorenz descobriu, por acidente, foi mais surpreendente: ao repetir uma simulação digitando a condição inicial com três casas decimais em vez de seis, a nova solução acompanhou a antiga por um tempo e depois seguiu um caminho completamente diferente. Pequenas diferenças no início crescem até deixar de ser pequenas. Esse fenômeno, a **dependência sensível às condições iniciais**, é a marca do **caos**, e ganhou o nome de **efeito borboleta**: o bater de asas de uma borboleta no Brasil poderia, em princípio, mudar o tempo semanas depois do outro lado do mundo.

Vamos medi-lo. Partimos de um ponto $\mathbf{p}_0$ que já está sobre o atrator (o estado em $t = 20$ de uma solução que começou em $(1, 1, 1)$) e de um segundo ponto, afastado só $10^{-8}$ na coordenada $x$. Para que o erro do próprio integrador não atrapalhe, usamos tolerâncias muito apertadas:

```python
TOL = dict(rtol=1e-10, atol=1e-12)
p0 = solve_ivp(lorenz, (0, 20), [1, 1, 1], **TOL).y[:, -1]
tt = np.linspace(0, 40, 4001)
a = solve_ivp(lorenz, (0, 40), p0, t_eval=tt, **TOL)
b = solve_ivp(lorenz, (0, 40), p0 + np.array([1e-8, 0, 0]), t_eval=tt, **TOL)
d = np.linalg.norm(a.y - b.y, axis=0)          # distância entre as soluções em cada instante
janela = tt <= 15
lam = np.polyfit(tt[janela], np.log(d[janela]), 1)[0]
print(f"ln d cresce {lam:.3f} por unidade de tempo; d passa de 1 em t = {tt[np.argmax(d > 1)]:.2f}")
```

```text
ln d cresce 0.919 por unidade de tempo; d passa de 1 em t = 18.16
```

O `np.linalg.norm(..., axis=0)` calcula, para cada instante (cada coluna), o comprimento do vetor diferença; o `np.polyfit(t, ln d, 1)` ajusta uma reta a $\ln d$ e devolve a inclinação e o intercepto; o `np.argmax(d > 1)` acha o primeiro índice em que a condição é verdadeira. A Figura [%s](#fig-c12-5) mostra o resultado: as duas soluções são indistinguíveis até $t \approx 18$ e, depois, não têm mais nada a ver uma com a outra. À direita, em escala logarítmica, a distância cresce em linha reta, isto é, **exponencialmente**,

$$d(t) \approx d_0\, e^{\lambda t}, \qquad \lambda \approx 0{,}92,$$

até ficar do tamanho do próprio atrator e parar de crescer. A taxa $\lambda$ é o **expoente de Lyapunov**, e o valor medido está perto do conhecido para o sistema de Lorenz, $\lambda \approx 0{,}9$ [@strogatz2015].

:::{figure} figuras/fig05_efeito_borboleta.png
:label: fig-c12-5
:width: 100%

O efeito borboleta. À esquerda, a coordenada $x(t)$ de duas soluções que começam a $10^{-8}$ de distância: elas se separam por volta de $t = 18$. À direita, a distância entre as soluções em escala logarítmica: cresce como $e^{0{,}92\,t}$ até ficar do tamanho do atrator.
:::

A consequência é dura. Cada fator de 10 de precisão a mais na condição inicial compra só $\ln 10/\lambda \approx 2{,}5$ unidades de tempo a mais de previsão. Para prever o dobro do tempo, seria preciso conhecer o estado inicial com o **quadrado** da precisão. É por isso que a previsão do tempo para mais de uns dez dias é impossível, por melhores que sejam os computadores.

O mesmo vale para o erro numérico, que age como uma pequena perturbação a cada passo. As duas soluções do bloco da [Seção 12.5](#sec-c12-5), `s1` (`odeint`) e `s2` (`solve_ivp`), resolvem o mesmo problema com a mesma condição inicial, mas, com as tolerâncias padrão, a distância entre elas passa de 1 já em $t \approx 14$. Nenhuma das duas está "certa" depois disso.

:::{tip} Ideia-chave
Num sistema caótico, uma trajetória calculada é confiável só por um tempo limitado, que cresce com o logaritmo da precisão. O que continua confiável é a **forma** do atrator e as suas propriedades estatísticas: todas as soluções desenham a mesma borboleta.
:::

(sec-c12-7)=
## 12.7 A órbita de um satélite

(sec-c12-7-1)=
### 12.7.1 Das leis de Newton a um sistema de primeira ordem

Um satélite de massa $m$ na posição $\mathbf{r} = (x, y, z)$, atraído por um planeta de massa $M$ parado na origem, sofre a força da gravitação de Newton, $\mathbf{F} = -\dfrac{G M m}{r^3}\,\mathbf{r}$, em que $r = |\mathbf{r}| = \sqrt{x^2 + y^2 + z^2}$ e $G$ é a constante da gravitação. Com a segunda lei, $\mathbf{F} = m\,\ddot{\mathbf{r}}$, a massa do satélite se cancela:

$$\ddot x = -\frac{GM}{r^3}\,x, \qquad \ddot y = -\frac{GM}{r^3}\,y, \qquad \ddot z = -\frac{GM}{r^3}\,z. \label{eq-c12-newton}$$

São equações de **segunda ordem**, e os integradores pedem a forma ([%s](#eq-c12-forma)), de primeira ordem. O truque é tratar as velocidades como incógnitas também: com $v_x = \dot x$ (e o mesmo para $y$ e $z$), cada equação de segunda ordem vira duas de primeira, $\dot x = v_x$ e $\dot v_x = -GM x / r^3$. O estado do satélite passa a ser o vetor de posição e velocidade, e a função do integrador devolve as suas derivadas. Em 2D ($z = 0$), o estado é $(x, y, v_x, v_y)$. Usamos as unidades das notas, $G = 1$, $M = 600$ e um planeta de raio 5 (a "Terra").

(sec-c12-7-2)=
### 12.7.2 A órbita em duas dimensões

```python
G, M, R_TERRA = 1, 600, 5

def satelite(t, w):
    x, y, vx, vy = w
    r3 = (x**2 + y**2) ** 1.5
    return [vx, vy, -G * M * x / r3, -G * M * y / r3]

def colisao(t, w):                       # zero quando o satélite toca a Terra
    return np.hypot(w[0], w[1]) - R_TERRA
colisao.terminal = True                  # ao acontecer, para a integração

def volta(t, w):                         # zero quando o satélite cruza o eixo y
    return w[0]
volta.direction = 1                      # só quando x passa de negativo a positivo

w0 = [0, 10, -10, -2]                    # começa em (0, 10) com velocidade (-10, -2)
sol = solve_ivp(satelite, (0, 130), w0, events=[colisao, volta], rtol=1e-9, atol=1e-9)
print(sol.message)
print(sol.t_events[1], np.diff(sol.t_events[1]))
```

```text
The solver successfully reached the end of the integration interval.
[13.25903847 72.1639012 ] [58.90486273]
```

Os **eventos** substituem o laço das notas, que a cada passo media a distância à Terra e à posição inicial. Um evento é uma função do tempo e do estado que se anula quando algo acontece; o `solve_ivp` procura as mudanças de sinal e anota o instante em `sol.t_events`. O atributo `terminal = True` faz o integrador parar (o satélite caiu), e `direction = 1` só conta as passagens de negativo para positivo. Aqui o satélite não caiu, e cruzou o eixo $y$ no mesmo sentido duas vezes, com 58,905 unidades de tempo de intervalo: esse é o **período** da órbita. Com a velocidade inicial $(-3, 0)$, em vez de $(-10, -2)$, o evento `colisao` interrompe a integração em $t = 1{,}2856$ (Figura [%s](#fig-c12-6), à esquerda).

Como conferir uma resposta que não conhecemos? Com as leis de conservação. A **energia** por unidade de massa, $E = \tfrac12 (v_x^2 + v_y^2) - GM/r$, e o **momento angular**, $L = x\,v_y - y\,v_x$, não podem mudar durante o movimento; e a terceira lei de **Kepler** diz que o período de uma órbita elíptica é $T = 2\pi\sqrt{a^3/GM}$, em que o semieixo maior vale $a = -GM/(2E)$:

```python
x, y, vx, vy = sol.y
E = 0.5 * (vx**2 + vy**2) - G * M / np.hypot(x, y)
L = x * vy - y * vx
a = -G * M / (2 * E[0])
print(E[0], E.min(), E.max())
print(L.min(), L.max())
print("Kepler:", 2 * np.pi * np.sqrt(a**3 / (G * M)))
```

```text
-8.0 -8.0 -7.999999903063986
99.99999999939108 100.00000018539392
Kepler: 58.90486225480862
```

A energia ficou em −8 e o momento angular em 100 até a sétima casa decimal, e o período medido pelos eventos coincide com o de Kepler em oito algarismos. Esses três testes não dependem de saber a trajetória, e são os que você deve escrever para qualquer simulação de órbita.

:::{figure} figuras/fig06_satelite_2d.png
:label: fig-c12-6
:width: 100%

À esquerda, duas órbitas que começam no mesmo ponto: com velocidade $(-10, -2)$ o satélite descreve uma elipse; com $(-3, 0)$, cai na Terra. À direita, a energia ao longo de dez voltas: com as tolerâncias padrão do `solve_ivp` ela cai a cada passagem perto da Terra (de −8 para −9,83 no fim); com `rtol = atol = 1e-9` fica constante.
:::

O painel da direita da Figura [%s](#fig-c12-6) mostra por que as tolerâncias importam. Com as tolerâncias padrão, o erro de cada passagem pelo ponto mais próximo da Terra, onde a velocidade é maior, rouba um pouco de energia, e a órbita vai encolhendo: depois de dez voltas, a energia caiu de −8 para −9,83, uma órbita bem diferente. O integrador não deu nenhum aviso. Só o teste de conservação revela o problema.

(sec-c12-7-3)=
### 12.7.3 A órbita em três dimensões

Em 3D o estado tem seis componentes, $(x, y, z, v_x, v_y, v_z)$, e a função ganha a terceira coordenada:

```python
def satelite_3d(t, w):
    x, y, z, vx, vy, vz = w
    r3 = (x**2 + y**2 + z**2) ** 1.5
    return [vx, vy, vz, -G * M * x / r3, -G * M * y / r3, -G * M * z / r3]

s3 = solve_ivp(satelite_3d, (0, 200), [0, 10, 0, -10, -2, 2], rtol=1e-9, atol=1e-9)
r, v = s3.y[:3], s3.y[3:]
L = np.cross(r.T, v.T)                  # momento angular r × v em cada instante
print(L[0], L[-1].round(5))
print(np.abs(r.T @ L[0]).max() < 1e-9)
```

```text
[ 20.  -0. 100.] [ 20.   0. 100.]
True
```

Numa força central, o **vetor** momento angular $\mathbf{L} = \mathbf{r} \times \mathbf{v}$ é constante, e a posição é sempre perpendicular a ele ($\mathbf{r} \cdot \mathbf{L} = 0$): a órbita fica num plano, mesmo em três dimensões. O integrador confirma as duas coisas. O plano é inclinado em relação ao plano $xy$ porque a velocidade inicial tem componente $v_z = 2$ (Figura [%s](#fig-c12-7)). O programa `programas/orbita_satelite.py` faz esse cálculo para qualquer velocidade inicial e grava um gráfico 3D interativo do Plotly, que você pode girar no navegador.

:::{figure} figuras/fig07_satelite_3d.png
:label: fig-c12-7
:width: 60%

A órbita em 3D com velocidade inicial $(-10, -2, 2)$, com os três eixos na mesma escala: uma elipse num plano levemente inclinado em relação ao plano $xy$, com período de Kepler 90,69.
:::

(sec-c12-8)=
## 12.8 Prática computacional

O caderno `pratica.ipynb` reproduz as contas do texto, com testes `assert` de resposta conhecida, em cinco partes: (1) os gráficos do Plotly, incluindo o atrator de Lorenz para girar com o mouse; (2) integrais com `quad` e com a regra do trapézio, conferidas contra valores exatos; (3) o método de Euler, o `odeint` e o `solve_ivp`, testados com $y' = -y$ e com a série de Taylor de $y' = x + y^2$; (4) o sistema de Lorenz e a medida do expoente de Lyapunov; (5) a órbita do satélite em 2D e 3D, com os testes de energia, momento angular e período de Kepler.

:::{note} Trabalhando com um assistente de programação
Peça ao assistente, por exemplo, a simulação de um planeta com duas luas (Exercício 11), mas **escreva antes os testes**: (i) com as luas muito leves, cada uma deve seguir a órbita de Kepler, com o período previsto; (ii) a energia total e o momento angular total do sistema não podem variar mais que uma tolerância combinada; (iii) com o tempo invertido, a simulação deve voltar ao ponto inicial. Os erros mais comuns dos assistentes neste tema: trocar a ordem dos argumentos (`f(y, t)` contra `f(t, y)`); confundir a forma do resultado (colunas no `odeint`, linhas no `solve_ivp`); usar as tolerâncias padrão numa órbita longa e não perceber a energia escapando; esquecer a força entre as luas, ou somá-la com o sinal trocado; e, em sistemas caóticos, apresentar uma trajetória longa como se fosse uma previsão.
:::

## Resumo do capítulo

1. O Plotly faz gráficos interativos: cria-se `go.Figure()` e acrescentam-se gráficos com `add_bar`, `add_scatter` e `add_scatter3d`; `show()` mostra e `write_html` grava.
2. `quad(f, a, b)` calcula uma integral definida, também com limites infinitos, e devolve o valor e uma estimativa do erro. A regra do trapézio tem erro proporcional a $1/n^2$.
3. Os integradores pedem a equação na forma $y' = f(x, y)$. O método de Euler anda em linha reta com a inclinação dada pela equação; os métodos de Runge-Kutta, com passo adaptativo, fazem o mesmo com muito mais precisão.
4. `odeint(f, y0, x)` usa `f(y, x)` e devolve uma coluna por incógnita; `solve_ivp(f, (t0, tf), y0)` usa `f(t, y)`, devolve uma linha por incógnita, informa o sucesso, aceita eventos e tolerâncias (`rtol`, `atol`). Uma solução que explode dá lixo no `odeint` e uma mensagem clara no `solve_ivp`.
5. No sistema de Lorenz, soluções que começam a $10^{-8}$ de distância se separam como $e^{\lambda t}$, com $\lambda \approx 0{,}92$: é o efeito borboleta. Trajetórias longas não são previsíveis; o atrator é.
6. Uma equação de segunda ordem vira duas de primeira tratando a velocidade como incógnita. Na órbita do satélite, a energia, o momento angular e o período de Kepler conferem a simulação; as tolerâncias padrão deixam a energia escapar.

## Glossário

**Atrator:** conjunto de estados para onde as soluções de um sistema convergem. **Caos:** comportamento determinístico, mas imprevisível a longo prazo, por causa da dependência sensível às condições iniciais. **Condição inicial:** o valor da solução no instante em que a integração começa. **Efeito borboleta:** o nome popular da dependência sensível às condições iniciais. **Evento:** no `solve_ivp`, uma função que se anula quando algo acontece, para anotar o instante ou parar a integração. **Expoente de Lyapunov:** taxa de crescimento exponencial da distância entre soluções vizinhas. **Integrador:** função que resolve numericamente uma equação diferencial. **Método de Euler:** o integrador mais simples, $y_{i+1} = y_i + h f(x_i, y_i)$. **Passo adaptativo:** ajuste automático do tamanho do passo para manter o erro abaixo da tolerância. **Problema de valor inicial:** equação diferencial com a condição inicial dada. **Regra do trapézio:** aproximação de uma integral pela soma das áreas de trapézios. **Runge-Kutta:** família de integradores que combinam várias inclinações dentro de cada passo. **Tolerância:** o erro máximo que o integrador procura respeitar (`rtol`, relativa; `atol`, absoluta).

## Exercícios

**Conceituais**

1. A regra do trapézio tem erro proporcional a $1/n^2$. Se 10 trapézios dão um erro de $10^{-3}$, quantos são necessários para um erro de $10^{-7}$?
2. Aplique à mão dois passos do método de Euler com $h = 0{,}1$ a $y' = x + y^2$, $y(0) = 0$. Compare com $x^2/2$.
3. Reescreva a equação do oscilador harmônico, $\ddot x = -\omega^2 x$, como um sistema de primeira ordem, e escreva a função `f(t, w)` para o `solve_ivp`.
4. O expoente de Lyapunov do sistema de Lorenz é cerca de 0,9. Se a condição inicial é conhecida com erro $10^{-6}$ e a previsão deixa de valer quando o erro chega a 1, por quanto tempo se pode prever? E com erro $10^{-12}$?

**Leia o código**

5. O código abaixo devia integrar $y' = -2y$, $y(0) = 1$, mas o resultado em $t = 1$ não é $e^{-2} \approx 0{,}135$. Por quê? (Dica: compare com a ordem dos argumentos.)
   ```python
   sol = odeint(lambda t, y: -2 * y, 1, [0, 1])
   ```
6. Sem rodar, diga a forma de `sol.y` e de `res`:
   ```python
   sol = solve_ivp(satelite, (0, 10), [0, 10, -10, -2], t_eval=np.linspace(0, 10, 50))
   res = odeint(lambda w, t: satelite(t, w), [0, 10, -10, -2], np.linspace(0, 10, 50))
   ```
7. Um colega mediu o período do satélite com o evento `volta` sem o `direction = 1` e achou eventos em $t$ = 0; 13,26; 58,90; 72,16 e 117,81, com intervalos alternados de 13,26 e 45,65. Explique os intervalos e o evento em $t = 0$, e diga como obter o período a partir dessa lista.

**Computacionais (no caderno do capítulo)**

8. Calcule $\int_0^1 \frac{4}{1 + x^2}\,dx$ com `quad` e com a regra do trapézio para $n$ = 10, 100 e 1000. Qual o valor exato? Os erros caem como $1/n^2$?
9. Resolva a órbita 2D com `odeint` (exercício das notas). Escreva a função na ordem certa, compare com o `solve_ivp` e use os testes de energia e de período.
10. No sistema de Lorenz, troque $\rho = 28$ por $\rho = 10$ e refaça a Figura [%s](#fig-c12-4) e a medida da Figura [%s](#fig-c12-5). O que acontece com as trajetórias e com a distância entre as soluções? O sistema ainda é caótico?
11. (Das notas.) Simule um planeta com duas luas: cada lua sofre a força do planeta e a da outra lua. Comece com as luas em órbitas circulares de raios 15 e 25 (velocidades $\sqrt{GM/r}$) e massas pequenas; aumente as massas das luas e observe as órbitas deixarem de ser elipses.
12. Use o programa `orbita_satelite.py` para achar, por tentativa, a menor velocidade horizontal (em $-x$, a partir de $(0, 10, 0)$) com que o satélite não cai na Terra. Compare com a velocidade de órbita circular, $\sqrt{GM/r}$, e com a velocidade de escape, $\sqrt{2GM/r}$.

## Leituras recomendadas

* @virtanen2020: o artigo que descreve o SciPy, com a organização dos seus módulos e dos algoritmos de integração.
* @lorenz1963: o artigo original de Lorenz; as primeiras seções são acessíveis e mostram como ele chegou às equações.
* @strogatz2015, cap. 9: o sistema de Lorenz, o atrator e o expoente de Lyapunov, numa linguagem para estudantes de engenharia e ciências.
* @press2007, caps. 4 e 17: integração numérica e métodos de Runge-Kutta com passo adaptativo, explicados por dentro.
* @newman2013, caps. 5 e 8: integrais e equações diferenciais em Python, com exemplos de física, incluindo órbitas.

## Fontes dos dados e das figuras

Não há dados externos neste capítulo: todas as figuras foram calculadas a partir das fórmulas e das equações diferenciais do texto, com o NumPy e o SciPy, e desenhadas com o Matplotlib. As Figuras 12.1 a 12.3 são ilustrativas. Os valores de referência (as integrais exatas, a solução $e^x$, a série de Taylor, o período de Kepler e a conservação da energia e do momento angular) vêm da teoria; o ponto em que a solução de $y' = x + y^2$ explode, $x \approx 1{,}98635$, foi calculado a partir da solução exata com funções de Airy (`scipy.special.airy`). Todas as figuras podem ser regeneradas com `python gerar_figuras.py`.
