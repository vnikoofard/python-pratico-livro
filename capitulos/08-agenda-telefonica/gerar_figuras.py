"""
Gera todas as figuras do Capítulo 8 (Dicionários e JSON: uma agenda telefônica).

Uso, na raiz do repositório (tela virtual, para as capturas de janelas):
    LANG=pt_BR.UTF-8 xvfb-run -a -s "-screen 0 1920x1080x24" .venv-tk/bin/python capitulos/08-agenda-telefonica/gerar_figuras.py
Saída: pasta ./figuras/*.png

As Figuras 8.1 e 8.2 são diagramas desenhados com Matplotlib (dados fictícios). A Figura
8.3 é uma captura real da janela de programas/agenda_janela.py, aberta com a agenda
fictícia de dados/agenda_exemplo.json (usa ferramentas/captura_tk.py e precisa de uma
tela). A Figura 8.4 usa dados/casos_covid_sp_2020.json (origem em dados/LEIAME_dados.md).
"""
import json
import sys
from datetime import date
from pathlib import Path

import matplotlib.dates as mdates
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

AQUI = Path(__file__).resolve().parent
RAIZ = AQUI.parents[1]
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


def salvar(fig, nome):
    fig.savefig(FIG / nome, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    print("ok:", nome)


def caixa(ax, x, y, texto, cor, w=2.2, h=0.6, mono=True, fonte=11):
    ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.04",
                                fc="white", ec=cor, lw=1.5))
    ax.text(x, y, texto, ha="center", va="center", fontsize=fonte,
            family="monospace" if mono else None)


def seta(ax, a, b, cor=CINZA, texto=None, dy=0.18, estilo="-|>"):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=estilo, mutation_scale=14, color=cor, lw=1.4))
    if texto:
        ax.text((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + dy, texto, ha="center", fontsize=10,
                color=cor, family="monospace")


# ---------------------------------------------------------------- 8.1 lista x dicionário
def fig_lista_dicionario():
    fig, ax = plt.subplots(figsize=(10, 3.8))
    ax.set_xlim(0, 10.4)
    ax.set_ylim(0, 4.3)
    ax.axis("off")
    ax.text(2.4, 4.0, "lista: posição → valor", ha="center", fontsize=12, color=AZUL,
            weight="bold")
    ax.text(7.6, 4.0, "dicionário: chave → valor", ha="center", fontsize=12, color=LARANJA,
            weight="bold")
    valores = ['"(21) 90000-0001"', '"(21) 90000-0002"', '"(21) 3000-0003"']
    nomes = ['"ana souza"', '"bruno lima"', '"carla dias"']
    for i, (nome, valor) in enumerate(zip(nomes, valores)):
        y = 3.1 - i * 1.0
        caixa(ax, 0.75, y, str(i), AZUL, w=0.7)
        caixa(ax, 3.0, y, valor, AZUL, w=2.7, fonte=10)
        seta(ax, (1.15, y), (1.6, y), AZUL)
        caixa(ax, 6.2, y, nome, LARANJA, w=2.1, fonte=10)
        caixa(ax, 9.0, y, valor, LARANJA, w=2.7, fonte=10)
        seta(ax, (7.3, y), (7.6, y), LARANJA)
    ax.text(2.2, 0.1, "telefones[1]  →  \"(21) 90000-0002\"", ha="center", family="monospace",
            fontsize=10.5)
    ax.text(7.6, 0.1, "agenda[\"bruno lima\"]  →  \"(21) 90000-0002\"", ha="center",
            family="monospace", fontsize=10.5)
    salvar(fig, "fig01_lista_dicionario.png")


# ---------------------------------------------------------------- 8.2 ciclo JSON
def fig_ciclo_json():
    fig, ax = plt.subplots(figsize=(10.5, 4.2))
    ax.set_xlim(0, 10.5)
    ax.set_ylim(0, 4.4)
    ax.axis("off")
    arquivo = ('{\n  "ana souza": "(21) 90000-0001",\n'
               '  "bruno lima": "(21) 90000-0002"\n}')
    memoria = ("{'ana souza': '(21) 90000-0001',\n"
               " 'bruno lima': '(21) 90000-0002'}")
    ax.add_patch(FancyBboxPatch((0.2, 1.3), 3.8, 1.9, boxstyle="round,pad=0.05",
                                fc="#fdf1e7", ec=LARANJA, lw=1.5))
    ax.text(2.1, 3.55, "no disco: saidas/agenda.json (texto)", ha="center", color=LARANJA,
            weight="bold")
    ax.text(0.4, 2.25, arquivo, va="center", family="monospace", fontsize=9.5)
    ax.add_patch(FancyBboxPatch((6.3, 1.5), 4.0, 1.5, boxstyle="round,pad=0.05",
                                fc="#eef3fc", ec=AZUL, lw=1.5))
    ax.text(8.3, 3.55, "na memória: dict do Python", ha="center", color=AZUL, weight="bold")
    ax.text(6.45, 2.25, memoria, va="center", family="monospace", fontsize=9.5)
    seta(ax, (4.2, 2.75), (6.15, 2.75), VERDE, "json.load", dy=0.2)
    seta(ax, (6.15, 1.75), (4.2, 1.75), VERMELHO, "json.dump", dy=-0.35)
    ax.text(8.3, 0.75, 'agenda["carla dias"] = "(21) 3000-0003"', ha="center",
            family="monospace", fontsize=9.5, color=CINZA)
    seta(ax, (8.3, 1.0), (8.3, 1.42), CINZA, estilo="-|>")
    ax.text(8.3, 0.3, "o programa altera o dicionário", ha="center", fontsize=10, color=CINZA)
    ax.text(2.1, 0.75, 'with open(..., "r") / open(..., "w")', ha="center",
            family="monospace", fontsize=9.5, color=CINZA)
    salvar(fig, "fig02_ciclo_json.png")


# ---------------------------------------------------------------- 8.3 janela
def fig_janela():
    import tkinter as tk  # noqa: F401
    sys.path.insert(0, str(RAIZ / "ferramentas"))
    sys.path.insert(0, str(AQUI / "programas"))
    from captura_tk import capturar
    import agenda_janela

    janela = agenda_janela.criar_janela(DADOS / "agenda_exemplo.json")

    def preparar():
        janela.campos["nome"].set("Bruno Lima")
        janela.campos["buscar"]()

    capturar(janela, FIG / "fig03_agenda_janela.png", preparar=preparar)


# ---------------------------------------------------------------- 8.4 dados em JSON
def fig_covid():
    with open(DADOS / "casos_covid_sp_2020.json", encoding="utf-8") as arquivo:
        dados = json.load(arquivo)
    chaves = list(dados["data"])
    dias = [date.fromisoformat(dados["data"][c]) for c in chaves]
    casos = [dados["casosNovos"][c] for c in chaves]
    obitos = [dados["obitosNovos"][c] for c in chaves]
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(11, 3.9))
    a1.bar(dias, casos, color=AZUL, width=0.8)
    a1.set_title("Casos novos por dia")
    a2.bar(dias, obitos, color=VERMELHO, width=0.8)
    a2.set_title("Óbitos novos por dia")
    for ax in (a1, a2):
        ax.xaxis.set_major_formatter(mdates.DateFormatter("%d/%m"))
        ax.set_xlabel("data de divulgação (2020)")
    maior = max(chaves, key=lambda c: dados["casosNovos"][c])
    a1.annotate(f'{dados["casosNovos"][maior]} em\n{dados["data"][maior]}',
                xy=(date.fromisoformat(dados["data"][maior]), dados["casosNovos"][maior]),
                xytext=(date(2020, 3, 5), 1300), arrowprops=dict(arrowstyle="->"))
    fig.suptitle("Estado de São Paulo, 30/01 a 20/04/2020", y=1.01)
    fig.tight_layout()
    salvar(fig, "fig04_casos_covid_sp.png")


if __name__ == "__main__":
    fig_lista_dicionario()
    fig_ciclo_json()
    fig_covid()
    fig_janela()
