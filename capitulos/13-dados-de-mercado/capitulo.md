---
title: "13. Pandas e dados do mercado financeiro"
numbering:
  enumerator: "13.%s"
---

No Capítulo 11 você guardou números em *arrays* do NumPy: blocos retangulares de valores do mesmo tipo, endereçados por posição. Os dados do mundo real raramente chegam assim. Uma planilha de cotações tem uma coluna de datas, outra de preços, outra de volumes; as linhas não se chamam 0, 1, 2, e sim "02/01/2020", "03/01/2020"; e quase sempre falta um valor aqui e ali. A biblioteca **pandas** [@mckinney2010] foi criada para esse tipo de dado: tabelas com rótulos nas linhas e nas colunas, e com ferramentas próprias para datas.

Este capítulo apresenta o pandas usando dados do mercado financeiro brasileiro: o dólar, o Ibovespa e um dia de negociação da ação PETR4, minuto a minuto. Primeiro você monta tabelas à mão, lê arquivos CSV (inclusive os do jeito brasileiro, com ponto e vírgula e vírgula decimal) e aprende a trabalhar com datas, horas e fusos horários. Depois busca cotações na internet pela API da Alpha Vantage e termina com um programa que monitora uma cotação e avisa quando ela se move demais. O Capítulo 14 usa as mesmas ferramentas num estudo de ciência de dados completo.

:::{important} Neste capítulo você vai aprender a:
1. criar e consultar `Series` e `DataFrame`: selecionar colunas e linhas, filtrar com condições e alterar elementos;
2. ler e gravar arquivos CSV, escolhendo o separador, a vírgula decimal e a codificação;
3. converter textos em datas com `datetime` e `pd.to_datetime`, e usar um índice de tempo para recortar, reamostrar e calcular médias móveis;
4. buscar dados numa API da internet, guardando a chave numa variável de ambiente;
5. escrever um monitor de cotações que lê, grava e dispara alertas.
:::

(sec-c13-1)=
## 13.1 Series e DataFrame

O pandas costuma ser importado com o apelido `pd`. O objeto mais simples dele é a **`Series`**: uma sequência de valores, cada um com um **rótulo**. Ela se parece muito com um dicionário (Capítulo 8), e de fato pode ser criada a partir de um:

```python
import pandas as pd

d1 = {"nome": "Sophia", "idade": 5, "amigos": ["Julia", "Alice", "Heitor"]}
ser1 = pd.Series(d1)
print(ser1)
print(ser1["nome"])
```

```text
nome                      Sophia
idade                          5
amigos    [Julia, Alice, Heitor]
dtype: object
Sophia
```

As chaves do dicionário viraram os rótulos (à esquerda). A última linha, `dtype: object`, diz o tipo dos valores; `object` significa "misturado". Uma tabela é um **`DataFrame`**, e a maneira mais direta de criar um é passar uma lista de dicionários, um por linha:

```python
d2 = {"nome": "Julia", "idade": 6, "amigos": ["Sophia", "Alice", "Amanda"]}
d3 = {"nome": "Heitor", "idade": 5, "amigos": ["Sophia", "Daniel", "Amanda", "Rafael"]}
df = pd.DataFrame([d1, d2, d3])
print(df)
```

```text
     nome  idade                            amigos
0  Sophia      5            [Julia, Alice, Heitor]
1   Julia      6           [Sophia, Alice, Amanda]
2  Heitor      5  [Sophia, Daniel, Amanda, Rafael]
```

A Figura [%s](#fig-c13-1) dá nome às partes. Os números 0, 1 e 2 à esquerda formam o **índice** (`df.index`), os rótulos das linhas; os nomes no alto são os rótulos das colunas (`df.columns`). Cada coluna é uma `Series`, e todas compartilham o mesmo índice.

:::{figure} figuras/fig01_anatomia_dataframe.png
:label: fig-c13-1
:width: 80%

As partes de um `DataFrame` (ilustrativo): o índice, os rótulos das colunas, uma coluna (que é uma `Series`) e um elemento, endereçado por rótulo de linha e de coluna.
:::

Para pegar uma coluna, use o nome dela entre colchetes, `df["nome"]`; para várias, uma **lista** de nomes, `df[["nome", "idade"]]` (por isso os colchetes duplos). Para pegar uma **linha** pela posição, use `iloc` (de *integer location*); o resultado é de novo uma `Series`, agora com os nomes das colunas como rótulos. E a operação mais útil do pandas é o **filtro**: uma comparação aplicada a uma coluna, como `df["idade"] == 5`, devolve uma `Series` de `True`/`False`, uma para cada linha (como as comparações elemento a elemento do NumPy, no Capítulo 11); usada entre colchetes, ela seleciona as linhas marcadas com `True`:

```python
print(df.iloc[1])
print(df[df["idade"] == 5])
```

```text
nome                        Julia
idade                           6
amigos    [Sophia, Alice, Amanda]
Name: 1, dtype: object
     nome  idade                            amigos
0  Sophia      5            [Julia, Alice, Heitor]
2  Heitor      5  [Sophia, Daniel, Amanda, Rafael]
```

Para chegar a um **elemento**, dê o rótulo da linha e o da coluna a `at`. Note a diferença: `df[df["nome"] == "Heitor"]["amigos"]` ainda é uma `Series` (com uma linha só), enquanto `df.at[2, "amigos"]` é a própria lista, que pode ser alterada com os métodos de lista que você já conhece. E uma coluna numérica tem os métodos estatísticos de um *array* (`mean`, `max`, `min`, `std`, `sum`):

```python
df.at[2, "amigos"].remove("Daniel")
print(df.at[2, "amigos"])
print(df["idade"].mean(), df["idade"].max())
```

```text
['Sophia', 'Amanda', 'Rafael']
5.333333333333333 6
```

(sec-c13-2)=
## 13.2 Ler, limpar e gravar uma tabela

Na prática, a tabela já existe num arquivo. O formato mais comum é o **CSV** (*comma-separated values*): um arquivo de texto em que cada linha é uma linha da tabela, os valores são separados por vírgulas e a primeira linha traz os nomes das colunas. O pandas lê CSV com `pd.read_csv`.

Os arquivos deste capítulo estão na pasta `dados/` (a origem de cada um está em `dados/LEIAME_dados.md`). O primeiro é a cotação do dólar em 2020, a PTAX do Banco Central, gravada do jeito que muitos sistemas brasileiros gravam: com **ponto e vírgula** separando as colunas, **vírgula decimal** e a codificação de texto antiga do Windows. Veja o que acontece ao abri-lo sem cuidado:

```python
from pathlib import Path
DADOS = Path("dados")
ptax = pd.read_csv(DADOS / "ptax_2020_formato_br.csv")
```

```text
UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe7 in position 9: invalid continuation byte
```

:::{warning} Erro comum
`UnicodeDecodeError: 'utf-8' codec can't decode byte 0xe7`. Um arquivo de texto é uma sequência de *bytes*, e a **codificação** diz que letra cada byte representa. O pandas supõe a codificação UTF-8, a padrão hoje; este arquivo usa a Latin-1 (também chamada ISO-8859-1), em que o "ç" de "Cotação" é o byte `0xe7`, que não forma uma letra válida em UTF-8. A correção é dizer a codificação: `pd.read_csv(arquivo, encoding="latin-1")`. Se não souber qual é, tente `"utf-8"`, depois `"latin-1"` e `"cp1252"`, e confira se os acentos aparecem certos.
:::

Com `encoding="latin-1"` o arquivo abre, mas ainda errado: a tabela sai com **uma coluna só**, chamada `Data;Cotação`, porque o pandas procurou vírgulas e cortou cada linha na vírgula decimal. Faltam dois argumentos, o separador (`sep=";"`) e o caractere decimal (`decimal=","`):

```python
ptax = pd.read_csv(DADOS / "ptax_2020_formato_br.csv", encoding="latin-1",
                   sep=";", decimal=",")
print(ptax.head(3))
print(ptax.shape)
```

```text
         Data  Cotação
0  02/01/2020   4.0213
1  03/01/2020   4.0522
2  06/01/2020   4.0554
(251, 2)
```

O método `head(n)` mostra as `n` primeiras linhas (5, sem argumento) e o atributo `shape` dá (linhas, colunas): 251 dias úteis e duas colunas. Dois métodos resumem qualquer tabela nova: `ptax.info()` lista as colunas, quantos valores não nulos cada uma tem e o tipo (aqui, `str` para a data, lida como texto, e `float64` para a cotação); `ptax["Cotação"].describe()` dá contagem, média, desvio-padrão, mínimo, quartis e máximo. Em 2020 o dólar foi de R\$ 4,02 a R\$ 5,94, com média de R\$ 5,16.

Vamos usar a data como índice, com `set_index`, consultar um dia pelo rótulo com `loc` (de *location*: `loc` usa rótulos, `iloc` usa posições) e contar os dias em que o dólar fechou acima de R\$ 5,50:

```python
ptax = ptax.set_index("Data")
print(ptax.loc["13/05/2020"])
caros = ptax[ptax["Cotação"] > 5.5]
print(len(caros))
```

```text
Cotação    5.9022
Name: 13/05/2020, dtype: float64
55
```

Repare que `set_index` **devolve uma tabela nova**, guardada de volta em `ptax`; a maioria dos métodos do pandas funciona assim (alguns aceitam `inplace=True` para alterar a original, mas o estilo recomendado hoje é reatribuir). Para criar uma coluna, atribua a um nome novo (`ptax["dobro"] = 2 * ptax["Cotação"]`); para apagar, use `ptax.drop(columns="dobro")` (e `drop(index=...)` para linhas). Para acrescentar linhas, monte um `DataFrame` com elas e junte as duas tabelas com `pd.concat`; para gravar, use `to_csv` (a pasta `saidas/` guarda tudo o que os programas deste livro criam). Planilhas do Excel se leem e gravam do mesmo jeito, com `pd.read_excel` e `to_excel`, depois de instalar o pacote `openpyxl`:

```python
nova = pd.DataFrame({"Cotação": [5.1626]}, index=["04/01/2021"])
ptax = pd.concat([ptax, nova])
print(ptax.tail(2))
Path("saidas").mkdir(exist_ok=True)
ptax.to_csv("saidas/ptax_2020.csv", index_label="Data")
```

```text
            Cotação
31/12/2020   5.1967
04/01/2021   5.1626
```

:::{warning} Erro comum
`AttributeError: 'DataFrame' object has no attribute 'append'`. Muitos textos e respostas antigas na internet acrescentam linhas com `df.append(...)`. Esse método foi removido no pandas 2.0. Use `pd.concat([df, linhas_novas])`.
:::

(sec-c13-3)=
## 13.3 Datas e horas

Quase todo dado de mercado tem uma coluna de tempo. O módulo `datetime` do Python cuida disso: depois de `from datetime import datetime`, `datetime.now()` devolve o instante atual e `datetime(1994, 7, 1)` cria uma data (o lançamento do real). A diferença entre dois `datetime` é um `timedelta`, um intervalo de tempo: `datetime.now() - datetime(1994, 7, 1)` dá mais de 11 mil dias.

O mais comum, porém, é receber datas como **texto**. A função `datetime.strptime` (*string parse time*) converte um texto em data a partir de um **formato**, em que cada pedaço começa com `%`: `datetime.strptime("2020/02/23", "%Y/%m/%d")` e `datetime.strptime("23-mar-2012", "%d-%b-%Y")` dão 23/02/2020 e 23/03/2012. O caminho inverso, de data para texto, é o método `strftime` (*string format time*), com os mesmos códigos. A Tabela [%s](#tab-c13-formatos) mostra os mais usados.

:::{table} Códigos de formato de `strptime` e `strftime`, com o resultado para `datetime(2020, 6, 26, 15, 11, 19)`. Os nomes de mês e de dia saem em inglês.
:label: tab-c13-formatos

| Código | Significado | Resultado |
|---|---|---|
| `%Y` / `%y` | ano com 4 / 2 dígitos | `2020` / `20` |
| `%m` | mês, 01 a 12 | `06` |
| `%B` / `%b` | nome do mês / abreviado | `June` / `Jun` |
| `%d` | dia do mês, 01 a 31 | `26` |
| `%j` | dia do ano, 001 a 366 | `178` |
| `%A` / `%a` | dia da semana / abreviado | `Friday` / `Fri` |
| `%w` | dia da semana, 0 (domingo) a 6 | `5` |
| `%H` / `%I` | hora, 00 a 23 / 01 a 12 | `15` / `03` |
| `%p` | AM ou PM | `PM` |
| `%M` / `%S` | minuto / segundo | `11` / `19` |
| `%d/%m/%Y %H:%M` | uma combinação | `26/06/2020 15:11` |
:::

A legenda da tabela avisa a armadilha: `%b` só entende os meses abreviados em inglês. Quatro abreviações em português coincidem com as inglesas (`mar`, `jun`, `jul`, `nov`); as outras não:

```python
from datetime import datetime
datetime.strptime("23-abr-2012", "%d-%b-%Y")
```

```text
ValueError: time data '23-abr-2012' does not match format '%d-%b-%Y'
```

A solução robusta é traduzir o mês você mesmo, com um dicionário. A função abaixo converte textos como `"13-abr"` em datas do pandas (`pd.Timestamp`, a versão do pandas de um `datetime`), e o método `apply` a aplica a cada elemento de uma coluna:

```python
MESES = {"jan": 1, "fev": 2, "mar": 3, "abr": 4, "mai": 5, "jun": 6,
         "jul": 7, "ago": 8, "set": 9, "out": 10, "nov": 11, "dez": 12}

def converter_data_pt(texto, ano=2020):
    """Converte '13-abr' (dia-mês em português) num Timestamp do ano dado."""
    dia, mes = texto.split("-")
    return pd.Timestamp(year=ano, month=MESES[mes.lower()], day=int(dia))

datas = pd.Series(["13-mar", "17-mar", "02-abr", "28-mai"])
print(datas.apply(converter_data_pt))
```

```text
0   2020-03-13
1   2020-03-17
2   2020-04-02
3   2020-05-28
dtype: datetime64[us]
```

O tipo `datetime64` indica uma coluna de datas. Quando o texto já está num formato conhecido, `pd.to_datetime` converte uma coluna inteira de uma vez, por exemplo `pd.to_datetime(ptax.index, format="%d/%m/%Y")`. Um `Timestamp` tem atributos e métodos práticos: `d.year`, `d.month`, `d.day`, `d.day_name()` (o nome do dia da semana) e `d.isoweekday()` (1 para segunda, 7 para domingo).

(sec-c13-4)=
## 13.4 Séries temporais: o índice de tempo

O pandas brilha quando o **índice** é feito de datas. Os argumentos `parse_dates` e `index_col` de `read_csv` fazem isso na leitura; o `["ibovespa"]` no fim guarda só a coluna dos pontos, como uma `Series`. Com um índice de tempo, `loc` aceita datas escritas como texto, e também pedaços de data: um ano, um mês, um intervalo. A semana de 9 a 13 de março de 2020, no início da crise da covid-19, e o fundo da crise de 2008:

```python
ibov = pd.read_csv(DADOS / "ibovespa_diario_1995_2026.csv",
                   parse_dates=["data"], index_col="data")["ibovespa"]
print(ibov.loc["2020-03-09":"2020-03-13"])
print(ibov.loc["2008"].min(), ibov.loc["2008"].idxmin().date())
```

```text
data
2020-03-09    86067.0
2020-03-10    92214.0
2020-03-11    85171.0
2020-03-12    72583.0
2020-03-13    82678.0
Name: ibovespa, dtype: float64
29435.0 2008-10-27
```

O método `idxmin` devolve o **rótulo** do menor valor (aqui, a data), e não o valor. Três operações de séries temporais aparecem em toda análise:

* **Reamostrar** (`resample`) muda a frequência: `ibov.resample("ME").last()` pega o último fechamento de cada mês (`"ME"` é fim de mês; `"W"` seria semana; `"YE"`, fim de ano). Os 7.836 dias viram 380 meses.
* **Variação** (`pct_change`): a variação relativa de cada valor em relação ao anterior, $x_t/x_{t-1}-1$. O primeiro valor é `NaN` (*not a number*), porque o primeiro dia não tem anterior; é assim que o pandas marca um **valor ausente**, e a maioria das contas simplesmente o ignora. A maior queda diária do Ibovespa no período foi de 15,8%, em 10/09/1998 (crise da Rússia); a de 12/03/2020 foi de 14,8%.
* **Janela móvel** (`rolling`): `ibov.rolling(window=200).mean()` é a **média móvel** de 200 dias, a média dos 200 pregões que terminam em cada data. As 199 primeiras são `NaN`, porque ainda não há 200 dias.

A média móvel suaviza o ruído do dia a dia e deixa ver a tendência (Figura [%s](#fig-c13-2)); muitos operadores olham se o preço está acima ou abaixo dela. Para desenhar, uma `Series` tem o método `plot()`, que chama o Matplotlib do Capítulo 12 com as datas no eixo horizontal: `ibov.plot(logy=True)` já dá um gráfico razoável. As figuras deste capítulo foram feitas com `plt.plot`, para controlar os detalhes (veja `gerar_figuras.py`).

:::{figure} figuras/fig02_ibovespa_media_movel.png
:label: fig-c13-2
:width: 100%

O Ibovespa diário de 1995 a 2026 (escala logarítmica) e a média móvel de 200 dias, que acompanha a tendência e reage às quedas com atraso.
:::

A Figura [%s](#fig-c13-3) faz o mesmo com o dólar: à esquerda, a série diária e o último dia de cada mês (`resample("ME").last()`); à direita, o ano de 2020 recortado com `dolar.loc["2020"]`, com o máximo de R\$ 5,94 em 14 de maio.

:::{figure} figuras/fig03_dolar_ptax.png
:label: fig-c13-3
:width: 100%

A cotação do dólar (PTAX de venda do Banco Central). Esquerda: 1999 a 2025, diária e mensal. Direita: o ano de 2020, recortado pelo índice de tempo.
:::

**Fusos horários.** Datas com hora trazem um problema a mais. O arquivo `petr4_intradiario_20200626.csv` tem as cotações da PETR4 minuto a minuto no pregão de 26 de junho de 2020, como a Alpha Vantage as entregava (os nomes das colunas, como `"4. close"`, são os dela):

```python
petr4 = pd.read_csv(DADOS / "petr4_intradiario_20200626.csv",
                    parse_dates=["date"], index_col="date")
print(petr4.head(3))
print(petr4.index.is_monotonic_increasing)
```

```text
                           1. open  2. high  3. low  4. close  5. volume
date                                                                    
2020-06-26 15:11:19-03:00    21.01    21.01   21.01     21.01        0.0
2020-06-26 15:10:00-03:00    20.99    21.02   20.99     21.00    91885.0
2020-06-26 15:09:00-03:00    21.00    21.01   20.98     21.00    33235.0
False
```

O `-03:00` no fim de cada horário diz que ele está três horas atrás do tempo universal (UTC): é o horário de Brasília. E as linhas estão **do mais novo para o mais antigo** (`is_monotonic_increasing` é `False`), como a API as entrega. A API entregava esses horários no fuso de Nova York, e as notas que deram origem a este capítulo os converteram com `tz_localize`, que diz em que fuso está um horário "sem fuso", e `tz_convert`, que passa de um fuso para outro: `pd.Timestamp("2020-06-26 09:09").tz_localize("America/New_York").tz_convert("America/Sao_Paulo")` dá `2020-06-26 10:09:00-03:00`. Os nomes seguem o padrão "continente/cidade" do banco de dados de fusos horários usado pelos sistemas operacionais. Guarde a regra: **um horário sem fuso é ambíguo**; ao juntar dados de fontes diferentes, ponha tudo no mesmo fuso antes de comparar.

(sec-c13-5)=
## 13.5 Dados pela internet: a API da Alpha Vantage

Uma **API** (*application programming interface*) na internet é um endereço que devolve dados em vez de páginas para pessoas lerem. A Alpha Vantage oferece cotações de ações, câmbio e criptomoedas: você monta um endereço com o nome da função e os parâmetros, e a resposta vem em JSON (o formato do Capítulo 8) ou em CSV. Para usá-la, peça uma **chave** gratuita no site (`https://www.alphavantage.co/support/#api-key`); a chave identifica você em cada consulta.

:::{tip} Ideia-chave
Uma chave de API é uma senha. **Nunca** a escreva no código, num caderno ou num arquivo que vá para a internet: quem a encontrar pode usar a sua cota ou se passar por você. Guarde-a numa **variável de ambiente** e leia-a com `os.environ`.
:::

Uma variável de ambiente é um valor que o sistema operacional entrega aos programas. Defina-a no terminal antes de abrir o Jupyter: no Linux e no macOS, `export ALPHAVANTAGE_API_KEY="sua_chave"`; no Windows, `setx ALPHAVANTAGE_API_KEY "sua_chave"` e abra um terminal novo. No Python, `os.environ.get` lê a variável e devolve `"demo"` se ela não existir (a chave `demo` da Alpha Vantage só funciona nos exemplos da documentação dela, mas evita que o programa quebre antes da hora). A função `montar_url` monta o endereço; `urlencode`, da biblioteca padrão, junta os parâmetros no formato `nome=valor&nome=valor` e cuida dos caracteres especiais:

```python
import os
from urllib.parse import urlencode

chave = os.environ.get("ALPHAVANTAGE_API_KEY", "demo")
URL_BASE = "https://www.alphavantage.co/query"

def montar_url(funcao, chave, **parametros):
    """Monta o endereço de uma consulta: function=...&parametros...&apikey=..."""
    return URL_BASE + "?" + urlencode({"function": funcao, **parametros, "apikey": chave})

print(montar_url("TIME_SERIES_MONTHLY", "demo", symbol="IBM", datatype="csv"))
```

```text
https://www.alphavantage.co/query?function=TIME_SERIES_MONTHLY&symbol=IBM&datatype=csv&apikey=demo
```

O `**parametros` recolhe todos os argumentos com nome num dicionário, e `{"function": funcao, **parametros, ...}` os desempacota dentro de outro: assim a mesma função serve para qualquer consulta. A próxima faz a consulta com `urlopen` e decide o que fazer com a resposta. A Alpha Vantage tem um hábito traiçoeiro: quando algo dá errado (chave inválida, limite de consultas atingido), ela **não** devolve um erro, e sim um JSON com uma mensagem, mesmo que você tenha pedido CSV. Sem verificar, o `read_csv` montaria uma tabela sem sentido com essa mensagem.

```python
import io
import json
from urllib.request import urlopen

def consultar(funcao, chave, **parametros):
    """Faz uma consulta à Alpha Vantage: devolve um DataFrame (CSV) ou um dicionário (JSON)."""
    with urlopen(montar_url(funcao, chave, **parametros), timeout=30) as resposta:
        texto = resposta.read().decode("utf-8")
    if texto.lstrip().startswith("{"):              # veio JSON
        dados = json.loads(texto)
        for aviso in ("Information", "Note", "Error Message"):
            if aviso in dados:
                raise RuntimeError(f"Alpha Vantage: {dados[aviso]}")
        return dados
    return pd.read_csv(io.StringIO(texto))           # veio CSV
```

`io.StringIO` faz um texto se passar por arquivo, para o `read_csv` lê-lo. Com a chave `demo`, os exemplos exatos da documentação funcionam (por exemplo, `consultar("CURRENCY_EXCHANGE_RATE", "demo", from_currency="USD", to_currency="JPY")` devolve a cotação do dólar em ienes), mas `consultar("TIME_SERIES_MONTHLY", "demo", symbol="IBM", datatype="csv")` termina com `RuntimeError: Alpha Vantage: The **demo** API key is for demo purposes only...`: a verificação pegou a mensagem que, sem ela, viraria uma tabela sem sentido.

Com a sua chave, as consultas das notas originais ficam assim (o caderno as traz em células que só rodam com internet):

```python
busca = consultar("SYMBOL_SEARCH", chave, keywords="petr4", datatype="csv")
diario = consultar("TIME_SERIES_DAILY", chave, symbol="PETR4.SAO", datatype="csv")
diario = diario.set_index(pd.to_datetime(diario["timestamp"])).sort_index()
dolar_mensal = consultar("FX_MONTHLY", chave, from_symbol="USD", to_symbol="BRL", datatype="csv")
bitcoin = consultar("DIGITAL_CURRENCY_DAILY", chave, symbol="BTC", market="BRL", datatype="csv")
real_agora = consultar("CURRENCY_EXCHANGE_RATE", chave, from_currency="USD", to_currency="BRL")
```

A busca serve para descobrir o código de uma ação na Alpha Vantage: em 2020 ela devolvia `PETR4.SAO` para a PETR4 (o sufixo indica a bolsa de São Paulo). Três avisos sobre os termos do serviço, conferidos na documentação em dezembro de 2026: a chave gratuita permite **25 consultas por dia**; a série diária gratuita traz só os últimos 100 pregões (`outputsize=compact`); e a série **intradiária** (`TIME_SERIES_INTRADAY`), usada nas notas em 2020, passou a ser paga. Por isso as análises a seguir usam a amostra intradiária gravada em 2020, e o caderno roda sem internet. Termos de serviço mudam: confira a documentação antes de usar.

(sec-c13-6)=
## 13.6 Um pregão minuto a minuto

Vamos analisar a amostra da PETR4. Primeiro, nomes de colunas em português (com `rename`, que recebe um dicionário de nome antigo para nome novo) e as linhas em ordem, com `sort_index()`:

```python
petr4 = petr4.rename(columns={"1. open": "abertura", "2. high": "maxima",
                              "3. low": "minima", "4. close": "fechamento",
                              "5. volume": "volume"})
petr4 = petr4.sort_index()
fech = petr4["fechamento"]
print(fech.index[0], fech.index[-1], len(fech))
media45 = fech.rolling(window=45).mean()
print(media45.first_valid_index(), round(media45.iloc[-1], 2))
```

```text
2020-06-26 10:09:00-03:00 2020-06-26 15:11:19-03:00 298
2020-06-26 10:54:00-03:00 21.01
```

São 298 minutos, das 10h09 às 15h11 (a última linha, com segundos, é o minuto ainda em andamento quando os dados foram gravados). Cada linha tem quatro preços: o da **abertura** (primeiro negócio do minuto), a **máxima**, a **mínima** e o **fechamento** (último negócio). A primeira média móvel de 45 minutos só existe às 10h54 (`first_valid_index` dá o rótulo do primeiro valor que não é `NaN`; `dropna()` descartaria os ausentes). A Figura [%s](#fig-c13-4) mostra o preço e a média; a linha tracejada mostra o que acontece se você esquecer o `sort_index()`.

:::{figure} figuras/fig04_petr4_media_movel.png
:label: fig-c13-4
:width: 100%

Fechamento da PETR4 minuto a minuto em 26/06/2020 e a média móvel de 45 minutos. Em laranja, a conta certa. Em vermelho tracejado, a mesma conta feita com as linhas do mais novo para o mais antigo: cada ponto passa a ser a média dos 45 minutos **seguintes**, uma informação que ninguém teria naquele instante.
:::

> **A média que olha o futuro.** O `rolling` percorre as linhas na ordem em que estão na tabela, sem olhar as datas. Com os dados na ordem da API, cada "média móvel" é a média do futuro, e a curva parece antecipar o preço (veja a curva tracejada descer antes dele, entre 10h e 12h). Esse erro passa despercebido, porque o gráfico parece ótimo, e destrói qualquer estratégia testada com ele. As notas originais deste capítulo cometiam esse erro. **Regra:** ordene pelo tempo antes de qualquer janela, variação ou deslocamento.

Os operadores costumam resumir os preços em **velas** (*candlesticks*): para cada intervalo, um retângulo vai da abertura ao fechamento (verde se subiu, vermelho se caiu) e um traço vai da mínima à máxima. Para montar velas de 15 minutos a partir das de 1 minuto, reamostre e diga como agregar cada coluna: a abertura é a **primeira** do intervalo, a máxima é o **máximo**, a mínima é o **mínimo**, o fechamento é o **último** e os volumes se **somam**:

```python
velas = petr4.resample("15min").agg({"abertura": "first", "maxima": "max",
                                    "minima": "min", "fechamento": "last",
                                    "volume": "sum"})
print(velas.head(3))
```

```text
                           abertura  maxima  minima  fechamento     volume
date                                                                      
2020-06-26 10:00:00-03:00     21.21   21.36   21.18       21.27   814300.0
2020-06-26 10:15:00-03:00     21.27   21.44   21.27       21.37  1292170.0
2020-06-26 10:30:00-03:00     21.37   21.47   21.26       21.33  2392750.0
```

O resultado são 21 velas (Figura [%s](#fig-c13-5)). No caderno, a função `go.Candlestick` do Plotly (Capítulo 12) desenha as mesmas velas num gráfico interativo, em que você pode aproximar um trecho com o mouse.

:::{figure} figuras/fig05_velas_petr4.png
:label: fig-c13-5
:width: 100%

As 298 cotações de um minuto da PETR4 resumidas em 21 velas de 15 minutos, com o volume negociado embaixo. O volume foi maior na primeira hora, quando o preço caiu mais.
:::

(sec-c13-7)=
## 13.7 Monitorar cotações

Com uma função que lê a cotação e um laço `while` (Capítulo 6), dá para acompanhar o mercado: a cada minuto, ler, guardar e avisar se a cotação mudou muito desde a última leitura. A decisão de avisar é uma função pequena, que se testa sem internet:

```python
def alertas(precos, limite):
    """Devolve as variações (entre leituras seguidas) que passaram do limite."""
    variacao = precos.pct_change()
    return variacao[variacao.abs() > limite]

print(alertas(fech, 0.004))
print(len(alertas(fech, 0.0004)), len(alertas(fech, 0.002)))
```

```text
date
2020-06-26 10:36:00-03:00    0.004231
2020-06-26 10:50:00-03:00   -0.004233
Name: fechamento, dtype: float64
240 16
```

O limite das notas originais era 0,0004 (0,04%), e com ele o alarme tocaria **240 vezes** em 297 minutos. A Figura [%s](#fig-c13-6) mostra o motivo: o preço da PETR4 anda de R\$ 0,01 em R\$ 0,01 (o **tique** mínimo da bolsa), e R\$ 0,01 em R\$ 21 já é 0,047%. Qualquer mudança de preço passava do limite. Com 0,2%, o alarme toca 16 vezes no dia, quase todas na primeira hora, a mais agitada.

:::{figure} figuras/fig06_alertas.png
:label: fig-c13-6
:width: 100%

Variação do fechamento da PETR4 de um minuto para o seguinte, com dois limites de alerta. O limite de 0,04% é menor que o menor movimento possível do preço (um tique de R\$ 0,01, cerca de 0,047%) e dispara em toda mudança.
:::

O programa `programas/monitorar_cotacao.py` junta as peças. Ele consulta a cotação do dólar (`CURRENCY_EXCHANGE_RATE`, que continua gratuita) a cada 60 segundos, acrescenta cada leitura a `saidas/monitor.csv`, escreve um alerta no terminal quando a variação passa do limite e para com Ctrl+C. O coração dele:

```python
while True:
    instante, valor = ler_dolar(chave)
    with open(saida, "a", encoding="utf-8") as arquivo:
        arquivo.write(f"{instante.isoformat()},{valor}\n")
    if deve_alertar(anterior, valor, args.limite):
        alertas += 1
        print(f"\a{instante:%H:%M:%S}  {valor:.4f}  ALERTA: {variacao(anterior, valor):+.2%}")
    anterior = valor
    time.sleep(pausa)
```

O `"a"` de `open` abre o arquivo para **acrescentar** (*append*) sem apagar o que já havia, e o `\a` no início do texto faz o terminal tocar o seu sinal sonoro. Com a cota gratuita de 25 consultas por dia, uma leitura por minuto dura 25 minutos; aumente o intervalo com `--intervalo 600` para cobrir o dia. Para experimentar sem internet e sem chave, a opção `--simular` repete o pregão gravado da PETR4:

```text
$ python programas/monitorar_cotacao.py --simular --limite 0.004
10:36:00  21.3600  ALERTA: +0.42%
10:50:00  21.1700  ALERTA: -0.42%
Fim: 2 alertas. Leituras em saidas/monitor.csv.
```

O arquivo `dados/usdbrl_tempo_real_20200626.csv` é o que um monitor como esse gravou em 26/06/2020: 13 leituras do dólar entre 14h47 e 14h57, com o horário em UTC numa coluna e já convertido para Brasília em outra. No caderno, um sinal sonoro tocado pelo próprio Jupyter (`IPython.display.Audio`) substitui o arquivo de som das notas.

Em vez de reagir a cada minuto, você pode acompanhar a **tendência**: comparar o preço com a sua média móvel, como na Figura [%s](#fig-c13-4), e avisar quando ele a cruza. Essa é a ideia de muitos indicadores usados pelos operadores, e um dos exercícios.

(sec-c13-8)=
## 13.8 Prática computacional

O caderno `pratica.ipynb` (com os dados em `dados/`) roda sem internet e propõe:

1. **Tabelas:** montar, filtrar e alterar a tabela da [Seção 13.1](#sec-c13-1); ler a PTAX no formato brasileiro e converter a coluna de datas (com a função `converter_data_pt` e seus testes).
2. **Séries temporais:** recortes, reamostragem, variações e médias móveis no Ibovespa e no dólar.
3. **Um pregão:** ordenar, mudar de fuso, montar velas com `resample` e desenhá-las com o Plotly.
4. **API:** `montar_url` e `consultar`, com testes que não precisam de internet; as consultas reais ficam em células que você roda com a sua chave.
5. **Monitor:** as funções de alerta, testadas com o pregão gravado; o laço de monitoramento, com som, roda no seu computador.

:::{note} Trabalhando com um assistente de programação
Antes de pedir a um assistente uma função de análise de séries temporais, escreva os testes que ela precisa passar: (i) a média móvel de uma série constante é a própria constante; (ii) a média móvel da série $1, 2, \dots, 10$ com janela 3, no último ponto, é 9; (iii) o resultado não muda se as linhas de entrada vierem embaralhadas (a função deve ordenar pelo tempo); (iv) as velas reamostradas têm `maxima >= max(abertura, fechamento)` em todas as linhas; (v) nenhuma chave de API aparece no código. Erros típicos dos assistentes neste assunto: usar `df.append` (removido no pandas 2.0); aplicar `rolling` ou `pct_change` sem ordenar; misturar horários com e sem fuso; usar `%b` com meses em português; escrever a chave da API no código "só para testar"; e copiar códigos de reamostragem antigos (`"M"` e `"T"`), que as versões novas do pandas trocaram por `"ME"` e `"min"`.
:::

## Resumo do capítulo

1. Uma `Series` é uma sequência rotulada; um `DataFrame` é uma tabela cujas colunas são `Series` com o mesmo índice. Colunas com `df["nome"]`, linhas por posição com `iloc`, por rótulo com `loc`, um elemento com `at`.
2. Filtros: uma comparação devolve uma `Series` de booleanos, que seleciona linhas: `df[df["idade"] == 5]`.
3. `pd.read_csv` lê CSV; os argumentos `sep`, `decimal` e `encoding` resolvem os arquivos brasileiros; `info`, `describe`, `head` e `shape` resumem a tabela; `set_index`, `drop`, `pd.concat` e `to_csv` a transformam e gravam.
4. `datetime`, `strptime`/`strftime` e `pd.to_datetime` convertem entre texto e data; `%b` só entende meses em inglês. `apply` aplica uma função a cada elemento.
5. Com um índice de tempo: recortes por data (`loc["2020-03"]`), `resample` para mudar a frequência, `pct_change` para variações, `rolling` para janelas móveis, `tz_localize`/`tz_convert` para fusos. **Ordene pelo tempo antes de calcular.**
6. Uma API devolve dados a partir de um endereço com parâmetros; a chave fica numa variável de ambiente, nunca no código; confira a resposta antes de usá-la.
7. Um monitor é um laço que lê, grava e decide; a decisão fica numa função testável, e o limite de alerta precisa respeitar o menor movimento possível do preço.

## Glossário

**API:** interface pela qual um programa pede dados ou serviços a outro, aqui por um endereço da internet. **Chave de API:** senha que identifica quem faz a consulta. **Codificação:** regra que associa bytes a letras (UTF-8, Latin-1). **CSV:** arquivo de texto com uma linha por registro e valores separados por um caractere. **DataFrame:** tabela do pandas, com índice e colunas rotuladas. **Fuso horário:** diferença do horário local para o tempo universal (UTC). **Índice:** rótulos das linhas de uma `Series` ou `DataFrame`. **Média móvel:** média dos últimos $n$ valores, recalculada a cada ponto. **NaN:** marca de valor ausente. **Reamostrar:** mudar a frequência de uma série temporal, agregando os valores de cada intervalo. **Series:** sequência de valores com rótulos. **Tique:** menor variação de preço permitida pela bolsa. **Timestamp:** um instante no tempo, no pandas. **Variável de ambiente:** valor que o sistema operacional entrega aos programas. **Vela (candlestick):** resumo de um intervalo com abertura, máxima, mínima e fechamento.

## Exercícios

**Conceituais**

1. Qual a diferença entre `df.loc[3]` e `df.iloc[3]`? Dê um exemplo de tabela em que os dois devolvem linhas diferentes.
2. Por que `df[df["idade"] == 5]` funciona? Descreva o que cada parte da expressão devolve.
3. Um arquivo abre sem erro, mas a tabela tem uma coluna só, com nome `"Data;Valor"`. O que aconteceu e como corrigir? E se os números aparecerem como texto, do tipo `"4,0213"`?
4. Explique, com a Figura [%s](#fig-c13-4), por que calcular a média móvel com as linhas fora de ordem é pior do que dar um erro.
5. Por que a chave de uma API não deve ficar escrita no caderno, mesmo que você pretenda apagá-la antes de compartilhá-lo?
6. Um colega propõe um alerta para variações acima de 0,01% numa ação de R\$ 8. Use a ideia de tique para mostrar que o alerta não faz sentido. Qual o menor limite útil?

**Leia o código**

7. Sem rodar, diga o que este trecho imprime:
   ```python
   s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])
   print(s[s > 15].index.to_list(), s.loc["c"], s.iloc[0])
   ```
8. Sem rodar, diga quantos valores `NaN` há em `pd.Series(range(10)).rolling(4).mean()` e qual é o último valor.
9. O trecho abaixo deveria somar 1 dia a cada data, mas dá erro. Ache o problema e corrija:
   ```python
   datas = pd.Series(["01/02/2020", "15/03/2020"])
   print(datas + pd.Timedelta(days=1))
   ```

**Computacionais (no caderno do capítulo)**

10. Calcule, para cada ano de 1995 a 2025, a variação anual do Ibovespa (use `resample("YE").last()` e `pct_change`). Em quantos anos ele caiu? Qual o melhor e o pior ano?
11. Calcule as médias móveis de 15 e de 45 minutos do pregão da PETR4 e marque os instantes em que a curta cruza a longa. Quantos cruzamentos houve? Escreva a função de cruzamento com testes antes de aplicá-la.
12. Junte o Ibovespa e o dólar numa só tabela pelo índice de tempo (`pd.concat([ibov, dolar], axis=1)`), descarte os dias em que um deles falta e calcule a correlação das variações diárias com `corr()`. O sinal faz sentido?
13. (Com internet e a sua chave.) Baixe a série diária de outra ação brasileira e refaça as Figuras [%s](#fig-c13-2) e [%s](#fig-c13-5) com ela. Quantas das 25 consultas diárias você usou?

## Leituras recomendadas

* @mckinney2022: o livro do criador do pandas; os capítulos sobre leitura de arquivos, limpeza e séries temporais aprofundam tudo o que este capítulo apresenta.
* @vanderplas2016, cap. 3: uma introdução compacta ao pandas, com a mesma progressão de `Series`, `DataFrame` e séries temporais.
* @mckinney2010: o artigo que apresentou o pandas e explica por que tabelas rotuladas e índices de tempo merecem uma biblioteca própria.
* @sweigart2019: automação com Python, incluindo arquivos CSV e JSON e a leitura de dados da internet.

## Fontes dos dados e das figuras

O Ibovespa diário (1995–2026) e a PTAX de venda do dólar (1999–2025) são cópias das séries usadas no livro *Finança Quantitativa e Econofísica*, do mesmo autor (Ibovespa: Yahoo Finance e B3/Ipeadata; dólar: Banco Central, SGS 1); o arquivo da PTAX de 2020 no formato brasileiro foi gerado a partir da mesma série. As cotações da PETR4 minuto a minuto e as 13 leituras do dólar em tempo real foram baixadas da Alpha Vantage em 26/06/2020, durante a preparação das notas de aula originais. Detalhes e limitações de cada arquivo estão em `dados/LEIAME_dados.md`. Todas as figuras são geradas por `python gerar_figuras.py`; a Figura [%s](#fig-c13-1) é um esquema.
