<p align="center">
  <a href="https://vnikoofard.github.io/python-pratico-livro/"><b>📖 Ler o livro no site</b></a>
  &nbsp;·&nbsp;
  <a href="https://vnikoofard.github.io/python-pratico-livro/python-pratico.pdf"><b>📄 Baixar o PDF</b></a>
</p>

<p align="center">
  <img src="livro/figuras/capa.png" alt="Capa do livro Python Prático" width="320">
</p>

# Python Prático

*Programação por projetos para engenharia e ciências*

**Vahid Nikoofard** · Departamento de Matemática, Física e Computação, Faculdade de Tecnologia, UERJ · Versão 1.0

Este livro ensina a programar em Python para quem nunca programou, a partir de projetos: jogos, aplicativos com janelas, cálculo simbólico e numérico, imagens, dados do mercado financeiro e aprendizado de máquina. Cada conceito da linguagem aparece quando um projeto precisa dele. Todo capítulo tem o programa completo e um caderno Jupyter que roda sem internet, com testes de resposta conhecida.

O livro pode ser lido [no site](https://vnikoofard.github.io/python-pratico-livro/), com os cadernos já executados, ou [em PDF](https://vnikoofard.github.io/python-pratico-livro/python-pratico.pdf). Ele nasceu das notas do curso [Python_pratico](https://github.com/vnikoofard/Python_pratico).

## Conteúdo

| Parte | Capítulo | Pasta |
|---|---|---|
| I. Primeiros programas: janelas e jogos | 1. Primeiros passos e a primeira janela com Tkinter | [`capitulos/01-primeiros-passos/`](capitulos/01-primeiros-passos/) |
|  | 2. Decisões e repetições: o jogo de adivinhar um número | [`capitulos/02-adivinhar-um-numero/`](capitulos/02-adivinhar-um-numero/) |
|  | 3. Funções e o Tkinter em ação | [`capitulos/03-funcoes/`](capitulos/03-funcoes/) |
|  | 4. Eventos de mouse e teclado e caixas de alerta | [`capitulos/04-eventos/`](capitulos/04-eventos/) |
|  | 5. Aplicativo: conversor de temperatura | [`capitulos/05-conversor-de-temperatura/`](capitulos/05-conversor-de-temperatura/) |
|  | 6. Laços com while: o jogo O Reino dos Dragões | [`capitulos/06-reino-dos-dragoes/`](capitulos/06-reino-dos-dragoes/) |
| II. Matemática, dados e arquivos | 7. Cálculo diferencial e integral com SymPy | [`capitulos/07-sympy/`](capitulos/07-sympy/) |
|  | 8. Dicionários e JSON: uma agenda telefônica | [`capitulos/08-agenda-telefonica/`](capitulos/08-agenda-telefonica/) |
|  | 9. Aplicativo: uma calculadora com Tkinter | [`capitulos/09-calculadora/`](capitulos/09-calculadora/) |
|  | 10. Arquivos e pastas: organizando o computador | [`capitulos/10-arquivos-e-pastas/`](capitulos/10-arquivos-e-pastas/) |
| III. Computação científica | 11. NumPy e processamento de imagens | [`capitulos/11-numpy-e-imagens/`](capitulos/11-numpy-e-imagens/) |
|  | 12. Cálculo numérico: integração, equações diferenciais e caos | [`capitulos/12-calculo-numerico/`](capitulos/12-calculo-numerico/) |
| IV. Ciência de dados | 13. Pandas e dados do mercado financeiro | [`capitulos/13-dados-de-mercado/`](capitulos/13-dados-de-mercado/) |
|  | 14. Ciência de dados: um estudo de caso | [`capitulos/14-ciencia-de-dados/`](capitulos/14-ciencia-de-dados/) |
| V. Programas maiores | 15. Programação orientada a objetos | [`capitulos/15-orientacao-a-objetos/`](capitulos/15-orientacao-a-objetos/) |
|  | 16. O Jogo da Vida: autômatos celulares | [`capitulos/16-jogo-da-vida/`](capitulos/16-jogo-da-vida/) |


## Organização do repositório

```
capitulos/NN-assunto/   um capítulo por pasta (por exemplo, capitulos/02-adivinhar-um-numero/)
  capitulo.md           texto do capítulo (fonte)
  pratica.ipynb         caderno da prática computacional
  gerar_figuras.py      regenera as figuras do capítulo
  figuras/              figuras usadas no texto
  programas/            programas completos, para rodar no terminal
  dados/                dados locais e LEIAME_dados.md (origem e limitações de cada arquivo)
livro/                  página inicial, prefácio, bibliografia, estilo do site, capa e
                        modelo LaTeX; o PDF gerado fica aqui
ferramentas/            capa, capturas de janelas, construção do PDF e correções do Jupyter Book
myst.yml                configuração do livro (sumário, numeração, site e PDF)
```

## Como rodar os cadernos e os programas

Requer Python 3.10 ou mais novo, com o Tkinter (já vem no Python do python.org para Windows e macOS; no Linux, `sudo apt install python3-tk`). Os cadernos rodam num computador comum e sem internet.

```bash
git clone https://github.com/vnikoofard/python-pratico-livro.git
cd python-pratico-livro
python -m pip install -r requirements.txt
jupyter lab
```

Abra o `pratica.ipynb` a partir da pasta do capítulo, porque os caminhos dos dados são relativos a ela. Os programas completos rodam no terminal, a partir da pasta do capítulo: por exemplo, `python programas/adivinhar.py`.

## Como construir o site e o PDF

O livro é construído com o [Jupyter Book 2](https://jupyterbook.org) (MyST Markdown): a mesma fonte gera o site e o PDF. O PDF requer também XeLaTeX e `latexmk`.

```bash
python -m pip install -r requirements-livro.txt
jupyter book build --html --execute
bash ferramentas/construir_pdf.sh
```

A cada push na branch `main`, o workflow `.github/workflows/publicar.yml` constrói os dois e publica o site no GitHub Pages. As convenções de escrita estão em [`livro/README.md`](livro/README.md).

## Licença

- **Texto e figuras:** [Creative Commons Atribuição-NãoComercial-CompartilhaIgual 4.0 Internacional (CC BY-NC-SA 4.0)](LICENSE-CONTEUDO.txt).
- **Código** (cadernos, programas, `gerar_figuras.py`, `ferramentas/`, `latex/`): [licença MIT](LICENSE-CODIGO.txt).
- **Dados:** os termos de cada fonte, descritos nos arquivos `LEIAME_dados.md`.

Detalhes em [`LICENSE.md`](LICENSE.md).

## Como citar

> NIKOOFARD, Vahid. *Python Prático: programação por projetos para engenharia e ciências*. Versão 1.0. Rio de Janeiro: UERJ, 2026.

O GitHub mostra a citação em outros formatos no botão "Cite this repository" (arquivo [`CITATION.cff`](CITATION.cff)).

## Correções e sugestões

São bem-vindas: abra uma *issue* indicando o capítulo, a seção e o trecho.
