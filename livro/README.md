# O livro: estrutura e convenções

Título: **Python Prático: programação por projetos para engenharia e ciências**
Autor: Vahid Nikoofard (DMFC, FAT, UERJ).

Público: estudantes de graduação em engenharia e ciências **sem experiência em programação**. Supõe-se
cálculo de uma variável e um pouco de álgebra linear (o Capítulo 7 usa derivadas e integrais; o 11,
matrizes; o 12, equações diferenciais, apresentadas no próprio texto). Nada de Python é suposto.

O livro nasceu das notas de um curso prático de Python (repositório `Python_pratico`, cópia em
`interno/notas_originais/`) e segue a ordem das notas: cada capítulo corresponde a um caderno, e os
conceitos da linguagem aparecem quando um projeto (um jogo, um aplicativo, uma análise) precisa deles.

O livro é construído com o **Jupyter Book 2** (MyST Markdown): a mesma fonte gera o site e o PDF. O
modelo visual e as convenções vêm do livro *Finança Quantitativa e Econofísica*, do mesmo autor.

## Organização dos arquivos

```
myst.yml               configuração: título, sumário (toc), numeração, exportação do PDF, site
capitulos/NN-assunto/  um capítulo por pasta (o número é o do capítulo)
  capitulo.md          texto do capítulo (fonte única, MyST)
  pratica.ipynb        caderno Jupyter da prática computacional (guardado sem saídas)
  gerar_figuras.py     regenera todas as figuras em figuras/
  figuras/             PNGs usados pelo capítulo
  programas/           programas completos do capítulo (.py), para rodar no terminal
  dados/               dados locais + LEIAME_dados.md (origem de cada arquivo), se houver
livro/
  index.md             página inicial do site (capa, números, cartões dos capítulos)
  prefacio.md          prefácio (entra no site e no PDF)
  referencias.bib      bibliografia comum a todos os capítulos
  estilo.css           visual do site (página inicial e detalhes dos capítulos)
  figuras/             capa.png e favicon.png
  latex/               modelo LaTeX do PDF (template.tex, template.yml, capa.pdf)
  python-pratico.pdf   o PDF gerado (fora do Git)
ferramentas/
  figura_capa.py       desenha a capa (PNG para o site, PDF para o livro)
  captura_tk.py        fotografa janelas Tkinter para as figuras (requer tela)
  construir_pdf.sh     gera livro/python-pratico.pdf
  corrigir_myst_tex.py corrige o jupyter-book 2.1.7 (código no PDF, legendas em português)
.github/workflows/     publicar.yml: site e PDF no GitHub Pages a cada push na main
interno/               notas de aula originais e material de trabalho (fora do Git)
```

## Construir o site e o PDF

```
python -m pip install -r requirements-livro.txt
jupyter book start                      # site local, com recarga automática
jupyter book build --html --execute     # site estático em _build/html, executando os cadernos
bash ferramentas/construir_pdf.sh       # PDF em livro/python-pratico.pdf
```

O PDF requer XeLaTeX, `latexmk` e o pacote `minted` (com o Pygments). Ele traz o prefácio e os
dezesseis capítulos; os cadernos ficam só no site.

## Convenções de escrita (para manter os capítulos consistentes)

**Cabeçalho e título.** O título, com o número do capítulo, fica no cabeçalho YAML, junto com o prefixo da
numeração de figuras, tabelas e equações. O capítulo não tem título `#`.

```
---
title: "2. Decisões e repetições: o jogo de adivinhar um número"
numbering:
  enumerator: "2.%s"
---
```

**Abertura.** Dois ou três parágrafos em prosa (de onde o capítulo parte, o que ele constrói, para onde
leva), seguidos da caixa `:::{important} Neste capítulo você vai aprender a:` com 4 ou 5 itens numerados.

**Seções.** O número faz parte do título, e o rótulo vem na linha de cima:

```
(sec-c02-2)=
## 2.2 Comparações e valores booleanos
```

Referência com o número por extenso dentro do link: `[Seção 2.2](#sec-c02-2)`. Ao inserir ou remover uma
seção, renumere os títulos seguintes e as referências a eles. Subseções: `### 2.2.1 ...` com rótulo
`(sec-c02-2-1)=`.

**Código no texto.** Blocos cercados com a linguagem: ` ```python ` para o código e ` ```text ` **só**
para a saída que ele imprime (no PDF, o bloco `text` sai num quadro com o rótulo "saída"). Toda saída
mostrada no texto foi obtida rodando o código. Blocos curtos (até ~25 linhas); um programa inteiro fica em
`programas/` e o texto mostra os trechos que importam, dizendo o nome do arquivo. Nomes de variáveis e
funções em português, sem acento (`numero_secreto`, `converter_temperatura`); palavras reservadas e
bibliotecas, como são. Código no meio da frase entre crases: `print()`, `for`.

**Figuras.**

```
:::{figure} figuras/figKK_nome.png
:label: fig-c02-3
:width: 70%

Legenda completa, em frase.
:::
```

e no texto `Figura [%s](#fig-c02-3)` (a palavra fica fora do link; o `%s` vira "2.3"). O título dentro da
imagem não leva "Fig. N". Janelas Tkinter são capturas reais (ferramentas/captura_tk.py), com largura
de 40% a 60%; gráficos, 80% a 100%.

**Tabelas.**

```
:::{table} Legenda.
:label: tab-c02-2

| ... | ... |
|-----|-----|
:::
```

e no texto `Tabela [%s](#tab-c02-2)`. Tabelas que o texto não cita podem ficar sem legenda e sem a diretiva.

**Equações.** `$$...$$` em linha própria; numeração automática. Para citar, `\label{eq-nome}` dentro da
equação e `([%s](#eq-nome))` no texto. Os rótulos valem para o livro inteiro: não repita um nome usado em
outro capítulo (use o prefixo do capítulo: `eq-c12-lorenz`).

**Citações.** `[@chave]` (entre parênteses) ou `@chave` (no texto), com as chaves de
`livro/referencias.bib`. Não escreva `@` nos comentários do `.bib`: o leitor de BibTeX do MyST os toma por
entradas. Só cite obras que existem, com dados conferidos.

**Caixas.** Usos fixos: `:::{tip} Ideia-chave`, `:::{important} Neste capítulo você vai aprender a:`,
`:::{note} Trabalhando com um assistente de programação` e `:::{warning} Erro comum` (para os erros que o
iniciante comete, com a mensagem do Python e a correção). Outros destaques são citações em bloco (`> ...`).

**Fim de cada capítulo**, nesta ordem:

1. `## N.k Prática computacional`: o que o caderno `pratica.ipynb` faz, as tarefas, e a caixa
   "Trabalhando com um assistente de programação" (testes a escrever antes de pedir o código e erros
   típicos dos assistentes naquele assunto). O texto não supõe uma ferramenta específica.
2. `## Resumo do capítulo`
3. `## Glossário`
4. `## Exercícios`: **Conceituais**, **Leia o código** (prever a saída sem rodar, achar o erro),
   **Computacionais (no caderno do capítulo)**.
5. `## Leituras recomendadas`: lista com chaves de citação e uma linha sobre cada obra.
6. `## Fontes dos dados e das figuras`

**O que não entra no livro.** Logística de disciplina (aulas, provas, "nesta semana", "hoje", "a gente
vai ver na próxima aula", pandemia). O texto fala com o leitor ("você"), em português do Brasil, sem
anglicismos desnecessários (o termo em inglês vai em itálico na primeira vez: *widget*, *loop* quando
for o nome usado na prática).

## Cadernos (`pratica.ipynb`)

* Primeira célula em Markdown: `# Capítulo N — Título: prática computacional`, a linha
  `*Python Prático · caderno do Capítulo N*`, o **Roteiro** numerado e a frase sobre os testes.
* Cada função vem com testes `assert` de resposta conhecida; perguntas ao leitor marcadas com ✍️.
* Guardado **sem saídas**. Roda de cima para baixo, sem internet e **sem tela**: o site é construído
  executando os cadernos num servidor sem monitor.
* Células que abrem janelas (`tk.Tk()`, `mainloop()`), pedem `input()`, acessam a internet ou tocam som
  levam a marca `skip-execution` nos metadados (`"metadata": {"tags": ["skip-execution"]}`) e um
  comentário na primeira linha: `# Abre uma janela: rode no seu computador.` A lógica do programa fica
  em funções testáveis, separadas da interface, e os testes rodam sem tela.
* Caminhos relativos à pasta do capítulo (`Path("dados")`); arquivos criados vão para `saidas/`.
