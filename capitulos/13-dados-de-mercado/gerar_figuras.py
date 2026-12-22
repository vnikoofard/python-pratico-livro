"""
Gera todas as figuras do Capítulo 13 (Pandas e dados do mercado financeiro).

Uso:  python gerar_figuras.py   (na pasta do capítulo)
Saída: pasta ./figuras/*.png e, no terminal, os números citados no texto.

Dados (pasta ./dados; ver dados/LEIAME_dados.md):
  - ibovespa_diario_1995_2026.csv    : fechamento diário do Ibovespa
  - dolar_ptax_1999_2025.csv         : PTAX de venda (R$/US$), Banco Central
  - petr4_intradiario_20200626.csv   : PETR4 minuto a minuto em 26/06/2020 (Alpha Vantage)
"""
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
import pandas as pd
from PIL import Image

AQUI = Path(__file__).resolve().parent
FIG = AQUI / "figuras"
DADOS = AQUI / "dados"
FIG.mkdir(exist_ok=True)

plt.rcParams.update({
    "figure.dpi": 110, "savefig.dpi": 160, "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.grid": True, "grid.alpha": 0.3,
})
AZUL, LARANJA, VERDE, VERMELHO, ROXO, CINZA = (
    "#2a6fdb", "#e8833a", "#2e9e5b", "#d64545", "#7b4fc9", "#666666")
SP = "America/Sao_Paulo"


def salvar(fig, nome):
    fig.tight_layout()
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    Image.open(FIG / nome).convert("RGB").save(FIG / nome)
    print("ok:", nome)


ibov = pd.read_csv(DADOS / "ibovespa_diario_1995_2026.csv", parse_dates=["data"],
                   index_col="data")["ibovespa"]
dolar = pd.read_csv(DADOS / "dolar_ptax_1999_2025.csv", parse_dates=["data"],
                    index_col="data")["ptax_venda"]
petr4 = pd.read_csv(DADOS / "petr4_intradiario_20200626.csv", parse_dates=["date"],
                    index_col="date").sort_index()
petr4.columns = ["abertura", "maxima", "minima", "fechamento", "volume"]
petr4.index = petr4.index.tz_convert(SP)
fech = petr4["fechamento"]

# ---------------------------------------------------------------------------
# Figura 1: anatomia de um DataFrame (ilustrativo)
# ---------------------------------------------------------------------------
linhas = [["0", "Sophia", "5", "[Julia, Alice, Heitor]"],
          ["1", "Julia", "6", "[Sophia, Alice, Amanda]"],
          ["2", "Heitor", "5", "[Sophia, Daniel, Amanda, Rafael]"]]
cab = ["", "nome", "idade", "amigos"]
larg = [0.7, 1.5, 1.1, 3.6]
x0 = [sum(larg[:j]) for j in range(4)]
fig, ax = plt.subplots(figsize=(9, 3.6))
ax.set_xlim(-1.6, sum(larg) + 2.4)
ax.set_ylim(-1.3, 4.6)
ax.axis("off")
for j, texto in enumerate(cab):                       # rótulos das colunas
    if texto:
        ax.add_patch(plt.Rectangle((x0[j], 3), larg[j], 1, fc="#fde9d9", ec=CINZA))
        ax.text(x0[j] + larg[j] / 2, 3.5, texto, ha="center", va="center", weight="bold")
for i, linha in enumerate(linhas):
    y = 2 - i
    for j, texto in enumerate(linha):
        cor = "#e3ecfb" if j == 0 else ("#e4f4ea" if j == 2 else "white")
        ax.add_patch(plt.Rectangle((x0[j], y), larg[j], 1, fc=cor, ec=CINZA))
        ax.text(x0[j] + larg[j] / 2, y + 0.5, texto, ha="center", va="center",
                family="monospace", weight="bold" if j == 0 else "normal")
ax.annotate("índice (rótulos das linhas)\ndf.index", xy=(0.35, 0.0), xytext=(-1.5, -1.1),
            color=AZUL, ha="left", arrowprops=dict(arrowstyle="->", color=AZUL))
ax.annotate("rótulos das colunas\ndf.columns", xy=(x0[3] + 0.4, 3.9), xytext=(x0[3] + 1.2, 4.3),
            color=LARANJA, arrowprops=dict(arrowstyle="->", color=LARANJA))
ax.annotate("uma coluna é uma Series\ndf[\"idade\"]", xy=(x0[2] + larg[2] / 2, 0.0),
            xytext=(x0[2] - 0.2, -1.1), color=VERDE,
            arrowprops=dict(arrowstyle="->", color=VERDE))
ax.annotate("um elemento\ndf.at[2, \"amigos\"]", xy=(x0[3] + larg[3] - 0.2, 0.3),
            xytext=(sum(larg) + 0.2, 1.2), color=ROXO,
            arrowprops=dict(arrowstyle="->", color=ROXO))
salvar(fig, "fig01_anatomia_dataframe.png")

# ---------------------------------------------------------------------------
# Figura 2: Ibovespa diário e média móvel de 200 dias
# ---------------------------------------------------------------------------
media200 = ibov.rolling(window=200).mean()
mensal = ibov.resample("ME").last()
fig, ax = plt.subplots(figsize=(10, 4.2))
ax.plot(ibov.index, ibov, color=AZUL, lw=0.7, label="fechamento diário")
ax.plot(media200.index, media200, color=LARANJA, lw=1.6, label="média móvel de 200 dias")
ax.set_yscale("log")
ax.set_ylabel("pontos (escala log)")
ax.set_title("Ibovespa, 1995–2026")
for data, texto in [("2008-10-27", "out/2008"), ("2020-03-23", "mar/2020")]:
    ax.annotate(texto, xy=(pd.Timestamp(data), ibov.loc[data]),
                xytext=(pd.Timestamp(data) - pd.Timedelta(days=900), ibov.loc[data] / 2.2),
                arrowprops=dict(arrowstyle="->", color=CINZA), color=CINZA)
ax.legend(loc="upper left")
salvar(fig, "fig02_ibovespa_media_movel.png")
print(f"  Ibovespa: {len(ibov)} dias, {len(mensal)} meses; último {ibov.index[-1].date()} "
      f"{ibov.iloc[-1]:.0f}; média 200d {media200.iloc[-1]:.0f}")

# ---------------------------------------------------------------------------
# Figura 3: dólar (PTAX), diário e mensal
# ---------------------------------------------------------------------------
dolar_mensal = dolar.resample("ME").last()
fig, ax = plt.subplots(1, 2, figsize=(11, 4), gridspec_kw={"width_ratios": [2, 1]})
ax[0].plot(dolar.index, dolar, color=VERDE, lw=0.7, label="PTAX diária")
ax[0].plot(dolar_mensal.index, dolar_mensal, color=ROXO, lw=1.2, label="último dia de cada mês")
ax[0].set_ylabel("R\\$ por US\\$")
ax[0].set_title("Dólar comercial (PTAX de venda), 1999–2025")
ax[0].legend(loc="upper left")
ano = dolar.loc["2020"]
ax[1].plot(ano.index, ano, color=VERDE, lw=1)
maximo = ano.idxmax()
ax[1].plot(maximo, ano.max(), "o", color=VERMELHO)
ax[1].annotate(f"máximo: {ano.max():.4f}\n{maximo:%d/%m}".replace(".", ","),
               xy=(maximo, ano.max()), xytext=(maximo + pd.Timedelta(days=40), ano.max() - 0.15),
               color=VERMELHO)
ax[1].set_title("O ano de 2020: dolar.loc[\"2020\"]")
ax[1].xaxis.set_major_formatter(mdates.DateFormatter("%m/%y"))
salvar(fig, "fig03_dolar_ptax.png")
print(f"  PTAX 2020: mín {ano.min():.4f}, máx {ano.max():.4f} em {maximo.date()}")

# ---------------------------------------------------------------------------
# Figura 4: PETR4 minuto a minuto e a média móvel de 45 minutos (certa e errada)
# ---------------------------------------------------------------------------
media45 = fech.rolling(window=45).mean()
errada = fech.sort_index(ascending=False).rolling(window=45).mean().sort_index()
fig, ax = plt.subplots(figsize=(10, 4))
ax.plot(fech.index, fech, color=AZUL, lw=0.9, label="fechamento de cada minuto")
ax.plot(media45.index, media45, color=LARANJA, lw=2, label="média móvel de 45 min (dados em ordem)")
ax.plot(errada.index, errada, color=VERMELHO, lw=1.5, ls="--",
        label="a mesma conta com os dados do mais novo ao mais antigo")
ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M", tz=SP))
ax.set_ylabel("R$")
ax.set_xlabel("horário de Brasília, 26/06/2020")
ax.set_title("PETR4 no pregão de 26/06/2020 (amostra da Alpha Vantage)")
ax.legend(loc="upper right", fontsize=9)
salvar(fig, "fig04_petr4_media_movel.png")
print(f"  PETR4: {len(fech)} minutos, de {fech.index[0]:%H:%M} a {fech.index[-1]:%H:%M:%S}; "
      f"mín {fech.min()} máx {fech.max()}")

# ---------------------------------------------------------------------------
# Figura 5: velas de 15 minutos (resample) e volume
# ---------------------------------------------------------------------------
velas = petr4.resample("15min").agg({"abertura": "first", "maxima": "max", "minima": "min",
                                     "fechamento": "last", "volume": "sum"})
fig, (ax, axv) = plt.subplots(2, 1, figsize=(10, 5), sharex=True,
                              gridspec_kw={"height_ratios": [3, 1]})
largura = pd.Timedelta(minutes=10)
for t, v in velas.iterrows():
    cor = VERDE if v["fechamento"] >= v["abertura"] else VERMELHO
    centro = t + pd.Timedelta(minutes=7.5)
    ax.vlines(centro, v["minima"], v["maxima"], color=cor, lw=1)
    base = min(v["abertura"], v["fechamento"])
    altura = max(abs(v["fechamento"] - v["abertura"]), 0.004)
    ax.bar(centro, altura, width=largura, bottom=base, color=cor, edgecolor=cor)
    axv.bar(centro, v["volume"] / 1e6, width=largura, color=cor, alpha=0.7)
ax.set_ylabel("R$")
ax.set_title("PETR4 em 26/06/2020: velas de 15 minutos (verde: subiu; vermelho: caiu)")
axv.set_ylabel("volume\n(milhões)")
axv.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M", tz=SP))
axv.set_xlabel("horário de Brasília")
salvar(fig, "fig05_velas_petr4.png")
print(f"  {len(velas)} velas de 15 min")

# ---------------------------------------------------------------------------
# Figura 6: variação minuto a minuto e dois limites de alerta
# ---------------------------------------------------------------------------
var = fech.pct_change() * 100
fig, ax = plt.subplots(figsize=(10, 4))
ax.bar(var.index, var, width=pd.Timedelta(minutes=0.8), color=AZUL)
for limite, cor in [(0.04, VERMELHO), (0.2, VERDE)]:
    n = int((var.abs() > limite).sum())
    ax.axhline(limite, color=cor, ls="--", lw=1.2,
               label=f"limite ±{limite:.2f}%: {n} alertas".replace(".", ","))
    ax.axhline(-limite, color=cor, ls="--", lw=1.2)
ax.xaxis.set_major_formatter(mdates.DateFormatter("%H:%M", tz=SP))
ax.set_ylabel("variação em 1 minuto (%)")
ax.set_xlabel("horário de Brasília, 26/06/2020")
ax.set_title(f"PETR4: variação do fechamento de um minuto para o seguinte ({var.notna().sum()} variações)")
ax.legend(loc="upper right")
salvar(fig, "fig06_alertas.png")
print(f"  variações não nulas: {(var.dropna() != 0).sum()}; tique mínimo / preço = "
      f"{0.01 / fech.mean() * 100:.3f}%")
