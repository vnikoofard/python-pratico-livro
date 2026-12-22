"""
Gera todas as figuras do Capítulo 14 (Ciência de dados: um estudo de caso).

Uso:  python gerar_figuras.py   (na pasta do capítulo; leva cerca de um minuto)
Saída: pasta ./figuras/*.png e, no terminal, os números citados no texto.

Dados: dados/kc_house_data.csv, vendas de casas em King County (EUA), maio de 2014 a maio de 2015
(ver dados/LEIAME_dados.md). O pré-processamento e a divisão treino/teste são os mesmos do texto
e do caderno (semente 42).
"""
import warnings
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from matplotlib.colors import LogNorm
from PIL import Image
from sklearn.ensemble import RandomForestRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
from sklearn.model_selection import train_test_split
from sklearn.neural_network import MLPRegressor
from sklearn.preprocessing import PolynomialFeatures, StandardScaler
from sklearn.tree import DecisionTreeRegressor

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
FIG.mkdir(exist_ok=True)
plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.3,
})
AZUL, LARANJA, VERDE, VERMELHO, ROXO, CINZA = (
    "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#7b4fc9", "#666666")


def salvar(fig, nome):
    fig.tight_layout()
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(FIG / nome).convert("RGB").save(FIG / nome)
    print("ok:", nome)


# ---------------------------------------------------------------------------
# Dados e pré-processamento (como no texto)
# ---------------------------------------------------------------------------
king = pd.read_csv(AQUI / "dados" / "kc_house_data.csv")
king["date"] = pd.to_datetime(king["date"], format="%Y%m%dT%H%M%S")
king["age"] = king["date"].dt.year - king["yr_built"]
df = king.drop(columns=["id", "date", "zipcode", "yr_renovated", "yr_built"])
corr = df.corr()
r_preco = corr["price"].sort_values(ascending=False)
important = df[r_preco[r_preco.abs() > 0.3].index.to_list()]
CORTES = {"sqft_living": 5230, "bedrooms": 11, "sqft_basement": 1740, "sqft_above": 4400}
for coluna, limite in CORTES.items():
    important = important[important[coluna] < limite]

X = important.drop(columns="price")
y = important["price"]
X_treino, X_teste, y_treino, y_teste = train_test_split(X, y, test_size=0.2, random_state=42)
padronizador = StandardScaler().fit(X_treino)
X_treino_p, X_teste_p = padronizador.transform(X_treino), padronizador.transform(X_teste)

# ---------------------------------------------------------------------------
# Figura 1: "mapa" das vendas (latitude x longitude, cor = preço)
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(8, 6.5))
ordem = king.sort_values("price")                  # as casas caras por cima
pts = ax.scatter(ordem["long"], ordem["lat"], c=ordem["price"], s=2, cmap="viridis",
                 norm=LogNorm(vmin=1e5, vmax=3e6))
barra = fig.colorbar(pts, ax=ax, shrink=0.75)
barra.set_label("preço de venda (US$, escala log)")
ax.set_xlabel("longitude (graus)")
ax.set_ylabel("latitude (graus)")
ax.set_aspect(1 / np.cos(np.radians(47.5)))         # um grau de longitude é menor que um de latitude
n_casas = f"{len(king):,}".replace(",", ".")
ax.set_title(f"{n_casas} casas vendidas em King County, 2014–2015")
ax.annotate("Seattle (centro)", xy=(-122.335, 47.608), xytext=(-122.62, 47.73),
            arrowprops=dict(arrowstyle="->", color=VERMELHO), color=VERMELHO,
            bbox=dict(fc="white", ec="none", alpha=0.8))
ax.annotate("Lago Washington", xy=(-122.26, 47.62), xytext=(-121.95, 47.66),
            arrowprops=dict(arrowstyle="->", color=CINZA), color=CINZA,
            bbox=dict(fc="white", ec="none", alpha=0.8))
salvar(fig, "fig01_mapa_precos.png")

# ---------------------------------------------------------------------------
# Figura 2: matriz de correlação
# ---------------------------------------------------------------------------
fig, ax = plt.subplots(figsize=(10, 8.5))
im = ax.imshow(corr, cmap="RdBu_r", vmin=-1, vmax=1)
ax.set_xticks(range(len(corr)), corr.columns, rotation=90)
ax.set_yticks(range(len(corr)), corr.columns)
ax.grid(False)
for i in range(len(corr)):
    for j in range(len(corr)):
        v = corr.iloc[i, j]
        ax.text(j, i, f"{v:.1f}".replace("-0.0", "0.0").replace(".", ","), ha="center",
                va="center", fontsize=7, color="white" if abs(v) > 0.6 else "black")
fig.colorbar(im, ax=ax, shrink=0.8, label="coeficiente de correlação de Pearson")
ax.set_title("Correlações entre as variáveis (df.corr())")
salvar(fig, "fig02_correlacoes.png")

# ---------------------------------------------------------------------------
# Figura 3: distribuições e cortes de valores extremos
# ---------------------------------------------------------------------------
fig, axs = plt.subplots(2, 3, figsize=(12, 6.5))
ax = axs[0, 0]
ax.hist(df["price"] / 1e6, bins=100, color=AZUL)
ax.set_title(f"price (alvo; assimetria {df['price'].skew():.1f})".replace(".", ","))
ax.set_xlabel("milhões de US$")
for ax, coluna in zip([axs[0, 1], axs[1, 0], axs[1, 1]], ["sqft_living", "sqft_basement", "sqft_above"]):
    dados = df[coluna] if coluna != "sqft_basement" else df.loc[df[coluna] > 0, coluna]
    ax.hist(dados, bins=80, color=AZUL)
    ax.axvline(CORTES[coluna], color=VERMELHO, ls="--", label=f"corte em {CORTES[coluna]}")
    fora = (df[coluna] >= CORTES[coluna]).sum()
    ax.set_title(f"{coluna}{' > 0' if coluna == 'sqft_basement' else ''}: {fora} acima do corte")
    ax.set_xlabel("pés quadrados")
    ax.legend(fontsize=9)
ax = axs[0, 2]
cont = df["bedrooms"].value_counts().sort_index()
ax.bar(cont.index, cont.values, color=AZUL, width=0.8)
ax.set_yscale("log")
ax.axvline(CORTES["bedrooms"] - 0.5, color=VERMELHO, ls="--", label="corte em 11")
ax.annotate("33 quartos\ne 1.620 pés²", xy=(33, 1), xytext=(22, 30),
            arrowprops=dict(arrowstyle="->", color=VERMELHO), color=VERMELHO)
ax.set_title("bedrooms (escala log)")
ax.set_xlabel("quartos")
ax.legend(fontsize=9)
ax = axs[1, 2]
cont = df["view"].value_counts().sort_index()
ax.bar(cont.index, cont.values, color=AZUL)
ax.set_title("view: nota da vista, 0 a 4")
ax.set_xlabel("nota")
salvar(fig, "fig03_distribuicoes.png")

# ---------------------------------------------------------------------------
# Figura 4: sobreajuste: grau do polinômio e profundidade da árvore
# ---------------------------------------------------------------------------
graus, r2p = [1, 2, 3, 4], []
for g in graus:
    poli = PolynomialFeatures(degree=g)
    a, b = poli.fit_transform(X_treino_p), poli.transform(X_teste_p)
    m = LinearRegression().fit(a, y_treino)
    r2p.append((r2_score(y_treino, m.predict(a)), r2_score(y_teste, m.predict(b)), a.shape[1]))
prof = list(range(1, 26))
r2a = []
for d in prof:
    m = DecisionTreeRegressor(max_depth=d, random_state=42).fit(X_treino_p, y_treino)
    r2a.append((r2_score(y_treino, m.predict(X_treino_p)), r2_score(y_teste, m.predict(X_teste_p))))
fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.2))
ax1.plot(graus, [v[0] for v in r2p], "o-", color=AZUL, label="treino")
ax1.plot(graus, [v[1] for v in r2p], "s-", color=LARANJA, label="teste")
for g, v in zip(graus, r2p):
    ax1.annotate(f"{v[2]} colunas", (g, v[1]), textcoords="offset points", xytext=(-8, 6),
                 ha="right", fontsize=8, color=CINZA)
ax1.set_xticks(graus)
ax1.set_xlabel("grau do polinômio")
ax1.set_ylabel("$R^2$")
ax1.set_title("Regressão polinomial")
ax1.legend()
ax2.plot(prof, [v[0] for v in r2a], "o-", ms=3, color=AZUL, label="treino")
ax2.plot(prof, [v[1] for v in r2a], "s-", ms=3, color=LARANJA, label="teste")
melhor = int(np.argmax([v[1] for v in r2a]))
ax2.axvline(prof[melhor], color=CINZA, ls=":")
ax2.set_xlabel("profundidade máxima da árvore (max_depth)")
ax2.set_title(f"Árvore de decisão (melhor no teste: {prof[melhor]})")
ax2.legend()
salvar(fig, "fig04_sobreajuste.png")
print("  polinômio:", [(g, round(v[0], 3), round(v[1], 3), v[2]) for g, v in zip(graus, r2p)])
print("  árvore: melhor profundidade", prof[melhor], [round(v, 3) for v in r2a[melhor]])

# ---------------------------------------------------------------------------
# Figura 5: a rede neural época a época (ilustração do sobreajuste)
# ---------------------------------------------------------------------------
media_y, desvio_y = y_treino.mean(), y_treino.std()
z_treino = (y_treino - media_y) / desvio_y
rede = MLPRegressor(hidden_layer_sizes=(100, 50), random_state=42)
epocas, hist = 300, []
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    for _ in range(epocas):
        rede.partial_fit(X_treino_p, z_treino)
        hist.append((r2_score(y_treino, rede.predict(X_treino_p) * desvio_y + media_y),
                     r2_score(y_teste, rede.predict(X_teste_p) * desvio_y + media_y)))
hist = np.array(hist)
rede_es = MLPRegressor(hidden_layer_sizes=(100, 50), early_stopping=True, max_iter=500,
                       random_state=42).fit(X_treino_p, z_treino)
fig, ax = plt.subplots(figsize=(9, 4))
ax.plot(range(1, epocas + 1), hist[:, 0], color=AZUL, label="treino")
ax.plot(range(1, epocas + 1), hist[:, 1], color=LARANJA, label="teste")
ax.axvline(rede_es.n_iter_, color=VERDE, ls="--",
           label=f"parada antecipada (early_stopping): época {rede_es.n_iter_}")
ax.set_ylim(0.6, 1.0)
ax.set_xlabel("época (passadas pelos dados de treino)")
ax.set_ylabel("$R^2$")
ax.set_title("Rede neural (100 e 50 neurônios): o ajuste ao treino continua melhorando, o teste não")
ax.legend(loc="lower right")
salvar(fig, "fig05_rede_neural.png")
print(f"  rede: época do melhor teste {hist[:, 1].argmax() + 1} (R2 {hist[:, 1].max():.3f}); "
      f"final treino {hist[-1, 0]:.3f} teste {hist[-1, 1]:.3f}; early stopping em {rede_es.n_iter_}")

# ---------------------------------------------------------------------------
# Figura 6: previsto contra real, regressão linear e floresta aleatória
# ---------------------------------------------------------------------------
linear = LinearRegression().fit(X_treino_p, y_treino)
floresta = RandomForestRegressor(n_estimators=300, random_state=42, n_jobs=2).fit(X_treino_p, y_treino)
fig, axs = plt.subplots(1, 2, figsize=(11, 5), sharex=True, sharey=True)
for ax, modelo, nome, cor in [(axs[0], linear, "Regressão linear", AZUL),
                              (axs[1], floresta, "Floresta aleatória", VERDE)]:
    prev = modelo.predict(X_teste_p)
    ax.scatter(y_teste / 1e3, prev / 1e3, s=3, alpha=0.4, color=cor)
    ax.plot([50, 4000], [50, 4000], color=VERMELHO, lw=1, label="previsto = real")
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.set_title(f"{nome}: $R^2$ = {r2_score(y_teste, prev):.3f}".replace(".", ","))
    ax.set_xlabel("preço real (mil US$)")
    ax.legend(loc="upper left")
    print(f"  {nome}: previsões negativas: {(prev < 0).sum()}")
axs[0].set_ylabel("preço previsto (mil US$)")
axs[0].set_ylim(50, 4000)
salvar(fig, "fig06_previsto_real.png")
