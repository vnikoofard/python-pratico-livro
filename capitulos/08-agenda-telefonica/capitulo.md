---
title: "8. Dicionários e JSON: uma agenda telefônica"
numbering:
  enumerator: "8.%s"
---

Os programas dos capítulos anteriores esquecem tudo quando terminam: o jogo do Capítulo 6 não lembra quantas partidas você venceu, e o conversor do Capítulo 5 não guarda as conversões feitas. Neste capítulo construímos um programa que **lembra**: uma agenda telefônica, em que você grava nomes e números, fecha o programa e, ao abri-lo de novo, encontra os contatos lá.

Para isso precisamos de duas coisas novas. A primeira é uma estrutura de dados que associe cada nome ao seu número, de modo que se possa procurar "o número da Ana" sem percorrer uma lista inteira: o **dicionário** (`dict`). A segunda é uma forma de guardar esse dicionário num **arquivo** e de lê-lo de volta. Usaremos o formato **JSON**, um formato de texto simples, que o Python lê e escreve com uma linha e que é hoje o idioma comum para trocar dados entre programas, sites e serviços na internet.

A agenda começa como um programa de terminal, com `input` e um laço `while` (Capítulos 2 e 6), ganha depois uma janela com o Tkinter, e o capítulo termina explorando um arquivo JSON com dados reais, aninhados, como os que você vai encontrar ao baixar dados de órgãos públicos.

:::{important} Neste capítulo você vai aprender a:
1. criar dicionários, acessar, inserir, alterar e remover pares chave-valor, e percorrê-los com `for`;
2. usar os métodos `get`, `update`, `keys`, `values`, `items` e `pop`, e evitar o `KeyError`;
3. converter dicionários e listas em texto JSON e de volta, com o módulo `json`;
4. ler e escrever arquivos com `open` e `with`, escolhendo o modo certo (`"r"`, `"w"`, `"a"`);
5. construir uma agenda telefônica que guarda os contatos num arquivo, no terminal e numa janela.
:::

(sec-c08-1)=
## 8.1 Dicionários

Uma lista (Capítulo 1) guarda valores em **posições** numeradas: para achar um valor, você precisa saber a posição dele. Um **dicionário** guarda pares **chave: valor**, e o valor é encontrado pela chave, como uma palavra num dicionário de verdade (Figura [%s](#fig-c08-1)). Ele é escrito entre chaves, com dois-pontos entre a chave e o valor:

```python
notas = {"ana": 8.5, "bruno": 6.0}
print(notas["ana"], len(notas), type(notas))
```

```text
8.5 2 <class 'dict'>
```

:::{figure} figuras/fig01_lista_dicionario.png
:label: fig-c08-1
:width: 90%

Numa lista, cada valor é encontrado pela posição (0, 1, 2...); num dicionário, pela chave. Os nomes e números são fictícios (ilustrativo).
:::

Para **inserir** um par, ou **alterar** o valor de uma chave que já existe, basta atribuir: `notas["carla"] = 9.0`. O método `update` faz o mesmo com vários pares de uma vez, vindos de outro dicionário:

```python
notas["carla"] = 9.0
notas.update({"davi": 7.5, "bruno": 6.5})
print(notas)
```

```text
{'ana': 8.5, 'bruno': 6.5, 'carla': 9.0, 'davi': 7.5}
```

Repare que `"bruno"` não foi repetido: **as chaves de um dicionário são únicas**, e atribuir a uma chave existente substitui o valor antigo, sem aviso. Esse detalhe vai importar na agenda. Repare também que o dicionário guarda os pares na ordem em que foram inseridos.

:::{warning} Erro comum
Pedir uma chave que não existe:

```python
notas["elisa"]
```

```text
Traceback (most recent call last):
  ...
KeyError: 'elisa'
```

**Correção:** pergunte antes com o operador `in` (`"elisa" in notas` vale `False`) ou use o método `get`, que devolve `None` (ou um valor padrão escolhido por você) quando a chave não existe: `notas.get("elisa")` dá `None`, e `notas.get("elisa", "sem nota")` dá `"sem nota"`. Cuidado também com maiúsculas e espaços: `"Ana"` e `"ana "` são chaves diferentes de `"ana"`.
:::

Os métodos `keys`, `values` e `items` dão acesso às chaves, aos valores e aos pares. Eles devolvem **visões** do dicionário, e não listas: `notas.keys()[0]` termina com `TypeError: 'dict_keys' object is not subscriptable`. Se precisar de uma lista, converta com `list`. A forma mais comum de percorrer um dicionário é o `for` sobre `items`, que entrega a chave e o valor de cada par:

```python
print(notas.keys())
print(list(notas.values()))
for nome, nota in notas.items():
    print(f"{nome}: {nota}")
```

```text
dict_keys(['ana', 'bruno', 'carla', 'davi'])
[8.5, 6.5, 9.0, 7.5]
ana: 8.5
bruno: 6.5
carla: 9.0
davi: 7.5
```

Para **remover** um par, use `del` ou o método `pop`, que remove e devolve o valor:

```python
del notas["davi"]
removida = notas.pop("bruno")
print(removida, notas)
```

```text
6.5 {'ana': 8.5, 'carla': 9.0}
```

Os valores podem ser de qualquer tipo, inclusive listas e outros dicionários. As chaves, não: precisam ser de um tipo **imutável**, como `str`, `int`, `float` ou `tuple`. Uma lista como chave dá `TypeError: unhashable type: 'list'`. A Tabela [%s](#tab-c08-dict) resume as operações.

:::{table} Operações com dicionários (`d` é um dicionário).
:label: tab-c08-dict

| Operação | O que faz |
|---|---|
| `d[chave]` | valor da chave; `KeyError` se ela não existir |
| `d[chave] = valor` | insere o par ou substitui o valor |
| `d.get(chave, padrao)` | valor da chave, ou `padrao` (`None` se omitido) se ela não existir |
| `chave in d` | `True` se a chave existe |
| `d.update(outro)` | insere ou substitui todos os pares de `outro` |
| `del d[chave]`, `d.pop(chave)` | remove o par (`pop` devolve o valor) |
| `d.keys()`, `d.values()`, `d.items()` | visões das chaves, dos valores e dos pares |
| `len(d)` | número de pares |
:::

:::{tip} Ideia-chave
Use uma lista quando a **ordem** ou a **posição** importa ("o terceiro palpite"); use um dicionário quando você procura um valor por um **nome** ("o número da Ana"). Procurar uma chave num dicionário é instantâneo, mesmo com milhões de pares; procurar um valor numa lista exige percorrê-la.
:::

(sec-c08-2)=
## 8.2 O formato JSON

O **JSON** (*JavaScript Object Notation*) nasceu da sintaxe da linguagem JavaScript, mas há muito tempo é um padrão independente [@rfc8259], usado por praticamente todas as linguagens. Um texto JSON parece muito com um dicionário do Python:

```text
{"nome": "Joana Silva", "idade": 35, "ativo": true, "email": null, "telefones": ["(21) 90000-0101", "(21) 3000-0102"]}
```

Há diferenças pequenas e importantes, resumidas na Tabela [%s](#tab-c08-json): no JSON, os textos usam **aspas duplas**; os valores lógicos são `true` e `false` (minúsculos); o "nada" é `null`; e as chaves dos objetos são **sempre textos**.

:::{table} Correspondência entre os tipos do JSON e os do Python.
:label: tab-c08-json

| JSON | Python |
|---|---|
| objeto `{"chave": valor}` | `dict` |
| *array* `[1, 2, 3]` | `list` (uma `tuple` também vira *array*) |
| texto `"ana"` (só aspas duplas) | `str` |
| número `35`, `8.5` | `int`, `float` |
| `true`, `false` | `True`, `False` |
| `null` | `None` |
:::

O módulo `json`, que vem com o Python, faz a conversão. A função `json.dumps` (*dump string*) transforma um objeto do Python em texto JSON, e `json.loads` (*load string*) faz o caminho inverso. O texto acima foi produzido assim:

```python
import json

contato = {"nome": "Joana Silva", "idade": 35, "ativo": True, "email": None,
           "telefones": ["(21) 90000-0101", "(21) 3000-0102"]}
texto = json.dumps(contato, ensure_ascii=False)
de_volta = json.loads(texto)
print(type(texto), de_volta == contato, de_volta["telefones"][1])
print(json.dumps({"ação": "inserir"}), json.dumps({"ação": "inserir"}, ensure_ascii=False))
```

```text
<class 'str'> True (21) 3000-0102
{"a\u00e7\u00e3o": "inserir"} {"ação": "inserir"}
```

Repare no acesso `de_volta["telefones"][1]`: o valor da chave `"telefones"` é uma lista, e o `[1]` pega o segundo elemento dela. Estruturas assim, com dicionários e listas uns dentro dos outros, chamam-se **aninhadas**. A última linha mostra o argumento `ensure_ascii=False`: sem ele, o `json` escreve as letras acentuadas como códigos (`\u00e7` é o "ç"), o que é válido, mas ilegível para quem abrir o arquivo. Outro argumento útil é `indent=2`, que quebra o texto em linhas e o indenta com dois espaços; vamos usá-lo ao gravar a agenda.

:::{warning} Erro comum
Usar números como chaves e esperar encontrá-los depois de passar pelo JSON:

```python
codigos = {21: "Rio de Janeiro", 11: "São Paulo"}
copia = json.loads(json.dumps(codigos))
print(copia)
copia[21]
```

```text
{'21': 'Rio de Janeiro', '11': 'São Paulo'}
Traceback (most recent call last):
  ...
KeyError: 21
```

Como as chaves do JSON são sempre textos, o `21` virou `"21"`. **Correção:** use chaves de texto desde o início, ou converta de volta (`int(chave)`) depois de ler. Pela mesma razão, uma tupla vira lista ao passar pelo JSON.
:::

(sec-c08-3)=
## 8.3 Ler e escrever arquivos

Para guardar o texto JSON no disco, precisamos de um **arquivo**. A função `open(caminho, modo)` abre um arquivo e devolve um objeto com métodos para ler (`read`) e escrever (`write`); ao terminar, o arquivo deve ser fechado com `close`, para que tudo o que foi escrito chegue de fato ao disco. O **modo** diz o que você pretende fazer (Tabela [%s](#tab-c08-modos)).

:::{table} Os modos mais usados da função `open`.
:label: tab-c08-modos

| Modo | Para quê | Se o arquivo não existe | Se o arquivo existe |
|---|---|---|---|
| `"r"` (o padrão) | ler | `FileNotFoundError` | lê desde o início |
| `"w"` | escrever | cria | **apaga o conteúdo** e escreve do zero |
| `"a"` | acrescentar no fim | cria | mantém o conteúdo e escreve no fim |
| `"r+"`, `"w+"` | ler e escrever | erro / cria | mantém / apaga o conteúdo |
:::

Esquecer o `close` é fácil, principalmente quando o programa para com um erro no meio do caminho. Por isso o Python tem o bloco **`with`**: o arquivo fica aberto dentro do bloco indentado e é fechado automaticamente ao sair dele, mesmo que aconteça um erro. As funções `json.dump` e `json.load` (sem o "s") escrevem e leem JSON diretamente num arquivo aberto:

```python
from pathlib import Path

Path("saidas").mkdir(exist_ok=True)       # cria a pasta, se ainda não existir
agenda = {"ana souza": "(21) 90000-0001", "bruno lima": "(21) 90000-0002"}
with open("saidas/agenda.json", "w", encoding="utf-8") as arquivo:
    json.dump(agenda, arquivo, ensure_ascii=False, indent=2)

with open("saidas/agenda.json", encoding="utf-8") as arquivo:
    lida = json.load(arquivo)
print(lida == agenda, arquivo.closed)
```

```text
True True
```

`arquivo.closed` vale `True`: o `with` fechou o arquivo ao terminar. O argumento `encoding="utf-8"` garante que os acentos sejam gravados e lidos do mesmo jeito em qualquer sistema operacional (sem ele, o Windows pode usar outra codificação e trocar "ç" por símbolos estranhos). A classe `Path`, do módulo `pathlib`, representa um caminho no disco; aqui usamos dois de seus métodos, `mkdir` (criar a pasta) e `exists` (perguntar se existe). Ela será estudada a fundo no Capítulo 10. A Figura [%s](#fig-c08-2) resume o ciclo de toda aplicação que guarda dados: ler o arquivo para a memória, alterar o dicionário, gravá-lo de volta.

:::{figure} figuras/fig02_ciclo_json.png
:label: fig-c08-2
:width: 95%

O ciclo da agenda: `json.load` lê o texto do arquivo e cria o dicionário na memória; o programa altera o dicionário; `json.dump` grava o dicionário de volta no arquivo (ilustrativo).
:::

O arquivo `saidas/agenda.json` é um texto comum; abra-o num editor e você verá exatamente o que a Figura [%s](#fig-c08-2) mostra à esquerda. Isso é uma vantagem do JSON: um humano pode ler e até corrigir o arquivo à mão. Mas, se você editar o arquivo e escrever `'ana'` com aspas simples, o `json.load` termina com `JSONDecodeError: Expecting property name enclosed in double quotes`.

(sec-c08-4)=
## 8.4 A agenda telefônica, primeira versão

A primeira versão da agenda tem duas funções, uma para inserir e outra para buscar um contato, e um menu. Cada função abre o arquivo, faz o que tem de fazer e o fecha:

```python
ARQUIVO = Path("saidas") / "agenda.json"

def inserir():
    nome = input("Nome: ")
    numero = input("Número: ")
    if ARQUIVO.exists():
        with open(ARQUIVO, encoding="utf-8") as arquivo:
            agenda = json.load(arquivo)
    else:
        agenda = {}
    agenda[nome.lower()] = numero
    with open(ARQUIVO, "w", encoding="utf-8") as arquivo:
        json.dump(agenda, arquivo, ensure_ascii=False, indent=2)

def buscar():
    nome = input("Nome: ")
    with open(ARQUIVO, encoding="utf-8") as arquivo:
        agenda = json.load(arquivo)
    if nome.lower() in agenda:
        print(agenda[nome.lower()])
    else:
        print("Não encontrei!")
```

O operador `/` entre um `Path` e um texto junta as partes do caminho (`saidas/agenda.json`), e `nome.lower()` guarda os nomes em minúsculas, para que "Ana" e "ana" sejam o mesmo contato. O menu é um `while True` como o do Capítulo 6: pede uma letra com `input('Inserir "i", buscar "b", sair "s": ')`, chama `inserir()` ou `buscar()` e sai do laço com `break` quando a letra é `"s"`.

Essa versão funciona, mas tem três problemas:

1. **Perde números sem avisar.** Se você inserir de novo um nome que já existe, o número antigo é substituído em silêncio (as chaves são únicas, [Seção 8.1](#sec-c08-1)).
2. **Não ajuda quando o nome não existe.** Seria natural, ao buscar um nome ausente, oferecer a inclusão.
3. **Quebra na primeira busca.** Se você buscar antes de inserir qualquer contato, o arquivo ainda não existe e `buscar` termina com `FileNotFoundError`.

Além disso, ela mistura a conversa com o usuário (`input`, `print`) com a lógica e o arquivo, o que impede testar a lógica sozinha, como fizemos no Capítulo 5.

(sec-c08-5)=
## 8.5 A segunda versão: lógica separada e confirmações

A versão final, em `programas/agenda.py`, separa as duas partes. A **lógica** são funções que recebem o dicionário (e o caminho do arquivo) e não perguntam nada ao usuário:

```python
def carregar_agenda(caminho):
    """Lê a agenda do arquivo JSON; se o arquivo não existir, devolve uma agenda vazia."""
    caminho = Path(caminho)
    if not caminho.exists():
        return {}
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)

def salvar_agenda(agenda, caminho):
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(agenda, arquivo, ensure_ascii=False, indent=2)

def normalizar(nome):
    return nome.strip().lower()

def buscar(agenda, nome):
    return agenda.get(normalizar(nome))      # None se o nome não estiver na agenda

def inserir(agenda, nome, numero):
    agenda[normalizar(nome)] = numero.strip()
```

`carregar_agenda` resolve o terceiro problema: sem arquivo, a agenda começa vazia. `caminho.parent` é a pasta que contém o arquivo, e `mkdir(parents=True, exist_ok=True)` a cria se for preciso. `buscar` usa o `get`, que devolve `None` para um nome ausente, em vez de um `KeyError`. O programa carrega a agenda **uma vez**, no início, guarda o dicionário na memória e grava o arquivo depois de cada alteração.

A **interface** é o menu, com as confirmações que faltavam. A função `menu_inserir` consulta a agenda antes de gravar e só substitui um número existente se o usuário confirmar; `perguntar_sim_nao` repete a pergunta até receber `"s"` ou `"n"`:

```python
def menu_inserir(agenda, nome=None):
    if nome is None:
        nome = input("Nome: ")
    numero_antigo = buscar(agenda, nome)
    if numero_antigo is not None:
        pergunta = f"{nome} já está na agenda com o número {numero_antigo}. Substituir?"
        if not perguntar_sim_nao(pergunta):
            return
    inserir(agenda, nome, input("Número: "))
    salvar_agenda(agenda, ARQUIVO)
    print("Contato gravado.")
```

O parâmetro `nome=None` (o valor padrão do Capítulo 5) permite chamar `menu_inserir(agenda, nome)` de dentro da busca, quando o nome procurado não existe e o usuário aceita incluí-lo: o nome já digitado é aproveitado. O menu ganhou ainda a opção `"l"`, que lista os contatos em ordem alfabética com `sorted(agenda.items())`. Uma sessão real com o programa, começando de uma agenda vazia:

```text
Inserir "i", buscar "b", listar "l", sair "s": i
Nome: Ana Souza
Número: (21) 90000-0001
Contato gravado.
Inserir "i", buscar "b", listar "l", sair "s": b
Nome: bruno lima
Esse contato não existe. Deseja inseri-lo? ("s" ou "n") s
Número: (21) 90000-0002
Contato gravado.
Inserir "i", buscar "b", listar "l", sair "s": i
Nome: ana souza
ana souza já está na agenda com o número (21) 90000-0001. Substituir? ("s" ou "n") n
Inserir "i", buscar "b", listar "l", sair "s": b
Nome: ANA SOUZA
(21) 90000-0001
Inserir "i", buscar "b", listar "l", sair "s": l
Ana Souza: (21) 90000-0001
Bruno Lima: (21) 90000-0002
Inserir "i", buscar "b", listar "l", sair "s": s
```

Ao final, o arquivo `saidas/agenda.json` contém os dois contatos, no formato da Figura [%s](#fig-c08-2). O caminho do arquivo é calculado a partir de `__file__`, uma variável que o Python cria com o caminho do próprio programa: assim a agenda vai sempre para a pasta `saidas/` do capítulo, de qualquer pasta que você rode o programa.

(sec-c08-6)=
## 8.6 Uma janela para a agenda

Como a lógica está separada, dar uma janela à agenda é só escrever outra interface. O programa `programas/agenda_janela.py` importa as funções de `agenda.py` (`from agenda import buscar, inserir, ...`) e usa o mesmo arquivo; a Figura [%s](#fig-c08-3) mostra a janela depois de uma busca.

:::{figure} figuras/fig03_agenda_janela.png
:label: fig-c08-3
:width: 45%

A janela de `programas/agenda_janela.py`, aberta com uma agenda de contatos fictícios, depois de buscar "Bruno Lima". Um clique num contato da lista preenche as caixas.
:::

A janela tem duas caixas de entrada ligadas a variáveis `StringVar`, os botões "Buscar" e "Gravar" e um *widget* novo, o `Listbox`, uma caixa com uma linha por contato. O botão "Gravar" pede confirmação numa caixa de diálogo do Capítulo 4 antes de substituir um número:

```python
def clicar_gravar():
    if not normalizar(nome.get()) or not numero.get().strip():
        mensagem.set("Preencha o nome e o número")
        return
    antigo = buscar(agenda, nome.get())
    if antigo is not None and antigo != numero.get().strip():
        pergunta = f"{nome.get()} já tem o número {antigo}. Substituir?"
        if not messagebox.askyesno("Contato existente", pergunta):
            return
    inserir(agenda, nome.get(), numero.get())
    salvar_agenda(agenda, caminho)
    atualizar_lista()
    mensagem.set(f"Gravado: {nome.get()}")
```

Compare com `menu_inserir`: as perguntas mudaram de `input` para `messagebox.askyesno`, e as respostas de `print` para um rótulo, mas as chamadas `buscar`, `inserir` e `salvar_agenda` são exatamente as mesmas. Para preencher as caixas com um clique na lista, o programa liga o evento `"<<ListboxSelect>>"` a uma função com `bind`, como os eventos do Capítulo 4.

(sec-c08-7)=
## 8.7 Explorando dados reais em JSON

Muitos órgãos públicos e serviços distribuem dados em JSON. Como exemplo, o arquivo `dados/casos_covid_sp_2020.json` traz os casos e óbitos diários de covid-19 no estado de São Paulo, de 30/01 a 20/04/2020, segundo o painel do Ministério da Saúde (a origem está em `dados/LEIAME_dados.md`). Antes de calcular qualquer coisa, é preciso entender a **estrutura** do arquivo:

```python
with open(Path("dados") / "casos_covid_sp_2020.json", encoding="utf-8") as arquivo:
    dados = json.load(arquivo)
print(list(dados))
print(type(dados["data"]), len(dados["data"]))
print(list(dados["data"].items())[:3])
```

```text
['estado', 'data', 'casosNovos', 'casosAcumulados', 'obitosNovos', 'obitosAcumulados']
<class 'dict'> 82
[('1558', '2020-01-30'), ('1559', '2020-01-31'), ('1560', '2020-02-01')]
```

O arquivo é um dicionário com seis chaves, uma por coluna da tabela original, e o valor de cada chave é **outro dicionário**, com 82 pares: um por dia. As chaves internas (`"1558"`, `"1559"`...) são os números das linhas da tabela original, e são as mesmas nos seis dicionários: elas ligam a data aos números daquele dia. (Esse formato "por colunas" é o que a biblioteca Pandas produz por padrão; veremos a Pandas no Capítulo 13.) Assim, para saber quantos casos novos e acumulados havia em 16/03/2020, que está na linha `"1604"`, e em que dia houve mais casos novos:

```python
print(dados["data"]["1604"], dados["casosNovos"]["1604"], dados["casosAcumulados"]["1604"])
pico = max(dados["casosNovos"], key=lambda c: dados["casosNovos"][c])
anterior = str(int(pico) - 1)
print(pico, dados["data"][pico], dados["casosNovos"][pico])
print(dados["data"][anterior], dados["casosNovos"][anterior])
```

```text
2020-03-16 16 152
1634 2020-04-15 1672
2020-04-14 476
```

O `max` percorre as chaves do dicionário `casosNovos`; o argumento `key` (com uma `lambda`, Capítulo 3) diz que a comparação deve usar o valor de cada chave, e não a própria chave. O resultado é a chave do dia de pico. Para achar o dia anterior, convertemos a chave para `int`, subtraímos 1 e voltamos para `str`, porque as chaves vindas do JSON são textos.

O dia com mais casos novos teve mais que o triplo do dia anterior. Isso não quer dizer que a doença triplicou em 24 horas: os números são de **divulgação**, e os atrasos de notificação se acumulam e são liberados em lotes, o que produz os saltos da Figura [%s](#fig-c08-4). Ler a origem dos dados é parte do trabalho.

:::{figure} figuras/fig04_casos_covid_sp.png
:label: fig-c08-4
:width: 100%

Casos e óbitos novos de covid-19 por dia de divulgação no estado de São Paulo, de 30/01 a 20/04/2020, lidos do arquivo JSON do capítulo. Os saltos refletem, em boa parte, o ritmo de divulgação das notificações.
:::

Se você vai consultar muitos dias pela data, vale montar um dicionário novo, com a data como chave. Uma **compreensão de dicionário** faz isso numa linha, como a compreensão de lista do Capítulo 3, mas com `chave: valor` entre chaves:

```python
casos_por_data = {dados["data"][c]: dados["casosNovos"][c] for c in dados["data"]}
print(casos_por_data["2020-04-15"], len(casos_por_data))
```

```text
1672 82
```

(sec-c08-8)=
## 8.8 Prática computacional

O caderno `pratica.ipynb` deste capítulo propõe:

1. **Dicionários:** criar, alterar e percorrer dicionários; contar a frequência das letras de uma frase.
2. **JSON:** converter estruturas aninhadas de e para JSON e verificar o que muda na volta (chaves numéricas, tuplas).
3. **Arquivos:** gravar e ler arquivos de texto e JSON na pasta `saidas/`, com os modos `"w"` e `"a"`.
4. **A agenda:** testar as funções de `programas/agenda.py` com uma agenda temporária, sem `input`; acrescentar a opção de apagar um contato.
5. **Dados reais:** responder perguntas sobre o arquivo de casos de São Paulo (dias de pico, dia seguinte, totais) e conferir que os acumulados são a soma dos novos.

:::{note} Trabalhando com um assistente de programação
Antes de pedir a um assistente uma nova função para a agenda (apagar, editar, exportar), **escreva os testes**: com uma agenda temporária em `saidas/`, insira dois contatos, chame a função e confira, com `assert`, o dicionário e o conteúdo do arquivo lido de volta. Teste também os casos de borda: nome com maiúsculas e espaços, nome inexistente, arquivo que ainda não existe. Erros típicos dos assistentes neste assunto: abrir o arquivo com `"w"` para ler (o que **apaga** a agenda); esquecer o `encoding="utf-8"` ou o `ensure_ascii=False`; usar `d[chave]` onde deveria ser `d.get(chave)`; supor que chaves numéricas voltam do JSON como números; e ler e gravar o mesmo arquivo dentro de um único bloco `with`, deixando-o pela metade se algo der errado.
:::

## Resumo do capítulo

1. Um **dicionário** guarda pares chave: valor; o valor é encontrado pela chave, e as chaves são únicas e imutáveis (`str`, `int`, `tuple`).
2. `d[chave] = valor` insere ou substitui sem aviso; `d[chave]` dá `KeyError` se a chave não existir, e `d.get(chave)` dá `None`; `in` pergunta se a chave existe.
3. `keys`, `values` e `items` devolvem visões; `for chave, valor in d.items()` percorre os pares; `del` e `pop` removem.
4. **JSON** é um formato de texto para dados estruturados: objetos (dicionários), *arrays* (listas), textos com aspas duplas, números, `true`, `false` e `null`. `json.dumps`/`json.loads` convertem de e para texto; `json.dump`/`json.load`, de e para arquivos. Chaves do JSON são sempre textos.
5. `open(caminho, modo, encoding="utf-8")` abre arquivos: `"r"` lê, `"w"` apaga e escreve, `"a"` acrescenta. O bloco `with` fecha o arquivo automaticamente.
6. Uma aplicação que guarda dados segue o ciclo ler (para a memória), alterar (o dicionário), gravar (de volta no arquivo).
7. Separar a lógica da interface permitiu testar a agenda e dar a ela uma janela sem reescrever nada da lógica.
8. Antes de analisar um arquivo de dados, entenda a sua estrutura e a sua origem: as chaves, os tipos, o que cada número significa.

## Glossário

**Aninhada (estrutura):** dicionários e listas guardados uns dentro dos outros. **Chave:** o identificador de um valor num dicionário; única e de tipo imutável. **Compreensão de dicionário:** `{chave: valor for ...}`, cria um dicionário numa linha. **Dicionário (`dict`):** coleção de pares chave: valor. **`encoding`:** a regra que transforma caracteres em bytes no arquivo; use `"utf-8"`. **JSON:** formato de texto para dados estruturados, padronizado na RFC 8259. **`KeyError`:** exceção levantada ao pedir uma chave inexistente. **Modo (de abertura):** o que se pretende fazer com o arquivo: ler (`"r"`), escrever (`"w"`), acrescentar (`"a"`). **Serializar:** converter um objeto da memória num texto (ou bytes) que pode ser gravado ou enviado; `json.dump` serializa. **Visão (`dict_keys`, `dict_values`, `dict_items`):** objeto que mostra as chaves, os valores ou os pares de um dicionário, acompanhando as mudanças dele. **`with`:** bloco que fecha o arquivo (ou outro recurso) automaticamente ao terminar.

## Exercícios

**Conceituais**

1. Dê dois exemplos de dados que você guardaria numa lista e dois que guardaria num dicionário. Justifique.
2. Por que uma lista não pode ser chave de um dicionário, mas uma tupla pode?
3. Qual a diferença entre `d["x"]` e `d.get("x")` quando a chave não existe? Em que situação você prefere cada um?
4. O que acontece com um arquivo que já existe quando você o abre com `"w"`? E com `"a"`? Qual dos dois a agenda usa para gravar, e por quê?
5. Por que a agenda guarda os nomes com `lower()`? Que problema isso cria na hora de mostrar os nomes, e como a função `listar` o contorna?

**Leia o código**

6. Sem rodar, diga o que este código imprime:
   ```python
   d = {"a": 1, "b": 2}
   d["a"] = d.get("c", 10) + d["b"]
   d.update({"c": 3})
   print(d, len(d), "b" in d, 2 in d)
   ```
7. O programa abaixo deveria acrescentar um contato a uma agenda já gravada, mas termina com um erro e, depois dele, o arquivo está vazio. Encontre o erro.
   ```python
   with open("saidas/agenda.json", "w", encoding="utf-8") as arquivo:
       agenda = json.load(arquivo)
       agenda["nova pessoa"] = "(21) 90000-0009"
       json.dump(agenda, arquivo)
   ```
8. Depois de `json.dump({1: [2, 3], "x": (4, 5)}, arquivo)` e da leitura com `json.load`, qual é o dicionário lido? Diga o tipo de cada chave e de cada valor.

**Computacionais (no caderno do capítulo)**

9. Escreva `contar_letras(frase)`, que devolve um dicionário com quantas vezes cada letra aparece (ignorando espaços e maiúsculas), e teste-a com `assert`.
10. Acrescente à agenda a opção `"a"` (apagar um contato), com confirmação. Escreva primeiro uma função de lógica `apagar(agenda, nome)` que devolva `True` se apagou e `False` se o nome não existia, e teste-a.
11. Mude a agenda para guardar **vários** telefones por pessoa (o valor passa a ser uma lista). Que funções precisam mudar? Como ficam as agendas antigas, gravadas com um número só?
12. No arquivo de São Paulo, em que dia houve mais óbitos novos, e quantos houve no dia seguinte? Confira que `casosAcumulados` é, todo dia, a soma dos `casosNovos` até aquele dia.

## Leituras recomendadas

* @pythondocs, seções 5.5 (dicionários) e 7.2 (arquivos e o módulo `json`): a referência oficial, com tradução para o português.
* @matthes2023, caps. 6 e 10: dicionários e arquivos, com exemplos curtos e o `json` para guardar dados do usuário.
* @sweigart2019, caps. 5, 9 e 16: dicionários, leitura e escrita de arquivos, e dados em JSON baixados da internet.
* @ramalho2022, cap. 3: como os dicionários funcionam por dentro, para quem quiser ir além.
* @rfc8259: a especificação do JSON, curta e legível.

## Fontes dos dados e das figuras

Os nomes e telefones da agenda são fictícios, criados para o livro (`dados/agenda_exemplo.json`). Os casos e óbitos de covid-19 do estado de São Paulo vêm do painel de casos do Ministério da Saúde (arquivo de casos por estado, divulgado em abril de 2020), recortados para São Paulo e convertidos para JSON pelo autor das notas de aula; a origem e as limitações estão em `dados/LEIAME_dados.md`. As Figuras [%s](#fig-c08-1) e [%s](#fig-c08-2) são diagramas; a Figura [%s](#fig-c08-3) é uma captura da janela de `programas/agenda_janela.py`; a Figura [%s](#fig-c08-4) foi desenhada com o Matplotlib a partir do arquivo JSON. Todas podem ser regeneradas com `python gerar_figuras.py` (a captura da janela precisa de uma tela).
