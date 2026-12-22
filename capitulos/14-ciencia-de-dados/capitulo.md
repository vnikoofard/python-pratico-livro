---
title: "14. Ciência de dados: um estudo de caso"
numbering:
  enumerator: "14.%s"
---

O Capítulo 13 ensinou a ler, limpar e explorar tabelas com o pandas. Este capítulo usa essas ferramentas num problema completo de **ciência de dados**: a partir de 21.613 vendas de casas num condado dos Estados Unidos, com o tamanho, o número de quartos, a localização e a qualidade de cada casa, construir um programa que estime o preço de uma casa qualquer.

O caminho é o de qualquer projeto desse tipo. Primeiro, **pré-processar**: entender as colunas, criar as que faltam e descartar as que não servem. Depois, **explorar**: olhar distribuições e correlações e decidir o que fazer com valores estranhos. Por fim, **modelar**: separar os dados em treino e teste e comparar cinco métodos de aprendizado de máquina, da regressão linear a uma rede neural, todos com a biblioteca scikit-learn [@pedregosa2011]. A parte mais difícil de um projeto real, coletar e organizar os dados, já vem feita: o conjunto é público e muito usado para aprender. Em troca, sobra espaço para a pergunta que mais importa: **o quanto podemos confiar no modelo?**

:::{important} Neste capítulo você vai aprender a:
1. preparar um conjunto de dados: converter datas, criar variáveis e descartar colunas;
2. explorar os dados com correlações, assimetria e histogramas, e tratar valores extremos com critério;
3. separar treino e teste, padronizar as variáveis e medir um modelo com $R^2$, RMSE e MAE;
4. ajustar e comparar regressão linear e polinomial, árvore de decisão, floresta aleatória e rede neural;
5. reconhecer o sobreajuste e evitá-lo.
:::

(sec-c14-1)=
## 14.1 Os dados

O arquivo `dados/kc_house_data.csv` traz as vendas de casas em King County, o condado de Seattle, de maio de 2014 a maio de 2015. Ele foi publicado no Kaggle, um site de competições e conjuntos de dados, sob domínio público (a origem e os termos estão em `dados/LEIAME_dados.md`). As colunas estão na Tabela [%s](#tab-c14-colunas); as áreas estão em pés quadrados (1 pé² = 0,0929 m²) e os preços em dólares.

:::{table} As 21 colunas do conjunto de dados. O Kaggle não traz um dicionário oficial; os significados de `grade`, `condition`, `view` e das colunas terminadas em 15 são os da descrição usual do conjunto.
:label: tab-c14-colunas

| Coluna | Significado |
|---|---|
| `id`, `date` | identificador e data da venda |
| `price` | preço de venda (US\$): a variável que queremos prever |
| `bedrooms`, `bathrooms` | quartos e banheiros (frações contam banheiros sem chuveiro ou sem banheira) |
| `sqft_living`, `sqft_lot` | área construída e área do terreno |
| `sqft_above`, `sqft_basement` | área acima do solo e área do porão (somam `sqft_living`) |
| `floors` | número de andares |
| `waterfront` | 1 se a casa é de frente para a água |
| `view` | nota da vista, de 0 a 4 |
| `condition` | estado de conservação, de 1 a 5 |
| `grade` | nota de construção e acabamento dada pelo condado, de 1 a 13 |
| `yr_built`, `yr_renovated` | ano de construção e da última reforma (0 se nunca reformada) |
| `zipcode`, `lat`, `long` | código postal, latitude e longitude |
| `sqft_living15`, `sqft_lot15` | áreas médias das 15 casas vizinhas mais próximas |
:::

```python
from pathlib import Path
import pandas as pd
king = pd.read_csv(Path("dados") / "kc_house_data.csv")
print(king.shape, king.isnull().values.any())
```

```text
(21613, 21) False
```

São 21.613 vendas e 21 colunas, sem nenhum valor ausente (`isnull()` marca os ausentes; `.values.any()` pergunta se há algum). A Figura [%s](#fig-c14-1) é o primeiro gráfico que vale a pena fazer: cada venda no seu lugar, colorida pelo preço. Sem nenhum modelo, já se vê que a **localização** pesa muito: as casas caras se concentram em volta do Lago Washington e ao norte; as baratas, ao sul.

:::{figure} figuras/fig01_mapa_precos.png
:label: fig-c14-1
:width: 75%

Cada ponto é uma venda, na sua latitude e longitude, com a cor dada pelo preço (escala logarítmica). As notas originais desenhavam o mesmo mapa sobre um mapa de ruas com o Plotly (`px.scatter_mapbox`), o que exige internet.
:::

(sec-c14-2)=
## 14.2 Pré-processamento

A coluna `date` veio como texto, no formato `20141013T000000`. Convertida em data (Capítulo 13), ela permite criar uma variável que não está na tabela e que deve importar para o preço: a **idade** da casa no momento da venda.

```python
king["date"] = pd.to_datetime(king["date"], format="%Y%m%dT%H%M%S")
king["age"] = king["date"].dt.year - king["yr_built"]
print(king["date"].min().date(), king["date"].max().date())
print(king["age"].iloc[0], king["age"].min(), (king["yr_renovated"] == 0).sum())
df = king.drop(columns=["id", "date", "zipcode", "yr_renovated", "yr_built"])
print(df.shape)
```

```text
2014-05-02 2015-05-27
59 -1 20699
(21613, 17)
```

O acessório `.dt` dá acesso às partes de uma coluna de datas (`.dt.year`, `.dt.month`, `.dt.day_name()`). A primeira casa tinha 59 anos ao ser vendida, e a idade mínima é $-1$: algumas casas foram vendidas na planta, no ano anterior ao da construção. Das 21.613 casas, 20.699 nunca foram reformadas, e por isso a análise inicial deixa `yr_renovated` de lado (uma melhoria seria medir a idade a partir da reforma). A última linha descarta as colunas que não entram na análise: o identificador, a data (já resumida na idade), o código postal (um número que não é uma quantidade: o código 98178 não é "maior" que o 98125) e os anos.

:::{warning} Erro comum
`ValueError: could not convert string to float: '20141013T000000'`. É o que `king.corr()` devolve se a tabela ainda tiver colunas de texto: a correlação só existe entre números. Converta ou descarte as colunas de texto antes (como fizemos com `date`), ou peça só as numéricas com `king.corr(numeric_only=True)`. Versões antigas do pandas ignoravam essas colunas em silêncio; desde o pandas 2.0, o erro aparece.
:::

(sec-c14-3)=
## 14.3 Análise exploratória

### 14.3.1 Correlações

O **coeficiente de correlação de Pearson** entre duas variáveis $x$ e $y$ mede o quanto elas variam juntas **em linha reta**:

$$r = \frac{\sum_i (x_i-\bar x)(y_i-\bar y)}{\sqrt{\sum_i (x_i-\bar x)^2}\,\sqrt{\sum_i (y_i-\bar y)^2}}, \qquad -1 \le r \le 1.$$

$r=1$ é uma reta crescente perfeita, $r=-1$ uma decrescente, e $r=0$ quer dizer que não há relação **linear** (pode haver outra). O método `df.corr()` calcula $r$ para todos os pares de colunas (Figura [%s](#fig-c14-2)). As maiores correlações com o preço são as da área construída (0,70), da nota de acabamento (0,67) e da área acima do solo (0,61); a idade quase não se correlaciona com o preço ($-0{,}05$).

:::{figure} figuras/fig02_correlacoes.png
:label: fig-c14-2
:width: 80%

Matriz de correlação das 17 colunas numéricas. A primeira linha mostra a correlação de cada variável com o preço. Repare nos blocos de variáveis muito correlacionadas entre si, como as quatro de área (`sqft_living`, `sqft_above`, `sqft_living15`) e `grade`.
:::

As notas originais escolhem as variáveis que entram nos modelos por um critério simples: correlação com o preço acima de 0,3 em valor absoluto.

```python
corr = df.corr()
r_preco = corr["price"].sort_values(ascending=False)
cols = r_preco[r_preco.abs() > 0.3].index.to_list()
print(cols)
important = df[cols]
```

```text
['price', 'sqft_living', 'grade', 'sqft_above', 'sqft_living15', 'bathrooms', 'view', 'sqft_basement', 'bedrooms', 'lat']
```

Ficam o preço e nove variáveis. O critério é rápido, mas tem um defeito que vamos medir na [Seção 14.6](#sec-c14-6): a correlação só enxerga relações em linha reta. A longitude, por exemplo, tem correlação quase nula com o preço (0,02), mas a Figura [%s](#fig-c14-1) mostra que a posição leste-oeste importa, só que não de forma monótona: caro perto do lago, barato longe dele, dos dois lados.

### 14.3.2 Assimetria e valores extremos

A **assimetria** (*skewness*) de uma variável é a média de $\big((x_i-\bar x)/s\big)^3$, em que $s$ é o desvio-padrão. É zero numa distribuição simétrica, positiva quando há uma cauda longa à direita (alguns valores muito grandes) e negativa no caso contrário. O método `skew()` a calcula para cada coluna. O preço tem assimetria 4,0: a maioria das casas custa entre US\$ 320 mil e US\$ 645 mil (os quartis), mas há casas de até US\$ 7,7 milhões (Figura [%s](#fig-c14-3)).

Muitos métodos de aprendizado funcionam melhor com variáveis sem caudas longas. Seria tentador cortar as casas caras, mas o **preço é o alvo**: cortar o alvo é escolher de antemão quais respostas o modelo vai ver, e ele ficaria inútil justamente para as casas caras. As notas cortam então os extremos de quatro variáveis **explicativas**, olhando um histograma de cada uma (Figura [%s](#fig-c14-3)). O caso mais claro é o dos quartos:

```python
print(df.loc[df["bedrooms"] == 33, ["price", "bedrooms", "bathrooms", "sqft_living"]])
```

```text
          price  bedrooms  bathrooms  sqft_living
15870  640000.0        33       1.75         1620
```

Trinta e três quartos em 150 m², com um banheiro e três quartos de banheiro: quase certamente um erro de digitação (3 quartos). Os outros cortes eliminam as poucas casas muito grandes:

```python
cortes = {"sqft_living": 5230, "bedrooms": 11, "sqft_basement": 1740, "sqft_above": 4400}
for coluna, limite in cortes.items():
    antes = important[coluna].skew()
    important = important[important[coluna] < limite]
    print(f"{coluna} < {limite}: restam {len(important)} casas; "
          f"assimetria de {antes:.2f} para {important[coluna].skew():.2f}")
```

```text
sqft_living < 5230: restam 21444 casas; assimetria de 1.47 para 0.84
bedrooms < 11: restam 21442 casas; assimetria de 2.01 para 0.47
sqft_basement < 1740: restam 21321 casas; assimetria de 1.41 para 1.29
sqft_above < 4400: restam 21216 casas; assimetria de 1.11 para 0.99
```

Saíram 397 casas, 1,8% do total. Os limites vêm das notas, escolhidos olhando os gráficos de caixa (*boxplots*) de cada variável. A variável `view` fica como está: 19.489 casas (90%) têm nota 0, e não há o que cortar numa variável que só vai de 0 a 4.

:::{figure} figuras/fig03_distribuicoes.png
:label: fig-c14-3
:width: 100%

Histogramas do preço e das variáveis com cortes (linhas tracejadas). O preço tem cauda longa, mas não é cortado, porque é o alvo. O painel dos quartos, em escala log, mostra a casa de 33 quartos isolada.
:::

> **Uma consequência dos cortes.** Um modelo treinado sem as casas de mais de 5.230 pés² não sabe nada sobre elas. Ao usá-lo, confira se a casa está dentro das faixas dos dados de treino; fora delas, a previsão é um palpite.

(sec-c14-4)=
## 14.4 Treino, teste e padronização

O objetivo é prever o preço de casas que o modelo **não viu**. Por isso, antes de ajustar qualquer coisa, separamos as casas em dois grupos: 80% para **treinar** (ajustar o modelo) e 20% para **testar** (medir o quanto ele acerta). A função `train_test_split` sorteia os grupos; a **semente** `random_state=42` fixa o sorteio, para que você obtenha os mesmos números deste texto.

```python
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X = important.drop(columns="price")
y = important["price"]
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, random_state=42)
padronizador = StandardScaler().fit(X_treino)        # média e desvio só do treino
X_treino_p = padronizador.transform(X_treino)
X_teste_p = padronizador.transform(X_teste)
print(X_treino_p.shape, X_teste_p.shape)
```

```text
(16972, 9) (4244, 9)
```

A convenção do scikit-learn é chamar de `X` a tabela das variáveis explicativas (uma linha por casa) e de `y` o alvo. O `StandardScaler` **padroniza** cada coluna, $z = (x-\mu)/\sigma$, para que todas tenham média 0 e desvio 1: a área, na casa dos milhares, e os banheiros, na casa das unidades, passam a ter a mesma escala, o que importa para os métodos que somam ou comparam distâncias entre variáveis (regressões e redes neurais). Repare que $\mu$ e $\sigma$ são calculados **só com o treino** (`fit(X_treino)`) e depois aplicados aos dois grupos (`transform`). As notas originais padronizavam tudo antes de separar; isso deixa a média e o desvio do teste "vazarem" para o treino. Aqui o efeito é pequeno, mas o hábito certo evita resultados otimistas demais em problemas em que ele é grande.

Para comparar os modelos, usamos três medidas, calculadas nas $n$ casas de teste, com preço real $y_i$ e previsto $\hat y_i$:

$$R^2 = 1 - \frac{\sum_i (y_i-\hat y_i)^2}{\sum_i (y_i-\bar y)^2}, \qquad
\text{RMSE} = \sqrt{\frac1n\sum_i (y_i-\hat y_i)^2}, \qquad
\text{MAE} = \frac1n\sum_i |y_i-\hat y_i|.$$

O **coeficiente de determinação** $R^2$ é a fração da variação dos preços que o modelo explica: 1 é perfeito, 0 é tão bom quanto chutar o preço médio para todas as casas. O RMSE (raiz do erro quadrático médio) e o MAE (erro absoluto médio) estão em dólares; o RMSE pesa mais os erros grandes. A função abaixo calcula as três medidas, e também o $R^2$ no **treino**, que será a chave para detectar o sobreajuste:

```python
import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

resultados = {}

def avaliar(nome, prev_treino, prev_teste):
    """Guarda e mostra R² (treino e teste), RMSE e MAE (teste) de um modelo."""
    m = {"R² treino": r2_score(y_treino, prev_treino), "R² teste": r2_score(y_teste, prev_teste),
         "RMSE": np.sqrt(mean_squared_error(y_teste, prev_teste)),
         "MAE": mean_absolute_error(y_teste, prev_teste)}
    resultados[nome] = m
    print(f"{nome}: R² treino {m['R² treino']:.3f}, teste {m['R² teste']:.3f}; "
          f"RMSE {m['RMSE']:,.0f}; MAE {m['MAE']:,.0f}")
```

(sec-c14-5)=
## 14.5 Os modelos

Todos os modelos do scikit-learn se usam do mesmo jeito: cria-se o objeto, ajusta-se com `fit(X, y)` e prevê-se com `predict(X)`. Muda o que acontece dentro.

### 14.5.1 Regressão linear

A **regressão linear** supõe que o preço é uma soma ponderada das variáveis, $\hat y = b_0 + b_1 x_1 + \dots + b_9 x_9$, e escolhe os coeficientes $b_j$ que minimizam a soma dos quadrados dos erros no treino (o método dos mínimos quadrados):

```python
from sklearn.linear_model import LinearRegression

linear = LinearRegression().fit(X_treino_p, y_treino)
avaliar("linear", linear.predict(X_treino_p), linear.predict(X_teste_p))
```

```text
linear: R² treino 0.625, teste 0.614; RMSE 185,818; MAE 122,172
```

O modelo explica 61% da variação dos preços, com um erro típico de US\$ 122 mil a US\$ 186 mil. Os coeficientes estão em `linear.coef_`; como as variáveis foram padronizadas, cada um diz quantos dólares o preço muda quando a variável aumenta um desvio-padrão. Os maiores são os da latitude (US\$ 90 mil) e da nota de acabamento (US\$ 89 mil); o de quartos é **negativo** ($-$US\$ 14 mil): com a área fixa, mais quartos significam quartos menores. Treino e teste quase empatam: o modelo é simples demais para decorar os dados, e o limite dele é a própria forma de reta.

### 14.5.2 Regressão polinomial

A **regressão polinomial** é uma regressão linear sobre colunas novas: os quadrados, os cubos e os produtos das variáveis originais ($x_1^2$, $x_1x_2$, $x_1^2x_3$, ...). O modelo continua linear nos coeficientes, mas passa a representar curvas e interações, como "uma vista boa vale mais numa casa grande":

```python
from sklearn.preprocessing import PolynomialFeatures

poli = PolynomialFeatures(degree=3)
P_treino = poli.fit_transform(X_treino_p)
P_teste = poli.transform(X_teste_p)
print(P_treino.shape)
polinomial = LinearRegression().fit(P_treino, y_treino)
avaliar("polinomial (grau 3)", polinomial.predict(P_treino), polinomial.predict(P_teste))
```

```text
(16972, 220)
polinomial (grau 3): R² treino 0.761, teste 0.736; RMSE 153,560; MAE 96,431
```

Com grau 3, as 9 colunas viram 220 e o $R^2$ de teste sobe de 0,61 para 0,74. Mas aparece uma diferença entre treino e teste, e ela cresce com o grau. O painel esquerdo da Figura [%s](#fig-c14-4) mostra: com grau 4 (715 colunas), o treino melhora de novo e o teste não sai do lugar. É o primeiro sinal de **sobreajuste**.

### 14.5.3 Árvore de decisão

Uma **árvore de decisão** faz perguntas do tipo "a nota de acabamento é no máximo 8,5?" e, conforme a resposta, desce por um ramo até uma folha, que prevê a média dos preços das casas de treino que caíram ali. O algoritmo escolhe, a cada passo, a pergunta que mais reduz o erro. Uma árvore de profundidade 2, ajustada com as variáveis **sem** padronizar (as árvores não precisam disso, porque só comparam cada variável com um limite), mostra a ideia:

```python
from sklearn.tree import DecisionTreeRegressor, export_text

pequena = DecisionTreeRegressor(max_depth=2).fit(X_treino, y_treino)
print(export_text(pequena, feature_names=list(X.columns)))
```

```text
|--- grade <= 8.50
|   |--- lat <= 47.53
|   |   |--- value: [314898.09]
|   |--- lat >  47.53
|   |   |--- value: [524855.83]
|--- grade >  8.50
|   |--- sqft_living <= 3406.00
|   |   |--- value: [770768.94]
|   |--- sqft_living >  3406.00
|   |   |--- value: [1149612.93]
```

As duas primeiras perguntas são sobre o acabamento e a latitude (norte ou sul de Seattle), o que confirma o mapa. Sem limite de profundidade, a árvore continua perguntando até isolar quase cada casa:

```python
arvore = DecisionTreeRegressor(random_state=42).fit(X_treino_p, y_treino)
avaliar("árvore", arvore.predict(X_treino_p), arvore.predict(X_teste_p))
print(arvore.get_depth(), arvore.get_n_leaves())
arvore8 = DecisionTreeRegressor(max_depth=8, random_state=42).fit(X_treino_p, y_treino)
avaliar("árvore (prof. 8)", arvore8.predict(X_treino_p), arvore8.predict(X_teste_p))
```

```text
árvore: R² treino 0.999, teste 0.601; RMSE 188,933; MAE 111,411
37 16454
árvore (prof. 8): R² treino 0.790, teste 0.704; RMSE 162,759; MAE 97,539
```

Esse é o **sobreajuste** (*overfitting*) em estado puro. A árvore completa tem 37 níveis e 16.454 folhas para 16.972 casas: ela **decorou** o treino ($R^2 = 0{,}999$) e, nas casas novas, acerta menos que a regressão linear. Limitando a profundidade a 8, o treino piora e o teste melhora. O painel direito da Figura [%s](#fig-c14-4) mostra o padrão completo.

:::{figure} figuras/fig04_sobreajuste.png
:label: fig-c14-4
:width: 100%

$R^2$ no treino e no teste conforme a complexidade do modelo. Esquerda: grau da regressão polinomial (e o número de colunas que ele cria). Direita: profundidade máxima da árvore de decisão. O treino sempre melhora; o teste melhora até um ponto e depois piora.
:::

:::{tip} Ideia-chave
O desempenho que importa é o dos dados que o modelo **não viu**. Um modelo com $R^2$ alto no treino e bem mais baixo no teste decorou os dados em vez de aprender a relação. Compare sempre os dois números. E cuidado: se você escolhe a profundidade (ou o grau) olhando o teste, o teste deixa de ser independente; o certo é separar um terceiro grupo, de **validação**, ou usar validação cruzada (Exercício 13).
:::

### 14.5.4 Floresta aleatória

Uma **floresta aleatória** [@breiman2001] combina centenas de árvores profundas, cada uma treinada com uma amostra sorteada (com reposição) das casas de treino e, a cada pergunta, com um subconjunto sorteado das variáveis. Cada árvore sozinha sobreajusta, mas de um jeito diferente das outras; a **média** das previsões cancela boa parte desses erros.

```python
from sklearn.ensemble import RandomForestRegressor

floresta = RandomForestRegressor(n_estimators=300, random_state=42, n_jobs=2)
floresta.fit(X_treino_p, y_treino)
avaliar("floresta", floresta.predict(X_treino_p), floresta.predict(X_teste_p))
print(pd.Series(floresta.feature_importances_, index=X.columns).round(3).nlargest(3).to_string())
```

```text
floresta: R² treino 0.969, teste 0.786; RMSE 138,405; MAE 82,588
grade          0.355
lat            0.255
sqft_living    0.180
```

`n_estimators=300` é o número de árvores e `n_jobs=2` treina duas árvores ao mesmo tempo, em dois núcleos do processador (`n_jobs=-1` usaria todos, deixando o computador lento para o resto). A floresta é o melhor modelo até aqui no teste ($R^2 = 0{,}786$), e ainda assim a diferença para o treino é grande: ela também "decora" bastante, só que sem perder tanto nas casas novas. A **importância** de cada variável (`feature_importances_`, a fração da redução do erro que se deve a ela) coloca o acabamento, a latitude e a área na frente.

### 14.5.5 Rede neural

Uma **rede neural** de camadas densas transforma as 9 entradas em 100 valores intermediários, estes em outros 50 e, por fim, num único número, o preço. Cada valor intermediário (um "neurônio") é uma soma ponderada dos valores da camada anterior passada por uma função não linear, aqui a ReLU, $\max(0, s)$. Os milhares de pesos são ajustados aos poucos, a cada **época** (uma passada pelos dados de treino), na direção que reduz o erro.

As notas originais montavam essa rede com o TensorFlow/Keras, uma biblioteca grande, feita para redes profundas e para placas de vídeo. Para uma rede pequena com dados em tabela, o `MLPRegressor` do scikit-learn (*multilayer perceptron*) faz o mesmo trabalho com a interface que você já conhece, sem instalar mais nada. A arquitetura é a das notas (100 e 50 neurônios, ReLU); o otimizador (Adam, no lugar do RMSprop) e a função de erro (quadrático, no lugar do absoluto) são os padrões do scikit-learn. Dois cuidados: a rede aprende mal com um alvo na casa das centenas de milhares, por isso **padronizamos também o preço** e desfazemos a padronização nas previsões; e, para não sobreajustar, usamos a **parada antecipada** (`early_stopping=True`), que separa 10% do treino para validação e para quando o erro nesses dados deixa de melhorar.

```python
from sklearn.neural_network import MLPRegressor

media_y, desvio_y = y_treino.mean(), y_treino.std()
rede = MLPRegressor(hidden_layer_sizes=(100, 50), early_stopping=True,
                    max_iter=500, random_state=42)
rede.fit(X_treino_p, (y_treino - media_y) / desvio_y)
print("épocas:", rede.n_iter_)
avaliar("rede neural", rede.predict(X_treino_p) * desvio_y + media_y,
        rede.predict(X_teste_p) * desvio_y + media_y)
```

```text
épocas: 39
rede neural: R² treino 0.803, teste 0.770; RMSE 143,297; MAE 87,579
```

A Figura [%s](#fig-c14-5) mostra por que a parada importa: treinada por 300 épocas sem ela, a rede continua melhorando no treino (até $R^2 = 0{,}88$) enquanto piora no teste (de 0,77 para 0,74). As notas treinavam por 1.400 épocas.

:::{figure} figuras/fig05_rede_neural.png
:label: fig-c14-5
:width: 85%

$R^2$ da rede neural no treino e no teste ao longo de 300 épocas sem parada antecipada. A linha tracejada marca onde a parada antecipada, que olha só para uma parte do treino, interrompeu o ajuste. (O teste é usado aqui só para ilustrar; ele não participa de nenhuma escolha.)
:::

(sec-c14-6)=
## 14.6 Comparação e o que aprendemos

```python
print(pd.DataFrame(resultados).T.round(3))
```

```text
                     R² treino  R² teste        RMSE         MAE
linear                   0.625     0.614  185817.641  122172.176
polinomial (grau 3)      0.761     0.736  153559.904   96431.135
árvore                   0.999     0.601  188932.593  111411.227
árvore (prof. 8)         0.790     0.704  162758.589   97538.953
floresta                 0.969     0.786  138404.793   82587.744
rede neural              0.803     0.770  143297.349   87578.982
```

A floresta aleatória e a rede neural ficam na frente; a árvore sem limite, apesar do $R^2$ de treino quase perfeito, é a pior no teste. A Figura [%s](#fig-c14-6) compara as previsões da regressão linear e da floresta com os preços reais: a floresta se espalha bem menos em volta da diagonal, e a regressão linear chega a prever preços **negativos** para 9 casas baratas, algo que uma média de árvores nunca faz.

:::{figure} figuras/fig06_previsto_real.png
:label: fig-c14-6
:width: 100%

Preço previsto contra preço real nas 4.244 casas de teste (escalas logarítmicas), para a regressão linear e para a floresta aleatória. Num modelo perfeito, todos os pontos cairiam sobre a linha vermelha. As 9 previsões negativas da regressão linear não aparecem na escala log.
:::

Três conclusões honestas:

1. **O erro ainda é grande.** Na floresta, o erro absoluto mediano é de 11% do preço; numa casa de US\$ 450 mil, isso é uma incerteza de uns US\$ 50 mil. O modelo serve para uma primeira estimativa, não para fechar negócio.
2. **A seleção de variáveis custou caro.** Escolher as variáveis pela correlação linear descartou a longitude, a frente para a água e a idade. Com as 16 colunas, nas mesmas casas e com a mesma divisão, a floresta chega a $R^2 = 0{,}869$ no teste (RMSE de US\$ 108 mil): a floresta sabe usar relações que não são retas, e a correlação não as enxerga. Confira no caderno.
3. **Todos os números dependem do sorteio.** Com outra semente, os $R^2$ mudam na segunda casa decimal; diferenças desse tamanho entre modelos não devem ser levadas a sério sem repetir a divisão várias vezes.

Para usar o modelo depois, grave-o com o `joblib` (instalado junto com o scikit-learn), junto com o padronizador e a ordem das colunas, sem os quais ele não serve para nada:

```python
import joblib
Path("saidas").mkdir(exist_ok=True)
joblib.dump({"modelo": floresta, "padronizador": padronizador, "colunas": list(X.columns)},
            "saidas/modelo_casas.joblib")
pacote = joblib.load("saidas/modelo_casas.joblib")
casa = pd.DataFrame([{"sqft_living": 2000, "grade": 8, "sqft_above": 2000, "sqft_living15": 1900,
                      "bathrooms": 2.5, "view": 0, "sqft_basement": 0, "bedrooms": 3, "lat": 47.6}])
x = pacote["padronizador"].transform(casa[pacote["colunas"]])
print(f"US$ {pacote['modelo'].predict(x)[0]:,.0f}")
```

```text
US$ 567,478
```

As notas originais terminavam com a ideia de publicar o modelo num site, para qualquer pessoa digitar as características de uma casa e receber o preço. O arquivo gravado é o primeiro passo disso; o site em si fica fora do escopo deste livro.

(sec-c14-7)=
## 14.7 Prática computacional

O caderno `pratica.ipynb` refaz o estudo de ponta a ponta e propõe:

1. **Pré-processamento:** carregar os dados, criar a idade e testar as conversões.
2. **Exploração:** correlações, assimetria e os cortes, com testes que conferem o número de casas que sobram.
3. **Modelos:** os seis modelos comparados na [Seção 14.6](#sec-c14-6), com a mesma divisão e a mesma semente.
4. **Sobreajuste:** as curvas da Figura [%s](#fig-c14-4) e a comparação com e sem parada antecipada na rede neural.
5. **Melhorias:** as 16 colunas, a validação cruzada e o logaritmo do preço como alvo.

:::{note} Trabalhando com um assistente de programação
Peça ao assistente uma função `treinar_e_avaliar(modelo, X, y)` e escreva antes os testes: (i) com $y$ exatamente linear em $X$ (por exemplo, $y = 3x_1 - 2x_2 + 5$), a regressão linear dá $R^2 = 1$ no teste; (ii) com $y$ aleatório e independente de $X$, o $R^2$ de teste de qualquer modelo fica perto de zero ou negativo; (iii) com a mesma semente, duas execuções dão exatamente os mesmos números; (iv) o padronizador é ajustado só com o treino (teste: a média das colunas padronizadas do treino é zero, a do teste não precisa ser). Erros típicos dos assistentes neste assunto: padronizar antes de separar treino e teste; chamar `fit_transform` também no teste; relatar o $R^2$ do treino como se fosse a qualidade do modelo; escolher hiperparâmetros olhando o teste; esquecer `random_state` e obter números que não se repetem; e trazer TensorFlow para uma tarefa que o scikit-learn resolve.
:::

## Resumo do capítulo

1. Um projeto de ciência de dados passa por pré-processamento, exploração e modelagem; os dados vêm antes dos modelos.
2. Pré-processar é converter tipos (datas), criar variáveis (idade) e descartar o que não é quantidade (identificadores, códigos postais).
3. A correlação de Pearson mede relação **linear**; a assimetria mede caudas. Valores extremos se investigam um a um (33 quartos é um erro); o alvo não se corta.
4. Separe treino e teste antes de tudo, com semente fixa; padronize com a média e o desvio do treino.
5. $R^2$ mede a fração da variação explicada; RMSE e MAE medem o erro em unidades do alvo. Compare sempre treino e teste.
6. Modelos flexíveis (polinômios de grau alto, árvores profundas, redes treinadas demais) sobreajustam: decoram o treino e erram nos dados novos. Limite a complexidade, faça médias (florestas) ou pare antes (redes).
7. Neste conjunto, a floresta aleatória teve o melhor desempenho ($R^2$ de teste 0,79 com 9 variáveis, 0,87 com todas), com erro típico de 11% do preço.

## Glossário

**Alvo:** a variável que o modelo prevê. **Assimetria:** média dos cubos dos desvios padronizados; positiva quando há cauda longa à direita. **Árvore de decisão:** modelo que prevê por uma sequência de perguntas sobre as variáveis. **Coeficiente de determinação ($R^2$):** fração da variação do alvo explicada pelo modelo. **Correlação de Pearson:** medida, entre $-1$ e 1, de relação linear entre duas variáveis. **Época:** uma passada pelos dados de treino. **Floresta aleatória:** média de muitas árvores treinadas com amostras e variáveis sorteadas. **MAE:** erro absoluto médio. **Padronizar:** subtrair a média e dividir pelo desvio-padrão. **Parada antecipada:** interromper o treino quando o erro de validação para de cair. **Rede neural:** composição de somas ponderadas e funções não lineares, com pesos ajustados aos dados. **RMSE:** raiz do erro quadrático médio. **Semente:** número que fixa os sorteios. **Sobreajuste:** ajuste aos detalhes (e ao ruído) do treino que não se repete em dados novos. **Treino e teste:** dados usados para ajustar o modelo e para medi-lo. **Validação cruzada:** repetir a divisão treino/teste várias vezes e fazer a média das medidas.

## Exercícios

**Conceituais**

1. Por que o código postal foi descartado, se a localização é tão importante? Como você poderia usá-lo de forma correta?
2. Explique por que cortar as casas caras do conjunto (o alvo) é diferente de cortar as casas com 33 quartos.
3. Um modelo tem $R^2 = 0{,}95$ no treino e 0,60 no teste. Outro tem 0,72 e 0,70. Qual você usaria? Por quê?
4. Por que o padronizador é ajustado só com o treino? Dê um exemplo de vazamento de informação do teste para o treino que pudesse produzir um resultado muito otimista.
5. Uma variável tem correlação 0 com o preço. Isso prova que ela não ajuda a prever o preço? Use a longitude como exemplo.
6. O que significa um $R^2$ **negativo** no teste?

**Leia o código**

7. O que há de errado aqui? `P_teste = PolynomialFeatures(3).fit_transform(X_teste_p)` (depois de `poli.fit_transform(X_treino_p)`). Neste caso específico o resultado sai igual; por que, e por que mesmo assim o hábito é perigoso?
8. Sem rodar, quantas colunas `PolynomialFeatures(degree=2)` cria a partir de 3 colunas? (Conte a constante.)
9. Este trecho deveria medir o modelo, mas o número sai otimista demais. Ache o erro: `arvore.fit(X_treino_p, y_treino); print(r2_score(y_treino, arvore.predict(X_treino_p)))`.

**Computacionais (no caderno do capítulo)**

10. Refaça a comparação com as 16 colunas de `df` (mesmas casas, mesma semente). Quais modelos mais ganham? Qual variável sobe mais na importância da floresta?
11. Use o logaritmo do preço como alvo (`np.log(y)`), ajuste a regressão linear e a floresta e volte para dólares com `np.exp` antes de medir. O $R^2$ melhora? E as previsões negativas?
12. Repita a divisão treino/teste com 10 sementes diferentes e faça um gráfico do $R^2$ de teste de cada modelo. A ordem entre a floresta e a rede neural se mantém?
13. Use `cross_val_score` (de `sklearn.model_selection`) com 5 grupos para escolher a profundidade da árvore **sem** olhar o teste. A profundidade escolhida coincide com a da Figura [%s](#fig-c14-4)?

## Leituras recomendadas

* @james2021, caps. 2, 3 e 8: o equilíbrio entre viés e variância (a teoria do sobreajuste), a regressão linear e as árvores e florestas, com muita intuição e pouca matemática pesada.
* @geron2022, caps. 2 a 4, 6, 7 e 10: um projeto completo de previsão de preços de imóveis, muito parecido com este, e os mesmos modelos em scikit-learn; as redes neurais, em Keras.
* @vanderplas2016, cap. 5: introdução ao aprendizado de máquina com scikit-learn, com ênfase em validação.
* @breiman2001: o artigo que apresentou as florestas aleatórias.
* @pedregosa2011: o artigo que apresentou o scikit-learn.

## Fontes dos dados e das figuras

O conjunto *House Sales in King County, USA* foi publicado no Kaggle em 2016 pelo usuário `harlfoxem`, sob a licença CC0 (domínio público), segundo os metadados do Kaggle conferidos em dezembro de 2026; a cópia em `dados/` é idêntica, em tamanho, à do Kaggle. A origem primária (provavelmente os registros públicos de vendas do condado) não é informada pelo autor do conjunto; detalhes em `dados/LEIAME_dados.md`. Todas as figuras são geradas por `python gerar_figuras.py`.
