---
title: "7. Cálculo diferencial e integral com SymPy"
numbering:
  enumerator: "7.%s"
---

Até aqui, toda variável dos nossos programas guardava um valor: um número, um texto, uma lista. Quando escrevemos `y = x**2 + 1`, o Python precisa saber quanto vale `x` naquele momento; se não souber, para com um `NameError`. Na matemática das disciplinas de cálculo, porém, a maior parte do trabalho é feita com letras que **não** têm valor: derivamos $x^2+1$ em relação a $x$, integramos $e^{-x}$ de zero a infinito, resolvemos $x^2 = 1$ para $x$. Esse tipo de conta, feito com símbolos e não com números, chama-se **cálculo simbólico**, e é o que a biblioteca **SymPy** acrescenta ao Python.

Neste capítulo você vai usar o SymPy como um caderno de cálculo que não erra a conta: definir símbolos e expressões, substituir valores, desenhar gráficos em duas e três dimensões, simplificar expressões, derivar, integrar, calcular limites, resolver equações e sistemas, montar séries de Taylor e resolver equações diferenciais ordinárias. As funções (Capítulo 3) e os laços (Capítulos 2 e 6) voltam aqui: a série de Taylor será uma função escrita por você, e o capítulo termina com um programa de janela, no estilo do conversor do Capítulo 5, que integra a função digitada pelo usuário.

O SymPy dá respostas **exatas** ($\sqrt 2$, e não 1,4142...), e isso tem um preço: muitas integrais e equações não têm fórmula fechada. Para elas, o caminho é o cálculo **numérico**, assunto do Capítulo 12.

:::{important} Neste capítulo você vai aprender a:
1. criar símbolos e expressões com o SymPy, substituir valores e obter o valor numérico com a precisão que quiser;
2. desenhar gráficos de funções de uma e de duas variáveis com `plot` e `plot3d`;
3. simplificar, fatorar, expandir e decompor expressões, e entender por que algumas simplificações exigem hipóteses sobre os símbolos;
4. calcular derivadas, integrais, limites e séries de Taylor, e resolver equações, sistemas e equações diferenciais ordinárias;
5. ler uma expressão digitada como texto e mostrar o resultado como fórmula numa janela do Tkinter.
:::

(sec-c07-1)=
## 7.1 Símbolos e expressões

O SymPy já vem no ambiente do livro; em outro ambiente, instale-o com `pip install sympy`. A convenção é importá-lo com o apelido `sp`:

```python
import sympy as sp

x, y, z = sp.symbols("x y z")
f = (x**2 + 1) / (x - 1) + sp.sin(y) + sp.log(z)
print(f)
print(type(x), type(f))
```

```text
log(z) + sin(y) + (x**2 + 1)/(x - 1)
<class 'sympy.core.symbol.Symbol'> <class 'sympy.core.add.Add'>
```

A função `sp.symbols` recebe um texto com os nomes separados por espaço e devolve um **símbolo** para cada nome. Um símbolo representa uma incógnita: ele não tem valor. Combinando símbolos com `+`, `*`, `**` e com as funções do SymPy (`sp.sin`, `sp.log`, `sp.exp`, `sp.sqrt`...), obtemos uma **expressão**, que também é um objeto (aqui, do tipo `Add`, uma soma). O SymPy reordenou os termos: ele guarda as expressões numa forma padrão, e não exatamente como você as digitou.

O `print` mostra a forma de texto, que é a dos blocos de saída deste livro. No Jupyter, escrever só `f` na **última linha** da célula mostra a expressão como fórmula, com frações e expoentes de verdade (em versões antigas era preciso chamar antes `sp.init_printing()`); no terminal, `sp.pprint(f)` desenha a fórmula com caracteres.

Também podemos criar uma **função sem expressão**, "uma função qualquer $F$", que será essencial para as equações diferenciais da [Seção 7.8](#sec-c07-8): `F = sp.Function("F")`. Então `F(x)` é "$F$ aplicada a $x$", e `F(x).diff(x)` fica indicada como `Derivative(F(x), x)`, porque o SymPy não sabe nada sobre $F$.

(sec-c07-2)=
## 7.2 Substituição e valor numérico

Para calcular uma expressão num ponto, **substituímos** o símbolo por um valor com o método `subs`, um símbolo de cada vez ou vários de uma vez, com um **dicionário** `{símbolo: valor}` (os dicionários são o assunto do Capítulo 8; aqui basta ler `{x: sp.pi/2, y: sp.pi}` como "x vale π/2 e y vale π"):

```python
f = sp.sin(x) * sp.cos(y)
print(f.subs(x, sp.pi / 2))
print(f.subs(x, sp.pi / 2).subs(y, sp.pi), f.subs({x: sp.pi / 2, y: sp.pi}))
print(sp.sqrt(8), sp.N(sp.sqrt(2)), sp.sqrt(2).evalf(30))
print(f.subs({x: 1, y: 2}), f.subs({x: 1, y: 2}).evalf())
print(0.1 + 0.2, sp.Rational(1, 10) + sp.Rational(2, 10))
print(x + 1/2, x + sp.Rational(1, 2))
```

```text
cos(y)
-1 -1
2*sqrt(2) 1.41421356237310 1.41421356237309504880168872421
sin(1)*cos(2) -0.350175488374015
0.30000000000000004 3/10
x + 0.5 x + 1/2
```

`sp.pi` é o número $\pi$ **exato** do SymPy, e não a aproximação `3.14159...` do módulo `math`. Quando o resultado é um número exato que não é inteiro, o SymPy o mantém exato; para ver as casas decimais, use `sp.N` ou o método `evalf`, que aceitam o número de algarismos desejado. A aritmética exata também evita os pequenos erros dos números de ponto flutuante (Capítulo 1). A última linha mostra uma armadilha: `1/2` é calculado pelo Python **antes** de o SymPy entrar em cena, e vira o `float` `0.5`. Para ter a fração exata, escreva `sp.Rational(1, 2)`.

:::{warning} Erro comum
Misturar o módulo `math` com símbolos. As funções de `math` só aceitam números, e `math.sin(x)` termina com `TypeError: Cannot convert expression to float`. **Correção:** com símbolos, use as funções do SymPy: `sp.sin(x)`, `sp.exp(x)`, `sp.sqrt(x)`, `sp.pi`. Outro erro da mesma família é escrever `x^2` para "x ao quadrado": no Python, `^` é outra operação, e o resultado é `TypeError: unsupported operand type(s) for ^: 'Symbol' and 'int'`. A potência é `x**2`.
:::

(sec-c07-3)=
## 7.3 Gráficos em 2D e 3D

O SymPy desenha expressões diretamente, usando o Matplotlib por baixo (o Matplotlib aparece com mais calma nos Capítulos 11 e 12). A função `plot` recebe a expressão e, opcionalmente, uma tupla `(variável, início, fim)`: `plot(sp.sin(x))` usa o intervalo padrão, de $-10$ a $10$; `plot(sp.sin(x), (x, -2*sp.pi, 2*sp.pi), title="sen(x)")` escolhe o intervalo e o título; `plot(sp.sin(x), sp.cos(x), (x, -2*sp.pi, 2*sp.pi))` desenha duas curvas. Para que cada curva tenha a sua cor e o seu nome na legenda, criamos os gráficos separadamente com `show=False` (desenha, mas não mostra), juntamos o segundo ao primeiro com `extend` e só então mostramos:

```python
from sympy.plotting import plot

p1 = plot(sp.sin(x), (x, -2*sp.pi, 2*sp.pi), line_color="blue",
          label="sin(x)", legend=True, show=False)
p2 = plot(sp.cos(x), (x, -2*sp.pi, 2*sp.pi), line_color="orange",
          label="cos(x)", show=False)
p1.extend(p2)
p1.show()
```

O resultado está na Figura [%s](#fig-c07-1); no estilo padrão do SymPy, os eixos passam pela origem, como nos livros de cálculo. Para guardar o gráfico num arquivo, troque `p1.show()` por `p1.save("seno_cosseno.png")`.

:::{figure} figuras/fig01_plot2d.png
:label: fig-c07-1
:width: 85%

Seno e cosseno no intervalo $[-2\pi, 2\pi]$, desenhados com a função `plot` do SymPy, cada um com a sua cor, juntos pelo método `extend`.
:::

Para uma função de duas variáveis, $z = f(x, y)$, usamos `plot3d` com um intervalo para cada variável. A Figura [%s](#fig-c07-2) mostra a superfície $z = \sin x \cos y$ para $-\pi \le x, y \le \pi$, desenhada por `plot3d(sp.sin(x) * sp.cos(y), (x, -sp.pi, sp.pi), (y, -sp.pi, sp.pi))` (com `from sympy.plotting import plot3d`).

:::{figure} figuras/fig02_plot3d.png
:label: fig-c07-2
:width: 60%

A superfície $z = \sin x \cos y$ desenhada com `plot3d`. As cores acompanham a altura $z$.
:::

No Jupyter, o gráfico 3D aparece como uma imagem fixa. Se você rodar o mesmo código num arquivo `.py` pelo terminal (Capítulo 3), ele abre numa janela do Matplotlib, onde é possível girar a superfície com o mouse. O módulo `sympy.plotting` tem ainda `plot_parametric` (curvas $(x(t), y(t))$), `plot_implicit` (curvas como $x^2 + y^2 = 1$ e regiões dadas por desigualdades), `plot3d_parametric_line` (curvas no espaço) e `plot3d_parametric_surface` (superfícies paramétricas).

(sec-c07-4)=
## 7.4 Simplificar e transformar expressões

O SymPy conhece as identidades da álgebra e da trigonometria. A função mais geral é `simplify`, que tenta várias estratégias e devolve a forma mais curta que encontrar: `sp.simplify(sp.sin(x)**2 + sp.cos(x)**2)` dá `1`. "Mais curta", porém, nem sempre é o que você quer. Por isso há funções que fazem **uma** transformação específica, resumidas na Tabela [%s](#tab-c07-simplificar):

```python
a, b = sp.symbols("a b")
print(sp.factor(x**3 - x**2 + x - 1), "|", sp.expand((x + 2)**3))
print(sp.collect(a*x**2 + b*x**2 + a*x - b*x, x), "|", sp.cancel((x**2 - 1) / (x + 1)))
print(sp.expand(sp.sin(x + a)), "|", sp.expand_trig(sp.sin(x + a)))
print(sp.apart((4*x**3 + 21*x**2 + 10*x + 12) / (x**4 + 5*x**3 + 5*x**2 + 4*x)))
```

```text
(x - 1)*(x**2 + 1) | x**3 + 6*x**2 + 12*x + 8
x**2*(a + b) + x*(a - b) | x - 1
sin(a + x) | sin(a)*cos(x) + sin(x)*cos(a)
(2*x - 1)/(x**2 + x + 1) - 1/(x + 4) + 3/x
```

A última linha é a decomposição em **frações parciais**, a mesma que você faz à mão para integrar funções racionais. Repare que `expand` não abre $\sin(x+a)$: para as funções trigonométricas existe o `expand_trig`.

:::{table} Funções de transformação de expressões.
:label: tab-c07-simplificar

| Função | O que faz | Exemplo |
|---|---|---|
| `simplify` | tenta de tudo e devolve a forma mais simples que achar | $\sin^2x + \cos^2x \to 1$ |
| `trigsimp` | simplificação focada em trigonometria | idem |
| `factor` | fatora | $x^3-x^2+x-1 \to (x-1)(x^2+1)$ |
| `expand` | abre produtos e potências | $(x+2)^3 \to x^3+6x^2+12x+8$ |
| `collect` | põe uma variável em evidência | $ax^2+bx^2 \to x^2(a+b)$ |
| `cancel` | corta fatores comuns de numerador e denominador | $\frac{x^2-1}{x+1} \to x-1$ |
| `apart` | frações parciais | $\frac{x^3+1}{x} \to x^2 + \frac1x$ |
| `expand_trig` | abre funções trigonométricas de somas | $\sin(x+a) \to \sin a\cos x + \sin x\cos a$ |
| `powsimp`, `expand_power_exp` | junta ou separa potências de mesma base | $2^a 2^b \leftrightarrow 2^{a+b}$ |
| `logcombine`, `expand_log` | junta ou separa logaritmos | $a\ln x \leftrightarrow \ln x^a$ |
:::

(sec-c07-4-1)=
### 7.4.1 Potências, logaritmos e hipóteses

As regras de potências e logaritmos que você aprendeu na escola têm condições: $\ln(x^2) = 2\ln x$ só vale para $x > 0$ (para $x = -1$, o lado esquerdo é $0$ e o direito nem existe nos reais). O SymPy, por padrão, trata cada símbolo como um número **complexo qualquer** e se recusa a aplicar essas regras. Há duas saídas: forçar a regra com `force=True`, assumindo você a responsabilidade, ou, melhor, declarar as **hipóteses** ao criar o símbolo:

```python
print(sp.powsimp(2**a * 2**b), sp.expand_power_exp(2**(a + b)))
print(sp.expand_log(sp.log(x**2)), sp.logcombine(a * sp.log(x)))
print(sp.expand_log(sp.log(x**2), force=True), sp.logcombine(a * sp.log(x), force=True))
xp = sp.symbols("x", positive=True)
print(sp.expand_log(sp.log(xp**2)), sp.sqrt(xp**2), sp.sqrt(x**2))
```

```text
2**(a + b) 2**a*2**b
log(x**2) a*log(x)
2*log(x) log(x**a)
2*log(x) x sqrt(x**2)
```

As potências de base 2 funcionaram direto; os logaritmos só com `force=True` ou com o símbolo positivo. Repare também em $\sqrt{x^2}$: sem a hipótese, o SymPy não pode trocá-lo por $x$, porque para $x = -3$ isso daria $-3$ em vez de $3$. Outras hipóteses úteis são `real=True`, `integer=True` e `nonnegative=True`.

:::{tip} Ideia-chave
Quando o SymPy "se recusa" a simplificar algo que você sabe que é verdade, quase sempre falta uma hipótese. Declare os símbolos com o que você sabe deles (`positive=True`, `real=True`) em vez de forçar a regra.
:::

(sec-c07-5)=
## 7.5 Derivadas, integrais e limites

(sec-c07-5-1)=
### 7.5.1 Derivadas

A derivada é calculada pela função `sp.diff` ou pelo método `diff` da expressão, que são equivalentes. O segundo argumento diz em relação a que variável derivar; um número depois dele dá a ordem:

```python
f = sp.cos(x * y)
print(sp.diff(f, x), "|", f.diff(x, 2))
print(f.diff(x, y))                      # derivada mista: em x, depois em y
print(sp.factor(sp.diff(x**3 * sp.exp(2*x), x)))
```

```text
-y*sin(x*y) | -y**2*cos(x*y)
-(x*y*cos(x*y) + sin(x*y))
x**2*(2*x + 3)*exp(2*x)
```

A segunda linha diz que $\frac{\partial^2}{\partial y\,\partial x}\cos(xy) = -\big(xy\cos(xy) + \sin(xy)\big)$. O SymPy aplica as regras do produto e da cadeia sem esquecer nenhum termo; o resultado costuma ficar mais legível depois de um `factor`, como na terceira linha.

(sec-c07-5-2)=
### 7.5.2 Integrais

A função `sp.integrate` calcula a integral **indefinida** quando recebe só a variável, e a **definida** quando recebe a tupla `(variável, início, fim)`. O infinito é `sp.oo` (duas letras "o"). Integrais múltiplas recebem uma tupla por variável, **da integral de dentro para a de fora**: em $\int_1^2 \int_{-x}^{x} e^{-x-y}\,dy\,dx$, os limites em $y$ dependem de $x$, e por isso $y$ vem primeiro (quarta linha do código):

```python
print(sp.integrate(sp.exp(-x), x), "|", sp.integrate(sp.exp(-x), (x, 0, sp.oo)))
print(sp.integrate(x**2 * sp.sin(x), x))
integral = sp.Integral((x**2 + 1) / (x - 1), x)
print(integral, "=", integral.doit())
print(sp.integrate(sp.exp(-x - y), (y, -x, x), (x, 1, 2)))
print(sp.integrate(sp.exp(-x**2 - y**2), (x, -sp.oo, sp.oo), (y, -sp.oo, sp.oo)))
print(sp.integrate(sp.exp(-x**2), x))
```

```text
-exp(-x) | 1
-x**2*cos(x) + 2*x*sin(x) + 2*cos(x)
Integral((x**2 + 1)/(x - 1), x) = x**2/2 + x + 2*log(x - 1)
-exp(-2)/2 + exp(-4)/2 + 1
pi
sqrt(pi)*erf(x)/2
```

A primeira linha diz que $\int e^{-x}\,dx = -e^{-x}$ e $\int_0^\infty e^{-x}\,dx = 1$. O SymPy **não escreve a constante de integração** $C$; lembre-se dela quando usar o resultado. A classe `sp.Integral` (com I maiúsculo) cria a integral **indicada**, sem calcular, o que é útil para mostrá-la numa fórmula; o método `doit` a calcula. O mesmo vale para `sp.Derivative`. A quinta linha é a integral gaussiana em todo o plano, $\iint e^{-x^2-y^2}\,dx\,dy = \pi$. A última mostra que a primitiva de $e^{-x^2}$ não tem fórmula com funções elementares: o SymPy a escreve com a "função erro", `erf`, definida justamente por essa integral. Quando nem isso é possível, ele devolve a integral sem calcular, e o caminho é a integração numérica do Capítulo 12.

(sec-c07-5-3)=
### 7.5.3 Limites

A função `sp.limit(expressão, variável, ponto)` calcula $\lim_{x \to \text{ponto}}$; um quarto argumento, `"+"` ou `"-"`, escolhe o limite pela direita ou pela esquerda. Com ela podemos até conferir a definição de derivada, $f'(x) = \lim_{h \to 0} [f(x+h) - f(x)]/h$:

```python
h = sp.symbols("h")
print(sp.limit(sp.sin(x) / x, x, 0), sp.limit((1 + 1/x)**x, x, sp.oo))
print(sp.limit(1 / x, x, 0, "+"), sp.limit(1 / x, x, 0, "-"), sp.limit(1 / x, x, 0))
print(sp.limit((sp.sin(x + h) - sp.sin(x)) / h, h, 0))
```

```text
1 E
oo -oo oo
cos(x)
```

O `E` da primeira linha é o número $e$. Cuidado com a segunda: sem o quarto argumento, o SymPy calcula o limite **pela direita**, e `sp.limit(1/x, x, 0)` devolve `oo`, embora o limite bilateral não exista. Para pedir os dois lados, use `"+-"`: o resultado `zoo` ("infinito complexo") avisa que eles não concordam.

(sec-c07-6)=
## 7.6 Equações e sistemas

Uma equação é um objeto criado com `sp.Eq(lado_esquerdo, lado_direito)`. Para resolvê-la há duas funções: `sp.solveset`, que devolve o **conjunto** de todas as soluções, e `sp.solve`, que devolve uma **lista** (ou um dicionário, no caso de sistemas). Uma expressão no lugar da equação, como `sp.sin(x) - 1`, é lida como "expressão $= 0$":

```python
equacao = sp.Eq(x**2, 1)
print(sp.solveset(equacao, x), sp.solve(equacao, x))
print(sp.solveset(sp.sin(x) - 1, x), sp.solve(sp.sin(x) - 1, x))
```

```text
{-1, 1} [-1, 1]
ImageSet(Lambda(_n, 2*_n*pi + pi/2), Integers) [pi/2]
```

Na equação $\sin x = 1$, o `solveset` devolve **todas** as soluções, $\{2n\pi + \pi/2 \mid n \in \mathbb{Z}\}$, e o `solve`, só uma. Por padrão, o domínio é o dos complexos: `sp.solveset(x**2 + 1, x)` dá `{-I, I}`; com `domain=sp.S.Reals`, dá o conjunto vazio.

:::{warning} Erro comum
Escrever a equação com `=` ou `==`:

```python
x**2 = 1
```

```text
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
```

O `=` é a atribuição (Capítulo 1), e não se pode atribuir um valor a uma expressão. O `==`, sugerido pela mensagem, também não serve: ele **compara** as duas expressões, e `x**2 == 1` vale simplesmente `False`, porque as expressões são diferentes. **Correção:** `sp.Eq(x**2, 1)`, ou passe `x**2 - 1` e deixe o SymPy entender "$= 0$".
:::

(sec-c07-6-1)=
### 7.6.1 Sistemas lineares

Considere o sistema

$$
\begin{cases}
x + y + z = 1 \\
x + y + 2z = 3 \\
2x + y - z = 10
\end{cases}
\label{eq-c07-sistema}
$$

A função `sp.linsolve` recebe a lista de equações e a tupla das incógnitas. Um sistema linear pode ter uma solução, nenhuma ou infinitas, e o SymPy reconhece os três casos: trocando a terceira equação por $x + y - z = 5$, o sistema fica **impossível**; ficando só com as duas primeiras, ele fica **indeterminado**, e a solução é escrita em função de uma das incógnitas:

```python
eq1 = sp.Eq(x + y + z, 1)
eq2 = sp.Eq(x + y + 2*z, 3)
eq3 = sp.Eq(2*x + y - z, 10)
print(sp.linsolve([eq1, eq2, eq3], (x, y, z)), sp.solve([eq1, eq2, eq3], (x, y, z)))
print(sp.linsolve([eq1, eq2, sp.Eq(x + y - z, 5)], (x, y, z)))
print(sp.linsolve([eq1, eq2], (x, y, z)))
A = sp.Matrix([[1, 1, 1], [1, 1, 2], [2, 1, -1]])
print(A.det(), A.inv(), A.inv() * sp.Matrix([1, 3, 10]))
```

```text
{(13, -14, 2)} {x: 13, y: -14, z: 2}
EmptySet
{(-y - 1, y, 2)}
1 Matrix([[-3, 2, 1], [5, -3, -1], [-1, 1, 0]]) Matrix([[13], [-14], [2]])
```

As últimas linhas do código escrevem o sistema ([%s](#eq-c07-sistema)) na forma matricial $A\mathbf{v} = \mathbf{b}$. As matrizes do SymPy são exatas, com determinante, inversa e outros métodos (`cofactor_matrix`, `transpose`, `eigenvals`...). Como $\det A = 1 \ne 0$, a matriz tem inversa e $\mathbf{v} = A^{-1}\mathbf{b}$ reproduz a solução $(13, -14, 2)$. No sistema impossível, a matriz dos coeficientes tem determinante zero, e `inv()` termina com `NonInvertibleMatrixError`. As matrizes numéricas, com milhões de entradas, são assunto do Capítulo 11.

(sec-c07-6-2)=
### 7.6.2 Sistemas não lineares

Para equações com potências, produtos de incógnitas ou funções, use `sp.nonlinsolve` ou o próprio `sp.solve`, que escolhe o método sozinho. A interseção da circunferência $x^2+y^2=25$ com a reta $y = x+1$, por exemplo:

```python
print(sp.solve([sp.Eq(x**2 + y**2, 25), sp.Eq(y, x + 1)], (x, y)))
```

```text
[(-4, -3), (3, 4)]
```

Nem toda equação tem solução por fórmula: para $x^5 - x - 1 = 0$, `sp.solve` devolve as raízes como objetos `CRootOf` ("a raiz número tal deste polinômio"), e o valor se obtém com `evalf` ou com `sp.nsolve(x**5 - x - 1, x, 1)`, que procura uma raiz perto de $x = 1$ e encontra `1.16730397826142`.

(sec-c07-7)=
## 7.7 Série de Taylor

Em engenharia e em física, é muito comum trocar uma função complicada por um polinômio que a aproxima perto de um ponto. A **série de Taylor** de $f$ em torno de $x_0$ é

$$f(x) = \sum_{k=0}^{\infty} \frac{f^{(k)}(x_0)}{k!}\,(x - x_0)^k,
\label{eq-c07-taylor}$$

em que $f^{(k)}$ é a $k$-ésima derivada (com $f^{(0)} = f$). Cortando a soma em $k = n$, obtemos o **polinômio de Taylor de ordem $n$**. Alguns desenvolvimentos conhecidos:

$$
\begin{aligned}
\frac{1}{1-u} &= 1 + u + u^2 + u^3 + \cdots, & -1 < u < 1,\\
e^u &= 1 + u + \frac{u^2}{2!} + \frac{u^3}{3!} + \cdots, & \text{todo } u,\\
\sin u &= u - \frac{u^3}{3!} + \frac{u^5}{5!} - \cdots, & \text{todo } u,\\
\cos u &= 1 - \frac{u^2}{2!} + \frac{u^4}{4!} - \cdots, & \text{todo } u,\\
\ln(1+u) &= u - \frac{u^2}{2} + \frac{u^3}{3} - \cdots, & -1 < u \le 1.
\end{aligned}
$$

A fórmula ([%s](#eq-c07-taylor)) vira uma função de poucas linhas, com um `for` (Capítulo 2) que soma um termo por vez. O SymPy também tem a sua própria função, `series`, que devolve o desenvolvimento com o termo de erro $O(x^n)$; o método `removeO` tira esse termo:

```python
def taylor(funcao, x0, n):
    """Polinômio de Taylor de ordem n de `funcao` (de x) em torno de x0."""
    polinomio = 0
    for k in range(n + 1):
        termo = funcao.diff(x, k).subs(x, x0) / sp.factorial(k) * (x - x0)**k
        polinomio = polinomio + termo
    return polinomio

p5 = taylor(sp.sin(x), 0, 5)
print(p5)
print(p5.subs(x, 1), sp.N(p5.subs(x, 1)), sp.N(sp.sin(1)))
serie = sp.series(sp.sin(x), x, 0, 6)
print(serie, serie.removeO() == p5)
```

```text
x**5/120 - x**3/6 + x
101/120 0.841666666666667 0.841470984807897
x - x**3/6 + x**5/120 + O(x**6) True
```

O polinômio de ordem 5 acerta $\sin 1$ até a terceira casa decimal, e coincide com o de `series`. Atenção à convenção: em `series`, o último argumento (6) é o expoente do primeiro termo **descartado**, e não a ordem do polinômio. A Figura [%s](#fig-c07-3) mostra o que acontece quando aumentamos a ordem: perto de $x_0 = 0$ todos os polinômios colam no seno, e cada termo a mais estende a região em que a aproximação é boa. À direita, o erro em $x = 1$ cai mais de dez vezes a cada dois termos; em $x = 3$, mais longe do ponto de expansão, cai bem mais devagar.

:::{figure} figuras/fig03_taylor_seno.png
:label: fig-c07-3
:width: 100%

À esquerda, $\sin x$ e seus polinômios de Taylor de ordens 1, 3, 5 e 7 em torno de $x_0 = 0$. À direita, o erro $|\sin x - p_n(x)|$ em $x = 1$ e em $x = 3$, em escala logarítmica, para ordens de 1 a 15.
:::

(sec-c07-8)=
## 7.8 Equações diferenciais ordinárias

Uma **equação diferencial ordinária** (EDO) relaciona uma função de uma variável com as suas derivadas. A função `sp.dsolve` classifica a EDO e tenta resolvê-la por fórmula, com os métodos das disciplinas de equações diferenciais.

(sec-c07-8-1)=
### 7.8.1 A lei do resfriamento de Newton

Um objeto à temperatura $T(t)$ num ambiente à temperatura $T_a$ esfria (ou esquenta) a uma taxa proporcional à diferença de temperatura:

$$\frac{dT}{dt} = -k\,(T - T_a), \qquad T(0) = T_0,
\label{eq-c07-newton}$$

com $k > 0$. Para escrever a EDO, $T$ é uma `Function` ([Seção 7.1](#sec-c07-1)) e a derivada é `T(t).diff(t)`:

```python
T = sp.Function("T")
k, t, T_a = sp.symbols("k t T_a")
edo = sp.Eq(T(t).diff(t), -k * (T(t) - T_a))
print(sp.dsolve(edo))
solucao = sp.dsolve(edo, ics={T(0): 50})
print(solucao, sp.checkodesol(edo, solucao))
```

```text
Eq(T(t), C1*exp(-k*t) + T_a)
Eq(T(t), T_a + (50 - T_a)*exp(-k*t)) (True, 0)
```

Sem condição inicial, a solução geral tem uma constante de integração, `C1`. O argumento `ics` (do inglês *initial conditions*) recebe um dicionário com as condições iniciais e fixa a constante: com $T(0) = 50$, $T(t) = T_a + (50 - T_a)\,e^{-kt}$ (Figura [%s](#fig-c07-4)). A função `sp.checkodesol` confere a solução substituindo-a na equação, e devolve `(True, 0)` quando ela está certa.

:::{figure} figuras/fig04_resfriamento.png
:label: fig-c07-4
:width: 80%

Solução da lei do resfriamento ([%s](#eq-c07-newton)) com $T(0) = 50$ °C e $T_a = 20$ °C, para quatro valores da constante $k$ (ilustrativo). Quanto maior $k$, mais depressa o objeto chega à temperatura ambiente.
:::

Quanto vale $T$ depois de muito tempo? A resposta deveria ser $T_a$, mas `sp.limit(solucao.rhs, t, sp.oo)` (`rhs` é o lado direito da equação) termina com `NotImplementedError: Result depends on the sign of -sign(k)`. E o SymPy tem razão: se $k$ fosse negativo, $e^{-kt}$ cresceria sem parar. É a lição da [Seção 7.4.1](#sec-c07-4-1): declarando `k = sp.symbols("k", positive=True)` no início, o limite passa a ser `T_a`.

(sec-c07-8-2)=
### 7.8.2 O oscilador harmônico amortecido

Um corpo preso a uma mola, com atrito, obedece a uma EDO de segunda ordem,

$$\frac{d^2x}{dt^2} + 2\gamma\omega_0\frac{dx}{dt} + \omega_0^2\,x = 0,
\label{eq-c07-oscilador}$$

em que $x(t)$ é a posição, $\omega_0$ é a frequência angular do oscilador sem atrito e $\gamma$ é a taxa de amortecimento (adimensional). `sp.dsolve(oscilador)` devolve a solução geral, uma soma de duas exponenciais com constantes `C1` e `C2`: por ser de segunda ordem, a EDO precisa de duas condições iniciais. Vamos soltar o corpo em $x(0) = 1$ com velocidade zero, $x'(0) = 0$; a condição sobre a derivada se escreve "derive e depois substitua $t = 0$". Desta vez declaramos as hipóteses desde o início; repare que o nome `x` deixa de ser um símbolo e passa a ser uma função:

```python
x = sp.Function("x")
t, omega_0, gamma = sp.symbols("t omega_0 gamma", positive=True)
oscilador = sp.Eq(x(t).diff(t, 2) + 2*gamma*omega_0*x(t).diff(t) + omega_0**2 * x(t), 0)
condicoes = {x(0): 1, x(t).diff(t).subs(t, 0): 0}
caso = oscilador.subs({omega_0: 3, gamma: sp.Rational(1, 50)})
print(sp.dsolve(caso, ics=condicoes))
```

```text
Eq(x(t), (sqrt(51)*sin(21*sqrt(51)*t/50)/357 + cos(21*sqrt(51)*t/50))*exp(-3*t/50))
```

Substituímos $\omega_0 = 3$ e $\gamma = 0{,}02$ (como fração exata) **antes** de resolver, e a resposta veio na forma real: uma oscilação multiplicada por $e^{-3t/50} = e^{-\gamma\omega_0 t}$, que vai a zero. Se você resolver com os símbolos e substituir os números depois, a solução sai escrita com exponenciais complexas (porque $\sqrt{\gamma - 1}$ é imaginário para $\gamma < 1$) e será preciso `sp.re` para extrair a parte real; o resultado é o mesmo, só que menos legível. A Figura [%s](#fig-c07-5) mostra a solução e os três regimes do oscilador: subamortecido ($\gamma < 1$, oscila), crítico ($\gamma = 1$) e superamortecido ($\gamma > 1$, volta devagar sem oscilar).

:::{figure} figuras/fig05_oscilador.png
:label: fig-c07-5
:width: 100%

Soluções do oscilador amortecido ([%s](#eq-c07-oscilador)) obtidas com `dsolve`, com $x(0) = 1$ e $x'(0) = 0$ (ilustrativo). À esquerda, $\gamma = 0{,}02$ e $\omega_0 = 3$: a amplitude decai como $e^{-\gamma\omega_0 t}$ (tracejado). À direita, os três regimes de amortecimento.
:::

(sec-c07-8-3)=
### 7.8.3 Quando não há fórmula

Muitas EDOs não têm solução escrita com funções elementares. Um exemplo é $y' = x + y^2$, uma equação de Riccati cuja solução exige as funções de Airy. Podemos pedir ao `dsolve` uma solução em **série de potências** com o argumento `hint`:

```python
y, x = sp.Function("y"), sp.symbols("x")
riccati = sp.Eq(y(x).diff(x), x + y(x)**2)
print(sp.dsolve(riccati, hint="1st_power_series", ics={y(0): 0}))
```

```text
Eq(y(x), x**2/2 + x**5/20 + O(x**6))
```

A resposta é um polinômio de Taylor da solução, bom perto de $x = 0$. (Na versão do SymPy usada neste livro, a 1.14, a chamada sem `hint` termina com um erro interno nessa equação.) Para conhecer a solução longe de $x = 0$, o caminho é resolver a EDO numericamente, como no Capítulo 12.

(sec-c07-9)=
## 7.9 Um integrador com janela

Para fechar o capítulo, juntamos o SymPy ao Tkinter: um programa em que o usuário digita uma função de $x$ e recebe a integral escrita como fórmula (Figura [%s](#fig-c07-6)). O programa completo está em `programas/integrador.py`, organizado como o conversor do Capítulo 5: primeiro a lógica, depois a janela.

:::{figure} figuras/fig06_integrador.png
:label: fig-c07-6
:width: 55%

A janela de `programas/integrador.py` depois de um clique em "Integrar". A fórmula é uma imagem desenhada pelo Matplotlib a partir do LaTeX produzido pelo SymPy.
:::

O primeiro problema é transformar o **texto** digitado numa expressão. A função `sp.sympify` faz isso, e reconhece `x`, `sin`, `exp` e as demais funções pelo nome. A lógica do programa são três funções curtas; as duas primeiras leem o texto (aceitando `^` como potência, como muita gente escreve) e montam a equação $\int f\,dx = F$:

```python
x = sp.Symbol("x")

def ler_funcao(texto):
    return sp.sympify(texto.replace("^", "**"))

def integrar_texto(texto):
    funcao = ler_funcao(texto)
    return sp.Eq(sp.Integral(funcao, x), sp.integrate(funcao, x))

print(integrar_texto("x*exp(-x)"))
print(integrar_texto("1/(1+x^2)"))
```

```text
Eq(Integral(x*exp(-x), x), (-x - 1)*exp(-x))
Eq(Integral(1/(x**2 + 1), x), atan(x))
```

A terceira, `formula_em_imagem`, converte a expressão para LaTeX com `sp.latex` e pede ao Matplotlib que a desenhe numa imagem guardada na memória, sem precisar de uma instalação de LaTeX no computador. O botão "Integrar" chama a função `integrar`, que lê o texto da caixa, trata o texto inválido com o `try`/`except` do Capítulo 5 (o `sympify` levanta `sp.SympifyError`), transforma a imagem num `ImageTk.PhotoImage` e a coloca num `Label`. Uma linha dessa função merece atenção:

```python
rotulo_formula.imagem = imagem  # guarda a imagem: sem isso o Python a apagaria
```

O Tkinter não guarda uma referência própria à imagem; quando a função `integrar` termina, a variável local `imagem` deixa de existir (o escopo do Capítulo 3), e o Python apaga a imagem da memória: o rótulo fica em branco, sem nenhuma mensagem de erro. Pendurar a imagem no próprio rótulo a mantém viva.

(sec-c07-10)=
## 7.10 Prática computacional

O caderno `pratica.ipynb` deste capítulo retoma cada seção com exercícios curtos e testes `assert`:

1. **Símbolos e simplificação:** substituir valores, comparar a aritmética exata com a de ponto flutuante e usar as funções da Tabela [%s](#tab-c07-simplificar) com as hipóteses dos símbolos.
2. **Cálculo:** conferir regras conhecidas (produto, cadeia, integração por partes) e verificar que a derivada da integral devolve a função.
3. **Equações:** resolver sistemas lineares com `linsolve` e com matrizes, e um sistema não linear.
4. **Taylor e EDOs:** testar a função `taylor` contra `sp.series`; resolver a lei do resfriamento e o oscilador e conferir as soluções com `checkodesol`.
5. **Integrador:** testar a lógica do programa `integrador.py` sem abrir a janela.

:::{note} Trabalhando com um assistente de programação
O SymPy é um bom lugar para aprender a **conferir** o que um assistente escreve, porque quase toda resposta pode ser verificada de volta: a derivada da integral tem de devolver a função (`sp.simplify(sp.diff(F, x) - f) == 0`), a solução de uma equação substituída nela tem de dar zero, e `sp.checkodesol` confere a solução de uma EDO. Escreva esses testes **antes** de pedir o código. Erros típicos dos assistentes neste assunto: misturar `math.sin` ou `numpy.sin` com símbolos; escrever `1/2` em vez de `sp.Rational(1, 2)`; esquecer as hipóteses (`positive=True`) e depois "forçar" o resultado; confundir `solve` com `solveset`; usar `x^2`; e, no Tkinter, perder a imagem por não guardar uma referência a ela.
:::

## Resumo do capítulo

1. O SymPy faz **cálculo simbólico**: `sp.symbols` cria símbolos sem valor; combinados com operadores e funções do SymPy (`sp.sin`, `sp.exp`, `sp.pi`), eles formam expressões exatas.
2. `subs` substitui símbolos por valores (um de cada vez ou com um dicionário); `sp.N` e `evalf` dão o valor numérico com quantos algarismos você pedir. Frações exatas exigem `sp.Rational`.
3. `plot` e `plot3d` desenham expressões diretamente; `show=False` e `extend` combinam gráficos.
4. `simplify` tenta de tudo; `factor`, `expand`, `collect`, `cancel`, `apart`, `expand_trig`, `powsimp` e `logcombine` fazem uma transformação por vez. Regras de logaritmos e raízes exigem **hipóteses** (`positive=True`).
5. `diff`, `integrate` (com `sp.oo` para infinito, sem a constante $C$) e `limit` (pela direita, por padrão) fazem o cálculo; `Integral` e `Derivative` criam as operações indicadas, calculadas por `doit`.
6. `sp.Eq` escreve equações; `solveset` dá o conjunto de soluções, `solve` dá uma lista ou um dicionário; `linsolve` e `nonlinsolve` tratam sistemas; `sp.Matrix` tem determinante e inversa exatos.
7. A série de Taylor é uma soma de derivadas; `series` a calcula com o termo de erro $O(\cdot)$.
8. `dsolve` resolve EDOs; `ics` fixa as constantes; `checkodesol` confere a solução. Quando não há fórmula, `hint="1st_power_series"` dá uma série, e o resto fica para o cálculo numérico (Capítulo 12).
9. `sympify` transforma texto em expressão, e `sp.latex` com o Matplotlib transforma a expressão numa imagem que o Tkinter pode mostrar.

## Glossário

**Cálculo simbólico:** cálculo com símbolos e expressões exatas, em vez de números aproximados. **Condição inicial:** valor da função (ou de derivadas) num instante, usado para fixar as constantes da solução de uma EDO. **EDO (equação diferencial ordinária):** equação que relaciona uma função de uma variável com as suas derivadas. **Expressão:** combinação de símbolos, números, operadores e funções; no SymPy, é um objeto com métodos (`subs`, `diff`, `simplify`...). **Frações parciais:** decomposição de uma função racional numa soma de frações mais simples. **Hipótese (de um símbolo):** informação declarada na criação do símbolo, como `positive=True`, que permite simplificações. **Polinômio de Taylor:** soma finita da série de Taylor; aproxima a função perto do ponto de expansão. **Símbolo:** objeto do SymPy que representa uma incógnita, sem valor numérico. **Sistema impossível / indeterminado:** sistema sem solução / com infinitas soluções. **`sympify`:** função que converte texto em expressão do SymPy.

## Exercícios

**Conceituais**

1. Explique a diferença entre `x = 2` (Python puro) e `x = sp.symbols("x")`. Por que `math.sin(x)` funciona no primeiro caso e falha no segundo?
2. Por que `x + 1/2` e `x + sp.Rational(1, 2)` dão resultados diferentes? Em que momento o `1/2` é calculado?
3. O SymPy não simplifica $\sqrt{x^2}$ para $x$. Dê um valor de $x$ para o qual essa simplificação estaria errada. Que hipótese a torna correta?
4. Qual a diferença entre `sp.solve` e `sp.solveset` na equação $\cos x = 0$? Qual dos dois você usaria para saber **todas** as soluções?
5. Um sistema linear de três equações tem matriz de coeficientes com determinante zero. Ele pode ter solução? Que casos podem acontecer?
6. Por que, na [Seção 7.8.1](#sec-c07-8-1), o SymPy não sabia o limite de $T(t)$ quando $t \to \infty$? O que isso ensina sobre ler as mensagens de erro?

**Leia o código**

7. Sem rodar, diga o que cada linha imprime:
   ```python
   x = sp.symbols("x")
   f = x**2 - 4
   print(f.subs(x, 3))
   print(sp.factor(f))
   print(sp.solve(f, x))
   print(f.diff(x).subs(x, 1))
   ```
8. O código abaixo deveria calcular $\int_0^1 x^2\,dx = 1/3$, mas termina com `ValueError: Invalid limits given: (x, 0, 1)`. Qual o erro, e como corrigi-lo?
   ```python
   x = sp.symbols("x")
   print(sp.integrate(x**2, x, 0, 1))
   ```
**Computacionais (no caderno do capítulo)**

9. Calcule $\int_0^\infty x^n e^{-x}\,dx$ para $n = 0, 1, \dots, 6$ e compare com $n!$. Depois declare `n = sp.symbols("n", positive=True, integer=True)` e tente a integral com $n$ simbólico.
10. Encontre os pontos críticos de $f(x) = x^3 - 6x^2 + 9x + 1$ (resolva $f'(x) = 0$) e classifique-os pelo sinal de $f''$. Desenhe $f$ com `plot` para conferir.
11. Use `taylor` (ou `series`) para mostrar que, para ângulos pequenos, $\sin\theta \approx \theta$ e $\cos\theta \approx 1 - \theta^2/2$. A partir de que ângulo, em graus, o erro relativo de $\sin\theta \approx \theta$ passa de 1%?
12. Resolva com `dsolve` a EDO do circuito RC, $RC\,\frac{dq}{dt} + q = CV$, com $q(0) = 0$, e confira a solução com `checkodesol`.
13. Acrescente ao `integrador.py` um botão "Derivar" que mostre $\frac{d}{dx}f(x)$. Depois, faça uma janela parecida que receba uma função e uma ordem $n$ e mostre o polinômio de Taylor de ordem $n$ em torno de $x = 0$.

## Leituras recomendadas

* @meurer2017: o artigo que apresenta o SymPy, sua organização interna e seus módulos; bom para entender o que acontece "por baixo" das funções deste capítulo.
* @sympytutorial: o tutorial oficial, com seções sobre simplificação, cálculo, resolução de equações e matrizes; a referência para todas as funções aqui usadas.
* @downey2015, caps. 3, 6 e 7: revisão das funções e dos laços usados na série de Taylor e no integrador.

## Fontes dos dados e das figuras

Este capítulo não usa dados externos. As notas de aula que lhe deram origem foram preparadas por Renan Serpa a partir da videoaula "SymPy (Symbolic Expressions on Python) in one video"; o texto foi reescrito, ampliado e atualizado para o SymPy 1.14. As Figuras [%s](#fig-c07-1) e [%s](#fig-c07-2) foram feitas com as funções `plot` e `plot3d` do SymPy; as Figuras [%s](#fig-c07-3), [%s](#fig-c07-4) e [%s](#fig-c07-5) usam o SymPy para as contas e o Matplotlib para o desenho; a Figura [%s](#fig-c07-6) é uma captura da janela de `programas/integrador.py`. Todas podem ser regeneradas com `python gerar_figuras.py` (a captura da janela precisa de uma tela).
