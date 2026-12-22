# Prefácio

Este livro ensina a programar em Python para quem nunca programou. Ele nasceu das notas de um curso prático de Python para estudantes de engenharia e ciências da Faculdade de Tecnologia da UERJ, e mantém a ideia que guiou o curso: aprender a linguagem construindo coisas. Em vez de apresentar todos os tipos, depois todos os comandos de controle e só no fim um programa de verdade, cada capítulo parte de um projeto (um jogo, um aplicativo com janelas, um cálculo, uma análise de dados) e apresenta as ferramentas da linguagem no momento em que o projeto precisa delas.

## O que há de diferente aqui

Os bons livros introdutórios de programação costumam seguir a ordem da linguagem; os bons livros de Python científico costumam supor que o leitor já programa. Este livro tenta juntar as duas coisas: começa do zero, mas chega, com o mesmo leitor, a cálculo simbólico e numérico, processamento de imagens, séries de tempo financeiras e aprendizado de máquina.

Três escolhas atravessam todos os capítulos.

* **Projetos.** Cada capítulo constrói algo que funciona: o jogo de adivinhar um número, um conversor de temperatura, uma agenda telefônica que guarda os contatos em arquivo, uma calculadora, um organizador de pastas, o efeito borboleta do sistema de Lorenz, um modelo de preços de imóveis, o Jogo da Vida. O programa completo de cada projeto está no repositório, pronto para rodar.
* **Código que roda e saídas reais.** Toda saída mostrada no texto foi obtida rodando o código ao lado dela. Toda figura pode ser regenerada por um script, inclusive as capturas das janelas dos aplicativos.
* **Testes desde o primeiro capítulo.** Um programa que roda sem erro não é, por isso, um programa que está certo. Cada caderno traz testes com respostas conhecidas, e cada capítulo mostra os erros mais comuns de quem começa, com a mensagem que o Python escreve e a correção.

## Como o livro está organizado

Os dezesseis capítulos seguem a ordem do curso e estão divididos em cinco partes.

:::{table} As cinco partes do livro.

| Parte | Capítulos | Assunto |
|:--------------------------------------|:----------|:--------------------------------------------------------|
| I. Primeiros programas: janelas e jogos | 1 a 6 | variáveis e tipos, interfaces gráficas com Tkinter, decisões e laços, funções, eventos; dois jogos e um aplicativo |
| II. Matemática, dados e arquivos | 7 a 10 | cálculo simbólico com SymPy, dicionários e JSON, uma calculadora, arquivos e pastas |
| III. Computação científica | 11 e 12 | NumPy e imagens, integração numérica, equações diferenciais e caos |
| IV. Ciência de dados | 13 e 14 | pandas e séries financeiras, um estudo de caso de aprendizado de máquina |
| V. Programas maiores | 15 e 16 | programação orientada a objetos e o Jogo da Vida |
:::

A Parte I leva o leitor do primeiro `print` a programas com janelas e jogos, e já apresenta quase toda a linguagem básica: tipos, decisões, laços e funções. A Parte II usa essa base em problemas de matemática e em programas que leem e gravam arquivos. A Parte III passa à computação científica, com o NumPy e o SciPy. A Parte IV trata de dados: séries de tempo do mercado financeiro e um estudo de caso completo, da limpeza dos dados ao modelo. A Parte V mostra como organizar programas maiores em classes e termina com um projeto que junta quase tudo o que veio antes.

Todos os capítulos têm a mesma estrutura. Abrem com dois ou três parágrafos sobre de onde partem e aonde chegam, e com uma lista do que o leitor vai aprender. O texto alterna explicação, código, saídas e figuras; as caixas **Ideia-chave** destacam o que não se deve esquecer, e as caixas **Erro comum** mostram os tropeços mais frequentes. Cada capítulo termina com a seção **Prática computacional**, que descreve o caderno do capítulo, e com resumo, glossário, exercícios (conceituais, de leitura de código e computacionais), leituras recomendadas e fontes dos dados e das figuras.

Algumas sequências de leitura possíveis:

* **curso completo de um semestre**: os dezesseis capítulos na ordem;
* **foco em computação científica**: Capítulos 1 a 3, 6, 7, 11, 12 e 16;
* **foco em dados**: Capítulos 1 a 3, 6, 8, 10, 11, 13 e 14;
* **foco em aplicativos**: Capítulos 1 a 5, 8, 9 e 15.

## O que se supõe do leitor

Nenhuma experiência em programação. Do lado da matemática, cálculo de uma variável (o Capítulo 7 usa derivadas e integrais) e um pouco de álgebra linear (matrizes e sistemas lineares, no Capítulo 11). Equações diferenciais, aprendizado de máquina e as poucas ideias de finanças do Capítulo 13 são apresentados no próprio texto, na medida em que são usados.

## Cadernos, programas e assistentes de programação

O material que acompanha o livro tem uma pasta por capítulo com o texto, as figuras, o script que as gera, os programas completos, o caderno Jupyter da prática computacional e, quando há, os dados usados, cada conjunto descrito num arquivo `LEIAME_dados.md` com a fonte e as limitações. O arquivo `requirements.txt` lista os pacotes Python necessários. Os cadernos rodam num computador comum e sem internet; as células que abrem janelas ou pedem que você digite algo estão marcadas e devem ser rodadas no seu computador.

Hoje muita gente programa com a ajuda de um **assistente de programação** baseado em modelos de linguagem. Essas ferramentas aceleram muito o trabalho, mas produzem com a mesma facilidade código correto e código que roda sem erro e faz a coisa errada, e quem está começando é justamente quem tem mais dificuldade para perceber a diferença. Por isso cada capítulo tem uma caixa **Trabalhando com um assistente de programação**, com os testes que vale a pena escrever antes de pedir o código e os erros típicos daquele assunto. A regra é a mesma do livro inteiro: entenda o que o programa faz e teste antes de acreditar. E escreva você mesmo os programas dos primeiros capítulos: é digitando, errando e lendo as mensagens de erro que se aprende a programar.

## Avisos

Os programas do livro são exemplos para ensino. Os que mexem em arquivos (Capítulo 10) trabalham numa pasta de testes criada por eles mesmos; antes de usá-los nas suas pastas, leia o código e faça uma cópia de segurança. Os dados do mercado financeiro do Capítulo 13 servem para aprender a manipular séries de tempo; nada no livro é recomendação de investimento.

Esta é a versão 1.0, a primeira versão pública. Correções e sugestões são bem-vindas e podem ser enviadas como *issues* em <https://github.com/vnikoofard/python-pratico-livro>.
