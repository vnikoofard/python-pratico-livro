---
title: Python Prático
short_title: Apresentação
site:
  hide_title_block: true
  hide_outline: true
  hide_toc: true
---

<!-- Página inicial do site (o PDF não a inclui: começa na capa e no sumário).
O visual vem de livro/estilo.css; a capa, de ferramentas/figura_capa.py.
Ao mudar o sumário (myst.yml), atualizar também os cartões dos capítulos. -->

:::::{div}
:class: pp-hero

::::{div}
:class: pp-hero-texto

Livro-texto

:::{div}
:class: pp-titulo
Python

Prático
:::

*Programação por projetos para engenharia e ciências.* Do primeiro `print` a interfaces gráficas, cálculo simbólico e numérico, imagens, dados e aprendizado de máquina: cada conceito aparece quando um projeto precisa dele, com todo o código.

[Começar a ler](./prefacio.md) [Baixar o PDF](https://vnikoofard.github.io/python-pratico-livro/python-pratico.pdf) [Ver os capítulos](#sumario)
::::

:::{div}
:class: pp-hero-capa

![Capa do livro Python Prático, de Vahid Nikoofard: título em creme e âmbar sobre fundo azul-marinho, o atrator de Lorenz com duas trajetórias que se separam e a arma de planadores do Jogo da Vida.](figuras/capa.png)
:::
:::::

::::{div}
:class: pp-numeros

:::{div}
**16**

capítulos
:::

:::{div}
**16**

cadernos Jupyter com testes
:::

:::{div}
**30**

programas completos, de jogos a aplicativos
:::

:::{div}
**36**

erros comuns, com a mensagem do Python e a correção
:::

:::{div}
**0**

experiência prévia em programação
:::
::::

(o-livro)=
::::{div}
:class: pp-secao pp-duas-colunas

:::{div}
Sobre o livro

> Um programa que roda não é, por isso, um programa que está certo.

Este livro ensina a programar em Python para quem nunca programou, a partir de projetos: jogos, aplicativos com janelas, cálculos de engenharia, imagens e dados reais.

Cada conceito da linguagem aparece **quando um projeto precisa dele**: o `if` chega com o jogo de adivinhar um número, o dicionário com a agenda telefônica, o array com o processamento de imagens. Cada capítulo traz o **programa completo**, um caderno com **testes** de resposta conhecida e os **erros comuns** de quem começa, com a mensagem do Python e a correção.
:::

:::{div}
### Para quem é

Escrito a partir de um curso prático de Python da Faculdade de Tecnologia da UERJ.

- Estudantes de engenharia, física, matemática e computação que estão começando a programar.
- Quem já usa uma calculadora ou planilha para contas de engenharia e quer automatizá-las.
- Professores que procuram um material em português, aberto, com projetos e código testado.

### Sobre a capa

A capa foi desenhada por programa, com dois projetos do livro. No meio, o **atrator de Lorenz**: duas trajetórias que começam a $10^{-8}$ uma da outra e acabam em lados diferentes (Capítulo 12). Embaixo, o **Jogo da Vida**: a arma de planadores de Gosper disparando planadores (Capítulo 16).
:::
::::

(metodo)=
::::{div}
:class: pp-secao

O método

## Quatro passos em todos os capítulos
::::

::::{div}
:class: pp-passos

:::{div}
01

### Projeto

O que queremos construir: um jogo, um aplicativo, uma análise.

*O que o programa deve fazer, exatamente?*
:::

:::{div}
02

### Conceito

A ferramenta da linguagem que o projeto pede, explicada com exemplos curtos.

*Eu saberia prever a saída sem rodar?*
:::

:::{div}
03

### Código

O programa completo, construído aos poucos, com a saída real de cada trecho.

*Cada parte faz uma coisa só?*
:::

:::{div}
04

### Teste

Testes de resposta conhecida e os erros comuns, com a mensagem do Python.

*Como eu saberia se isso estivesse errado?*
:::
::::

(sumario)=
::::{div}
:class: pp-secao

Sumário

## Dezesseis capítulos em cinco partes

Cada capítulo traz o texto e um caderno Jupyter com a prática computacional, que roda num computador comum, sem internet.
::::

:::{div}
:class: pp-parte
**Parte I** · Primeiros programas: janelas e jogos
:::

::::{div}
:class: pp-capitulos

:::{div}
:class: pp-capitulo
Capítulo 1

### Primeiros passos e a primeira janela com Tkinter

Instalar o Python e o Jupyter, variáveis e tipos, e a primeira interface gráfica com botões, rótulos e campos de texto.

[Ler o capítulo](./../capitulos/01-primeiros-passos/capitulo.md) [Prática](./../capitulos/01-primeiros-passos/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 2

### Decisões e repetições: o jogo de adivinhar um número

Comparações, if/else, o laço for e números aleatórios, num jogo que o computador sorteia e você adivinha.

[Ler o capítulo](./../capitulos/02-adivinhar-um-numero/capitulo.md) [Prática](./../capitulos/02-adivinhar-um-numero/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 3

### Funções e o Tkinter em ação

Funções, lambda e list comprehensions; botões que fazem coisas e programas que rodam fora do Jupyter.

[Ler o capítulo](./../capitulos/03-funcoes/capitulo.md) [Prática](./../capitulos/03-funcoes/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 4

### Eventos de mouse e teclado e caixas de alerta

Cliques, teclas e o objeto evento: como uma interface responde ao usuário, e caixas de alerta.

[Ler o capítulo](./../capitulos/04-eventos/capitulo.md) [Prática](./../capitulos/04-eventos/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 5

### Aplicativo: conversor de temperatura

Um aplicativo completo: lógica testada separada da interface e entradas inválidas tratadas com try/except.

[Ler o capítulo](./../capitulos/05-conversor-de-temperatura/capitulo.md) [Prática](./../capitulos/05-conversor-de-temperatura/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 6

### Laços com while: o jogo O Reino dos Dragões

O laço while, break e continue num jogo de texto organizado em funções.

[Ler o capítulo](./../capitulos/06-reino-dos-dragoes/capitulo.md) [Prática](./../capitulos/06-reino-dos-dragoes/pratica.ipynb)
:::

::::

:::{div}
:class: pp-parte
**Parte II** · Matemática, dados e arquivos
:::

::::{div}
:class: pp-capitulos

:::{div}
:class: pp-capitulo
Capítulo 7

### Cálculo diferencial e integral com SymPy

Derivadas, integrais, limites, séries de Taylor, sistemas de equações e EDOs resolvidos de forma simbólica.

[Ler o capítulo](./../capitulos/07-sympy/capitulo.md) [Prática](./../capitulos/07-sympy/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 8

### Dicionários e JSON: uma agenda telefônica

Dicionários, o formato JSON e arquivos, num aplicativo que guarda os contatos entre uma execução e outra.

[Ler o capítulo](./../capitulos/08-agenda-telefonica/capitulo.md) [Prática](./../capitulos/08-agenda-telefonica/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 9

### Aplicativo: uma calculadora com Tkinter

Uma grade de botões, o estado do aplicativo e por que nunca usar eval no que o usuário digita.

[Ler o capítulo](./../capitulos/09-calculadora/capitulo.md) [Prática](./../capitulos/09-calculadora/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 10

### Arquivos e pastas: organizando o computador

os, shutil e pathlib num programa que organiza uma pasta por tipo de arquivo, com modo de simulação.

[Ler o capítulo](./../capitulos/10-arquivos-e-pastas/capitulo.md) [Prática](./../capitulos/10-arquivos-e-pastas/pratica.ipynb)
:::

::::

:::{div}
:class: pp-parte
**Parte III** · Computação científica
:::

::::{div}
:class: pp-capitulos

:::{div}
:class: pp-capitulo
Capítulo 11

### NumPy e processamento de imagens

Arrays, broadcasting e álgebra linear; imagens como tensores, tons de cinza, contraste e convolução.

[Ler o capítulo](./../capitulos/11-numpy-e-imagens/capitulo.md) [Prática](./../capitulos/11-numpy-e-imagens/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 12

### Cálculo numérico: integração, equações diferenciais e caos

Integração e EDOs com o SciPy, o efeito borboleta no sistema de Lorenz e a órbita de um satélite.

[Ler o capítulo](./../capitulos/12-calculo-numerico/capitulo.md) [Prática](./../capitulos/12-calculo-numerico/pratica.ipynb)
:::

::::

:::{div}
:class: pp-parte
**Parte IV** · Ciência de dados
:::

::::{div}
:class: pp-capitulos

:::{div}
:class: pp-capitulo
Capítulo 13

### Pandas e dados do mercado financeiro

Series e DataFrames, datas e séries de tempo com o Ibovespa e o dólar, e cotações por uma API.

[Ler o capítulo](./../capitulos/13-dados-de-mercado/capitulo.md) [Prática](./../capitulos/13-dados-de-mercado/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 14

### Ciência de dados: um estudo de caso

Do dado bruto ao modelo: análise exploratória, regressões, árvores, florestas e redes neurais.

[Ler o capítulo](./../capitulos/14-ciencia-de-dados/capitulo.md) [Prática](./../capitulos/14-ciencia-de-dados/pratica.ipynb)
:::

::::

:::{div}
:class: pp-parte
**Parte V** · Programas maiores
:::

::::{div}
:class: pp-capitulos

:::{div}
:class: pp-capitulo
Capítulo 15

### Programação orientada a objetos

Classes, objetos, métodos e herança, e projetos anteriores reorganizados como classes.

[Ler o capítulo](./../capitulos/15-orientacao-a-objetos/capitulo.md) [Prática](./../capitulos/15-orientacao-a-objetos/pratica.ipynb)
:::

:::{div}
:class: pp-capitulo
Capítulo 16

### O Jogo da Vida: autômatos celulares

As regras de Conway com NumPy e uma classe para o tabuleiro, planadores e animações.

[Ler o capítulo](./../capitulos/16-jogo-da-vida/capitulo.md) [Prática](./../capitulos/16-jogo-da-vida/pratica.ipynb)
:::

::::

(formas)=
::::{div}
:class: pp-secao

Como ler

## Três formas de usar o livro
::::

::::{div}
:class: pp-formas

:::{div}
### No site

Texto, figuras e os cadernos já executados, com as saídas, em qualquer navegador.
:::

:::{div}
### Em PDF

O livro inteiro, com capa e sumário, pelo botão **Baixar PDF** no alto de cada página.
:::

:::{div}
### No seu computador

Clone o [repositório](https://github.com/vnikoofard/python-pratico-livro), instale o `requirements.txt` e abra os cadernos no Jupyter.
:::
::::

(citar)=
::::{div}
:class: pp-secao

Licença e citação

## Como citar

Texto e figuras sob a licença [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/deed.pt-br); código sob a licença MIT.

```text
NIKOOFARD, Vahid. Python Prático: programação por projetos para engenharia e
ciências. Versão 1.0. Rio de Janeiro: UERJ, 2026.
Disponível em: https://vnikoofard.github.io/python-pratico-livro/
```
::::
