---
title: "10. Arquivos e pastas: organizando o computador"
numbering:
  enumerator: "10.%s"
---

No Capítulo 8 você abriu, leu e escreveu arquivos com `open` e `with`. Trabalhar com arquivos, porém, vai além do conteúdo deles. Quantas vezes você já copiou um arquivo para outra pasta, renomeou um *download* com um nome sem sentido ou passou meia hora arrumando uma pasta cheia de PDFs, fotos e planilhas misturados? São operações sobre o arquivo **inteiro**, e não sobre o que está dentro dele. Neste capítulo você vai fazer o Python executá-las por você.

O capítulo começa pelas perguntas básicas: em que pasta o programa está e como escrever o endereço de um arquivo de um jeito que funcione no Windows, no Linux e no macOS. Depois vêm as operações (listar, criar, copiar, mover, renomear e excluir), com os módulos `os`, `shutil` e `pathlib`, que já vêm com o Python. Um tipo novo de coleção, o **conjunto** (`set`), aparece no caminho, porque o projeto precisa dele. O projeto é um **organizador de pastas**: um programa que pega uma pasta bagunçada e põe cada arquivo numa subpasta com o nome do seu tipo (`pdf/`, `jpg/`, `txt/`).

Programas que movem e apagam arquivos podem causar estragos de verdade, e por isso o capítulo inteiro segue uma regra: **todos os exemplos trabalham numa pasta de testes criada pelo próprio código**, dentro de `saidas/`, nunca nas suas pastas reais. O organizador também tem um modo de simulação, que só mostra o que faria, e nunca escreve um arquivo por cima de outro.

:::{important} Neste capítulo você vai aprender a:
1. descobrir a pasta de trabalho do programa e distinguir caminhos absolutos de relativos;
2. montar e examinar caminhos com `pathlib`, de um jeito que funciona em qualquer sistema operacional;
3. listar, criar, copiar, mover, renomear e excluir arquivos e pastas com `os`, `shutil` e `pathlib`, sabendo o que acontece quando o destino já existe;
4. usar conjuntos (`set`) para eliminar repetições e comparar coleções;
5. escrever um organizador de pastas seguro: com simulação, sem sobrescrever arquivos e restrito a uma pasta de testes.
:::

(sec-c10-1)=
## 10.1 Onde estou? A pasta de trabalho

Os arquivos de um computador ficam numa **árvore de pastas** (a palavra técnica para pasta é **diretório**). No Linux e no macOS, a árvore começa na raiz `/`; no Windows, cada disco tem a sua raiz, como `C:\`. Cada programa em execução tem uma **pasta de trabalho** (*current working directory*): é a partir dela que o Python procura os arquivos quando você escreve só o nome, como `open("dados.csv")`. O módulo `os` (de *operating system*, sistema operacional) informa qual é ela:

```python
import os
print(os.getcwd())    # cwd: current working directory
```

```text
/home/ana/python-pratico/capitulos/10-arquivos-e-pastas
```

No seu computador o resultado será outro (aqui, o de uma usuária fictícia, `ana`). Quando você abre um caderno Jupyter, a pasta de trabalho é a pasta do caderno; quando roda `python programa.py` no terminal, é a pasta em que o terminal estava. O endereço acima é um **caminho absoluto**: começa na raiz e diz todas as pastas até o destino. Um **caminho relativo**, como `saidas/laboratorio/notas.txt`, começa na pasta de trabalho. A Figura [%s](#fig-c10-1) mostra os dois. Caminhos relativos são mais curtos e continuam funcionando quando a pasta do projeto é copiada para outro computador; por isso os programas deste livro os usam.

:::{figure} figuras/fig01_caminhos.png
:label: fig-c10-1
:width: 85%

Parte de uma árvore de pastas (ilustrativo). O caminho absoluto de `notas.txt` começa na raiz `/`; o relativo começa na pasta de trabalho, aqui a pasta do capítulo.
:::

A função `os.chdir(caminho)` (*change directory*) muda a pasta de trabalho. As notas originais a usavam para "entrar" em outras pastas do computador, mas isso tem um efeito colateral perigoso: **todos** os caminhos relativos do programa passam a apontar para outro lugar, inclusive os de partes do código que não sabem da mudança. Neste livro a pasta de trabalho nunca é mudada; quando um arquivo está em outra pasta, escrevemos o caminho até ele.

(sec-c10-2)=
## 10.2 Caminhos com `pathlib`

O Windows separa as pastas com a barra invertida (`C:\Users\ana\Documentos`), e o Linux e o macOS, com a barra comum (`/home/ana/Documentos`). Um programa que monta caminhos colando textos com `"/"` ou `"\\"` funciona num sistema e quebra no outro. O módulo `pathlib` resolve isso com um tipo próprio para caminhos, o `Path`. O operador `/` entre um `Path` e um texto junta as partes com o separador certo para o sistema em que o programa está rodando:

```python
from pathlib import Path
arquivo = Path("saidas") / "laboratorio" / "relatorio.final.pdf"
print(arquivo)
print(arquivo.name, arquivo.stem, arquivo.suffix, sep=" | ")
print(arquivo.parent)
print(arquivo.parts)
```

```text
saidas/laboratorio/relatorio.final.pdf
relatorio.final.pdf | relatorio.final | .pdf
saidas/laboratorio
('saidas', 'laboratorio', 'relatorio.final.pdf')
```

No Windows, a primeira linha sairia com barras invertidas, sem nenhuma mudança no código. O `Path` sabe dividir o caminho: `name` é o nome do arquivo, `stem` é o nome sem a extensão, `suffix` é a extensão (só a última, com o ponto), `parent` é a pasta que o contém e `parts` é a tupla de todas as partes. Criar um `Path` não cria arquivo nenhum: é só um endereço, e o método `exists()` responderia `False`, porque por enquanto não há nada lá. `Path.cwd()` devolve a pasta de trabalho, como `os.getcwd()`.

:::{table} As mesmas tarefas com `os` e com `pathlib`.
:label: tab-c10-os-pathlib

| Tarefa | `os` e `os.path` | `pathlib` |
|---|---|---|
| pasta de trabalho | `os.getcwd()` | `Path.cwd()` |
| juntar partes de um caminho | `os.path.join("a", "b.txt")` | `Path("a") / "b.txt"` |
| o caminho existe? | `os.path.exists(c)` | `c.exists()` |
| é arquivo? é pasta? | `os.path.isfile(c)`, `os.path.isdir(c)` | `c.is_file()`, `c.is_dir()` |
| nome e extensão | `os.path.basename(c)`, `os.path.splitext(c)` | `c.name`, `c.stem`, `c.suffix` |
| listar uma pasta | `os.listdir(c)` (lista de nomes) | `c.iterdir()` (caminhos completos) |
| criar pasta | `os.mkdir(c)`, `os.makedirs(c)` | `c.mkdir()`, `c.mkdir(parents=True)` |
:::

A Tabela [%s](#tab-c10-os-pathlib) mostra que os dois módulos fazem as mesmas coisas. O `os` é mais antigo e aparece em muito código que você vai encontrar (inclusive nas notas que deram origem a este capítulo); o `pathlib` é mais recente e mais fácil de ler. Todas as funções de `os` e `shutil` aceitam um `Path` no lugar de um texto.

:::{warning} Erro comum
Montar caminhos do Windows colando textos com a barra invertida, como faziam as notas originais:

```python
import os
pasta = os.getcwd()
destino = pasta + '\' + "pdf"
```

```text
    destino = pasta + '\' + "pdf"
                      ^
SyntaxError: unterminated string literal (detected at line 3)
```

Dentro de um texto, a barra invertida inicia uma **sequência de escape** (como `\n`, a quebra de linha), e `\'` significa "um apóstrofo dentro do texto": o texto não termina onde você pensava. Pelo mesmo motivo, `"C:\Users\ana"` dá `SyntaxError: (unicode error)`, porque `\U` inicia outro escape. As correções, da melhor para a pior: use `Path(pasta) / "pdf"`; ou `os.path.join(pasta, "pdf")`; ou, se precisar mesmo escrever um caminho do Windows, um texto cru, `r"C:\Users\ana"`, em que a barra invertida não é especial.
:::

(sec-c10-3)=
## 10.3 Uma pasta de testes

Antes de copiar, mover e apagar, precisamos de arquivos com que fazer isso. As notas originais faziam os exemplos na Área de Trabalho e na pasta das aulas, ao lado de arquivos reais; aqui vamos criar uma pasta só para isso, `saidas/laboratorio`, dentro da pasta do capítulo, e enchê-la de arquivos de mentira: textos curtos com extensões variadas.

```python
LAB = Path("saidas") / "laboratorio"
LAB.mkdir(parents=True, exist_ok=True)
for nome in ["relatorio.pdf", "foto_praia.jpg", "notas.txt", "dados.csv", "LEIAME"]:
    (LAB / nome).write_text(f"conteúdo de teste de {nome}\n", encoding="utf-8")
(LAB / "fotos").mkdir(exist_ok=True)
print(sorted(os.listdir(LAB)))
```

```text
['LEIAME', 'dados.csv', 'foto_praia.jpg', 'fotos', 'notas.txt', 'relatorio.pdf']
```

O método `mkdir` cria a pasta. Com `parents=True`, cria também as pastas do caminho que ainda não existem (aqui, `saidas`); com `exist_ok=True`, não reclama se a pasta já existe, e o código pode ser rodado várias vezes. O método `write_text` é um atalho para o `with open(..., "w") as f: f.write(...)` do Capítulo 8: abre, escreve e fecha o arquivo numa linha só. Os arquivos não são um PDF ou uma foto de verdade (o conteúdo é só um texto), mas para o sistema operacional o que conta como tipo é a extensão, e é com ela que vamos trabalhar. A função `sorted` ordena a lista, porque `os.listdir` devolve os nomes numa ordem que depende do sistema.

> **Regra de segurança deste capítulo.** Experimente tudo primeiro na pasta de testes. Os comandos que copiam, movem e principalmente os que apagam fazem exatamente o que você mandar, sem pedir confirmação, e um caminho errado numa pasta real pode custar arquivos que não voltam. Só aponte um programa para uma pasta de verdade depois de testá-lo, de rodá-lo em modo de simulação e de ter uma cópia de segurança dela.

:::{warning} Erro comum
Criar uma pasta que já existe:

```python
os.mkdir("saidas/laboratorio/fotos")
```

```text
FileExistsError: [Errno 17] File exists: 'saidas/laboratorio/fotos'
```

Isso acontece sempre que um programa que cria pastas roda pela segunda vez. Use `Path(...).mkdir(exist_ok=True)` (ou `os.makedirs(caminho, exist_ok=True)`), ou confira antes com `exists()`. As notas originais tentavam conferir com `os.path.exists(f'di/{extension}')`, mas `di` estava dentro do texto, e não como variável: o teste procurava uma pasta chamada literalmente `di` e dava sempre falso.
:::

(sec-c10-4)=
## 10.4 Listar o conteúdo de uma pasta

`os.listdir(pasta)` devolve uma lista com os **nomes** do que há na pasta; `pasta.iterdir()` devolve os **caminhos** completos, como objetos `Path`. Para separar arquivos de pastas, perguntamos a cada caminho o que ele é:

```python
arquivos = []
pastas = []
for item in sorted(LAB.iterdir()):
    if item.is_file():
        arquivos.append(item.name)
    elif item.is_dir():
        pastas.append(item.name)
print(arquivos)
print(pastas)
```

```text
['LEIAME', 'dados.csv', 'foto_praia.jpg', 'notas.txt', 'relatorio.pdf']
['fotos']
```

Um nome sem extensão nem sempre é uma pasta (o `LEIAME` é um arquivo), e um nome com ponto pode ser uma pasta: só `is_file()` e `is_dir()` dizem a verdade. Há uma armadilha ao fazer a mesma coisa com `os`. Como `os.listdir` devolve só os nomes, `os.path.isfile(nome)` procura o arquivo **na pasta de trabalho**, e não na pasta listada:

```python
nomes = sorted(os.listdir(LAB))
print([n for n in nomes if os.path.isfile(n)])
print([n for n in nomes if os.path.isfile(os.path.join(LAB, n))])
```

```text
[]
['LEIAME', 'dados.csv', 'foto_praia.jpg', 'notas.txt', 'relatorio.pdf']
```

A primeira lista sai vazia, sem nenhuma mensagem de erro. As notas originais não tinham esse problema porque mudavam antes a pasta de trabalho com `os.chdir`; com `iterdir`, que já devolve o caminho completo, ele não existe.

Para pegar só os arquivos com um padrão no nome, o método `glob` aceita o curinga `*`, que significa "qualquer sequência de caracteres": `LAB.glob("*.txt")` devolve os caminhos terminados em `.txt` (aqui, só `notas.txt`), e `LAB.glob("foto*")`, tudo o que começa com `foto`, inclusive a pasta `fotos`.

(sec-c10-5)=
## 10.5 Copiar, mover, renomear e excluir

O módulo `shutil` (*shell utilities*) faz as operações que você faria com o gerenciador de arquivos. A Figura [%s](#fig-c10-2) resume as três principais.

:::{figure} figuras/fig02_operacoes.png
:label: fig-c10-2
:width: 95%

Copiar, mover e renomear (ilustrativo). Copiar mantém o original; mover o tira do lugar; mover para um novo nome na mesma pasta é renomear.
:::

**Copiar.** `shutil.copy(origem, destino)` copia um arquivo. Se o destino é uma pasta, a cópia vai para dentro dela com o mesmo nome; se é um nome de arquivo, a cópia ganha esse nome. Para copiar uma pasta inteira, com tudo o que há dentro, use `shutil.copytree`. As funções devolvem o caminho do que foi criado:

```python
import shutil
print(shutil.copy(LAB / "notas.txt", LAB / "fotos"))
print(shutil.copy(LAB / "notas.txt", LAB / "notas_copia.txt"))
print(shutil.copytree(LAB / "fotos", LAB / "fotos_backup"))
```

```text
saidas/laboratorio/fotos/notas.txt
saidas/laboratorio/notas_copia.txt
saidas/laboratorio/fotos_backup
```

**Mover e renomear.** `shutil.move(origem, destino)` é o "recortar e colar": o arquivo (ou a pasta) sai da origem e aparece no destino. Se o destino é um nome novo na mesma pasta, mover é o mesmo que **renomear**; o `Path` também tem o método `rename`:

```python
print(shutil.move(LAB / "notas_copia.txt", LAB / "fotos_backup"))
print(shutil.move(LAB / "dados.csv", LAB / "medidas.csv"))
print((LAB / "LEIAME").rename(LAB / "LEIAME.txt"))
print(sorted(os.listdir(LAB)))
```

```text
saidas/laboratorio/fotos_backup/notas_copia.txt
saidas/laboratorio/medidas.csv
saidas/laboratorio/LEIAME.txt
['LEIAME.txt', 'foto_praia.jpg', 'fotos', 'fotos_backup', 'medidas.csv', 'notas.txt', 'relatorio.pdf']
```

**Quando o destino já existe.** Esse é o ponto em que as operações mais surpreendem, porque várias delas **substituem sem avisar**. Veja a cópia de um arquivo sobre outro:

```python
(LAB / "a.txt").write_text("versão nova", encoding="utf-8")
(LAB / "b.txt").write_text("versão antiga", encoding="utf-8")
shutil.copy(LAB / "a.txt", LAB / "b.txt")
print((LAB / "b.txt").read_text(encoding="utf-8"))
```

```text
versão nova
```

A versão antiga de `b.txt` sumiu, sem mensagem. A Tabela [%s](#tab-c10-destino) resume o comportamento de cada operação; o organizador da [Seção 10.7](#sec-c10-7) vai precisar dela.

:::{table} O que cada operação faz quando o destino já existe (testado no Linux; as diferenças do Windows estão indicadas).
:label: tab-c10-destino

| Operação | Função | Se o destino já existe |
|---|---|---|
| copiar arquivo | `shutil.copy(origem, destino)` | substitui sem aviso |
| copiar pasta | `shutil.copytree(origem, destino)` | `FileExistsError` |
| mover para dentro de uma pasta | `shutil.move(origem, pasta)` | `shutil.Error` se a pasta já tem um item com o mesmo nome |
| mover para um nome de arquivo | `shutil.move(origem, novo_nome)` | substitui sem aviso |
| renomear | `Path(origem).rename(novo_nome)` | Linux e macOS: substitui sem aviso; Windows: `FileExistsError` |
| criar pasta | `Path(c).mkdir()` | `FileExistsError`, a não ser com `exist_ok=True` |
:::

**Excluir.** Um arquivo é apagado com `os.remove(caminho)` ou `Path(caminho).unlink()`; uma pasta vazia, com `os.rmdir` ou `Path.rmdir`; uma pasta com tudo o que tem dentro, com `shutil.rmtree` (*remove tree*, remover a árvore). O `os.rmdir` recusa uma pasta que não está vazia (`OSError: [Errno 39] Directory not empty`), como proteção; o `shutil.rmtree` não tem proteção nenhuma.

```python
(LAB / "a.txt").unlink()
os.remove(LAB / "b.txt")
shutil.rmtree(LAB / "fotos_backup")
print(sorted(os.listdir(LAB)))
```

```text
['LEIAME.txt', 'foto_praia.jpg', 'fotos', 'medidas.csv', 'notas.txt', 'relatorio.pdf']
```

:::{warning} Erro comum
Achar que o que o Python apaga vai para a lixeira. **Não vai.** `os.remove`, `Path.unlink`, `os.rmdir` e `shutil.rmtree` apagam **definitivamente**: não há lixeira, não há "desfazer", e o arquivo não aparece em lugar nenhum depois. Se você tentar ler o `a.txt` apagado acima com `(LAB / "a.txt").read_text()`, a única resposta é

```text
FileNotFoundError: [Errno 2] No such file or directory: 'saidas/laboratorio/a.txt'
```

O `shutil.rmtree` é o mais perigoso: um caminho errado (uma variável vazia, uma barra a mais) pode apagar uma pasta inteira de trabalho em menos de um segundo. Antes de qualquer exclusão num programa seu, **imprima o caminho** que vai ser apagado e confira; prefira mover para uma pasta de "descartados" em vez de apagar; e, se quiser mandar para a lixeira, use o pacote `send2trash`, que não vem com o Python e precisa ser instalado [@sweigart2019].
:::

(sec-c10-6)=
## 10.6 Conjuntos: coleções sem repetição

O organizador vai precisar responder à pergunta "que tipos de arquivo existem nesta pasta?". Fazendo uma lista com a extensão de cada arquivo, os tipos aparecem repetidos:

```python
nomes = ["aula_2.ipynb", "aula_3.ipynb", "conversor.py", "phonebook.json", "aula_4.ipynb"]
extensoes = [Path(n).suffix for n in nomes]
print(extensoes)
```

```text
['.ipynb', '.ipynb', '.py', '.json', '.ipynb']
```

Um **conjunto** (`set`) é uma coleção que, como o conjunto da matemática, não tem elementos repetidos. A função `set` transforma a lista num conjunto, e as repetições desaparecem:

```python
tipos = set(extensoes)
print(len(tipos))
print(".py" in tipos, ".pdf" in tipos)
print(sorted(tipos))
```

```text
3
True False
['.ipynb', '.json', '.py']
```

Um conjunto também se escreve com chaves, como `{".pdf", ".jpg"}` (mas `{}` sozinho é um dicionário vazio; o conjunto vazio é `set()`). Ele **não tem ordem**: a ordem em que os elementos aparecem ao imprimir um conjunto de textos pode mudar de uma execução para outra, e por isso usamos `sorted` para mostrá-los. O método `add` acrescenta um elemento (e não faz nada se ele já estiver lá), e o operador `in` responde muito rápido se um elemento pertence ao conjunto, mesmo em conjuntos enormes. Os operadores da Figura [%s](#fig-c10-3) fazem a interseção (`&`), a união (`|`) e a diferença (`-`), com o mesmo sentido da matemática.

:::{figure} figuras/fig03_conjuntos.png
:label: fig-c10-3
:width: 80%

Interseção, união e diferença de dois conjuntos de extensões (ilustrativo).
:::

:::{warning} Erro comum
Pedir um elemento de um conjunto pela posição, como numa lista:

```python
tipos[0]
```

```text
TypeError: 'set' object is not subscriptable
```

Como o conjunto não tem ordem, não existe "o primeiro elemento". Percorra o conjunto com `for tipo in tipos:` ou, se precisar de posições, transforme-o numa lista ordenada: `sorted(tipos)[0]`.
:::

(sec-c10-7)=
## 10.7 O organizador de pastas

(sec-c10-7-1)=
### 10.7.1 A ideia e os problemas da primeira versão

O organizador põe cada arquivo de uma pasta numa subpasta com o nome da sua extensão: `relatorio.pdf` vai para `pdf/`, `notas.txt` para `txt/`. A versão das notas originais seguia quatro passos: (1) listar os arquivos da pasta de trabalho; (2) tirar a extensão de cada um com `nome.split('.')[1]`; (3) criar, com `set`, uma pasta para cada extensão diferente; (4) mover cada arquivo para a pasta da sua extensão. Os passos estão certos, mas a versão tinha cinco problemas: trabalhava na pasta de trabalho, qualquer que fosse ela; montava os caminhos com `'\'` (o Erro comum da [Seção 10.2](#sec-c10-2)); a verificação de pasta existente nunca funcionava (o Erro comum da [Seção 10.3](#sec-c10-3)); movia os arquivos sem mostrar antes o que ia fazer; e o `split` falhava em nomes comuns:

```python
for nome in ["relatorio.pdf", "backup.tar.gz", "foto.JPG", "LEIAME"]:
    print(nome.split("."))
```

```text
['relatorio', 'pdf']
['backup', 'tar', 'gz']
['foto', 'JPG']
['LEIAME']
```

Com `[1]`, o `backup.tar.gz` iria para a pasta `tar`, o `foto.JPG` para uma pasta `JPG` separada da `jpg`, e o `LEIAME`, que não tem extensão, derrubaria o programa com `IndexError: list index out of range`. A versão nova, em `programas/organizador.py`, corrige todos esses pontos. Ela é feita de funções pequenas, cada uma testável sozinha.

(sec-c10-7-2)=
### 10.7.2 Uma função para cada passo

**O nome da pasta.** A extensão vem do `suffix` (a última extensão), em minúsculas e sem o ponto; arquivos sem extensão vão para `sem_extensao`:

```python
def nome_da_pasta(arquivo):
    return arquivo.suffix.lower().lstrip(".") or "sem_extensao"
```

O `or` aqui aproveita uma regra do Python: um texto vazio conta como falso, e `"" or "sem_extensao"` vale `"sem_extensao"`.

```python
for nome in ["relatorio.pdf", "backup.tar.gz", "foto.JPG", "LEIAME"]:
    print(f"{nome:15} {Path(nome).suffix!r:8} {nome_da_pasta(Path(nome))}")
```

```text
relatorio.pdf   '.pdf'   pdf
backup.tar.gz   '.gz'    gz
foto.JPG        '.JPG'   jpg
LEIAME          ''       sem_extensao
```

**Nunca sobrescrever.** Pela Tabela [%s](#tab-c10-destino), mover um arquivo para um nome que já existe pode apagar o arquivo que estava lá. A função `destino_livre` recebe o destino desejado e, se ele já existe, procura `nome (1).ext`, `nome (2).ext` e assim por diante, como fazem os gerenciadores de arquivos:

```python
def destino_livre(destino):
    livre = destino
    n = 1
    while livre.exists():
        livre = destino.with_name(f"{destino.stem} ({n}){destino.suffix}")
        n += 1
    return livre
```

O método `with_name` devolve o mesmo caminho com outro nome de arquivo. Na pasta de testes, onde `relatorio.pdf` existe e `inexistente.pdf` não:

```python
print(destino_livre(LAB / "relatorio.pdf"))
print(destino_livre(LAB / "inexistente.pdf"))
```

```text
saidas/laboratorio/relatorio (1).pdf
saidas/laboratorio/inexistente.pdf
```

**Planejar antes de agir.** A função `planejar` não move nada: ela devolve uma lista de pares (origem, destino), um para cada arquivo da pasta. Arquivos ocultos (cujo nome começa com ponto, como `.config`) e subpastas ficam onde estão.

```python
def planejar(pasta):
    plano = []
    for arquivo in sorted(pasta.iterdir()):
        if arquivo.is_file() and not arquivo.name.startswith("."):
            destino = pasta / nome_da_pasta(arquivo) / arquivo.name
            plano.append((arquivo, destino_livre(destino)))
    return plano
```

**Executar, ou só simular.** A função `executar` percorre o plano. Com `simular=True`, que é o padrão, ela só imprime o que faria; com `simular=False`, cria a pasta de destino (se preciso), confere de novo se o destino está livre e move o arquivo:

```python
def executar(plano, simular=True):
    for origem, destino in plano:
        if simular:
            print(f"[simulação] {origem.name:22} -> {destino.parent.name}/{destino.name}")
        else:
            destino.parent.mkdir(exist_ok=True)
            destino = destino_livre(destino)   # confere de novo na hora de mover
            shutil.move(origem, destino)
            print(f"movido:     {origem.name:22} -> {destino.parent.name}/{destino.name}")
```

Separar o **plano** da **execução** é o que torna o programa seguro: você vê a lista inteira do que vai acontecer antes que qualquer arquivo saia do lugar, e o plano pode ser testado sem mover nada.

**Restringir a pasta.** A última proteção é a função `conferir_pasta`, que levanta `ValueError` se lhe pedirem uma pasta fora de `saidas/`. Ela usa dois métodos do `Path`: `resolve()`, que transforma o caminho em absoluto, e `is_relative_to(outro)`, que diz se ele está dentro de `outro`.

(sec-c10-7-3)=
### 10.7.3 Rodando o organizador

A parte principal do programa cria a pasta de testes com dez arquivos de mentira, confere a pasta, monta o plano e o executa. Ela decide entre simular e executar pela linha de comando: a lista `sys.argv`, do módulo `sys`, contém as palavras digitadas depois de `python` no terminal. Sem a palavra `--executar`, o programa só simula:

```python
if __name__ == "__main__":
    simular = "--executar" not in sys.argv
    pasta = criar_pasta_de_testes()
    conferir_pasta(pasta)
    print(f"Pasta: {pasta.relative_to(CAPITULO)}")
    executar(planejar(pasta), simular)
    if simular:
        print("Nada foi movido. Para mover de verdade: python organizador.py --executar")
```

Rodando `python organizador.py` dentro da pasta `programas/`:

```text
Pasta: saidas/laboratorio
[simulação] LEIAME                 -> sem_extensao/LEIAME
[simulação] artigo.PDF             -> pdf/artigo.PDF
[simulação] calculadora.py         -> py/calculadora.py
[simulação] dados.csv              -> csv/dados.csv
[simulação] foto_bolo.jpg          -> jpg/foto_bolo.jpg
[simulação] foto_praia.jpg         -> jpg/foto_praia.jpg
[simulação] lista_de_compras.txt   -> txt/lista_de_compras.txt
[simulação] musica.mp3             -> mp3/musica.mp3
[simulação] notas.txt              -> txt/notas.txt
[simulação] relatorio.pdf          -> pdf/relatorio.pdf
Nada foi movido. Para mover de verdade: python organizador.py --executar
```

Conferido o plano, `python organizador.py --executar` move os arquivos. A Figura [%s](#fig-c10-4) mostra a pasta antes e depois. Rodando `--executar` uma segunda vez, o programa cria de novo os dez arquivos na pasta de testes; agora os destinos já estão ocupados, e os arquivos novos ganham um número em vez de apagar os antigos (as duas últimas linhas da saída):

```text
movido:     notas.txt              -> txt/notas (1).txt
movido:     relatorio.pdf          -> pdf/relatorio (1).pdf
```

:::{figure} figuras/fig04_organizador.png
:label: fig-c10-4
:width: 80%

A pasta de testes antes e depois do organizador. Cada arquivo foi para a pasta da sua extensão, em minúsculas (`artigo.PDF` foi para `pdf/`); o `LEIAME`, sem extensão, foi para `sem_extensao/`.
:::

:::{tip} Ideia-chave
Um programa que mexe em arquivos deve, nesta ordem: **planejar** (montar a lista do que vai fazer), **mostrar** o plano, e só então **executar**, sem nunca escrever por cima do que já existe. O modo de simulação custa poucas linhas e evita a maior parte dos desastres.
:::

(sec-c10-8)=
## 10.8 Prática computacional

O caderno deste capítulo (`pratica.ipynb`) cria a sua própria pasta de testes em `saidas/laboratorio` (e a apaga e recria a cada execução, sempre conferindo que ela está dentro de `saidas/`). As tarefas:

1. **Caminhos:** examinar caminhos com `Path` e montar caminhos de forma portátil.
2. **Listar:** separar arquivos e pastas e contar os arquivos de cada tipo com um dicionário.
3. **Copiar, mover, renomear e excluir** na pasta de testes, conferindo cada operação com `assert`.
4. **Conjuntos:** extensões sem repetição e operações de conjuntos.
5. **O organizador:** `nome_da_pasta`, `destino_livre`, `planejar` e `executar`, testados com uma pasta nova a cada teste; verificar que nenhum arquivo se perde e que rodar duas vezes não sobrescreve nada.
6. **Desfazer:** escrever a função que devolve os arquivos à pasta original.

:::{note} Trabalhando com um assistente de programação
Programas que mexem em arquivos são justamente aqueles em que um erro do assistente custa caro. **Escreva os testes antes de aceitar o código** e rode-os só na pasta de testes: (i) o número total de arquivos é o mesmo antes e depois; (ii) o conteúdo de cada arquivo continua igual; (iii) rodar duas vezes não apaga nada; (iv) no modo de simulação, nenhum arquivo muda de lugar; (v) a função recusa uma pasta fora de `saidas/`. Erros típicos dos assistentes neste assunto: usar `os.chdir` e esquecer de voltar; montar caminhos com `+` e `"/"`; tirar a extensão com `split(".")[1]`; usar `shutil.move` ou `os.rename` sem conferir se o destino existe; e sugerir `shutil.rmtree` para "limpar" uma pasta sem mostrar antes qual pasta é. Nunca rode um código desses, seu ou do assistente, na sua pasta de *downloads* antes de testá-lo.
:::

## Resumo do capítulo

1. Todo programa tem uma pasta de trabalho (`os.getcwd()`, `Path.cwd()`); caminhos relativos partem dela, e caminhos absolutos partem da raiz. Evite mudar a pasta de trabalho com `os.chdir`.
2. Monte caminhos com `pathlib`: `Path("a") / "b.txt"` funciona em qualquer sistema. Um `Path` sabe o seu `name`, `stem`, `suffix` e `parent`. Nunca cole caminhos com `'\'`.
3. `iterdir` lista uma pasta, `is_file`/`is_dir` dizem o que é cada item e `glob` filtra por padrão de nome. Cuidado: `os.listdir` devolve só nomes, que `os.path.isfile` procura na pasta de trabalho.
4. `shutil.copy` e `copytree` copiam; `shutil.move` move e renomeia; `os.remove`/`unlink`, `rmdir` e `shutil.rmtree` apagam **para sempre**. Várias operações substituem o destino sem aviso (Tabela [%s](#tab-c10-destino)).
5. Um conjunto (`set`) não tem repetições nem ordem; serve para eliminar duplicatas, testar pertinência com `in` e fazer interseção, união e diferença.
6. O organizador seguro planeja, mostra o plano (simulação), só então move, nunca sobrescreve e se recusa a trabalhar fora da pasta de testes.

## Glossário

**Caminho absoluto:** endereço de um arquivo a partir da raiz do sistema. **Caminho relativo:** endereço a partir da pasta de trabalho. **Conjunto (`set`):** coleção sem elementos repetidos e sem ordem. **Diretório:** o mesmo que pasta. **Extensão:** o final do nome de um arquivo depois do último ponto (`.pdf`), que indica o tipo. **`glob`:** busca de arquivos por um padrão com curingas, como `*.txt`. **Modo de simulação:** execução que só mostra o que seria feito, sem fazer. **`os`:** módulo de acesso ao sistema operacional. **Pasta de trabalho:** a pasta a partir da qual um programa interpreta os caminhos relativos. **`pathlib`:** módulo que representa caminhos como objetos `Path`. **Raiz:** a pasta do topo da árvore (`/` ou `C:\`). **Sequência de escape:** combinação iniciada por `\` dentro de um texto, como `\n`. **`shutil`:** módulo com operações de alto nível sobre arquivos e pastas: copiar, mover, apagar. **`sys.argv`:** lista das palavras digitadas na linha de comando ao rodar um programa.

## Exercícios

**Conceituais**

1. Explique a diferença entre caminho absoluto e relativo. Por que um programa que usa só caminhos relativos funciona quando a pasta do projeto é copiada para outro computador, e um que usa caminhos absolutos, não?
2. Por que `os.chdir` é perigoso num programa grande? Dê um exemplo de algo que deixa de funcionar depois de um `os.chdir`.
3. Copiar, mover e renomear: qual a diferença? Por que renomear é um caso particular de mover?
4. Por que o organizador separa `planejar` de `executar`? O que se ganha em segurança e em facilidade de testar?
5. Um conjunto não tem ordem nem repetições. Dê um exemplo, fora deste capítulo, em que cada uma dessas propriedades é útil.
6. Por que a regra "nunca sobrescrever" é importante num organizador de arquivos? Que operações da Tabela [%s](#tab-c10-destino) violariam essa regra se usadas sem cuidado?

**Leia o código**

7. Sem rodar, diga o que cada linha imprime:
   ```python
   p = Path("dados") / "2025" / "medidas.final.csv"
   print(p.name, p.stem, p.suffix, p.parent.name)
   print(len(set("abracadabra")), sorted(set("abracadabra")))
   ```
8. Ache o erro: o programa abaixo deveria listar os arquivos `.txt` de `saidas/laboratorio`, mas imprime uma lista vazia, sem mensagem de erro.
   ```python
   nomes = os.listdir("saidas/laboratorio")
   print([n for n in nomes if os.path.isfile(n) and n.endswith(".txt")])
   ```
9. O que acontece se este código for rodado duas vezes? Corrija-o.
   ```python
   for ext in ["pdf", "jpg"]:
       os.mkdir(Path("saidas") / ext)
   ```
10. Sem rodar, diga o que `nome_da_pasta` devolve para `Path("Foto.JPEG")`, `Path(".bashrc")` e `Path("dados.CSV.bak")`. (Dica: para o Python, `.bashrc` é um arquivo oculto sem extensão.)

**Computacionais (no caderno do capítulo)**

11. Escreva `desfazer(pasta)`, que devolve todos os arquivos das subpastas criadas pelo organizador para a pasta principal (sem sobrescrever) e apaga as subpastas que ficarem vazias com `rmdir` (nunca com `rmtree`). Teste que organizar e depois desfazer devolve a pasta ao estado original.
12. Mude o organizador para agrupar por **categoria**, e não por extensão: um dicionário associa `.jpg`, `.jpeg` e `.png` a `imagens`, `.pdf`, `.docx` e `.txt` a `documentos`, e assim por diante; o que não estiver no dicionário vai para `outros`. Escreva os testes antes.
13. Escreva uma função que conta quantos arquivos e quantos *bytes* (com `Path.stat().st_size`) há de cada extensão numa pasta, incluindo as subpastas (com `rglob("*")`), e devolve um dicionário. Teste na pasta de testes.
## Leituras recomendadas

* @sweigart2019, caps. 9 e 10: leitura e escrita de arquivos, caminhos com `pathlib` e organização de arquivos com `shutil`, com muitos projetos de automação.
* @pythonpathlib: a documentação do `pathlib`, com a tabela de correspondência entre `os.path` e `pathlib`.
* @pythonshutil: a documentação do `shutil`, com os detalhes de cada operação e os avisos sobre sobrescrever.
* @pythondocs, seção 5.4: conjuntos no tutorial oficial do Python.

## Fontes dos dados e das figuras

O capítulo não usa dados externos: os arquivos de exemplo são criados pelo próprio código, com conteúdo de teste. As Figuras 10.1, 10.2 e 10.3 são diagramas ilustrativos; a Figura 10.4 foi obtida rodando o organizador do capítulo numa pasta temporária. Todas podem ser regeneradas com `python gerar_figuras.py`. O código de partida é o das notas originais do curso, traduzido e reorganizado.
