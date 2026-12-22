"""Monitora a cotação do dólar (USD/BRL) pela API da Alpha Vantage e avisa quando ela muda muito.

Uso (na pasta do capítulo):

    python programas/monitorar_cotacao.py                 # consulta a API a cada 60 s
    python programas/monitorar_cotacao.py --limite 0.001  # avisa acima de 0,1% entre leituras
    python programas/monitorar_cotacao.py --simular       # repete o pregão de PETR4 de 26/06/2020,
                                                          # gravado em dados/, sem internet

A chave da API é lida da variável de ambiente ALPHAVANTAGE_API_KEY (Seção 13.5). A chave
gratuita permite 25 consultas por dia: com 60 s entre leituras, ela acaba em 25 minutos.
Interrompa com Ctrl+C. Cada leitura é acrescentada a saidas/monitor.csv.
"""
import argparse
import json
import os
import time
from pathlib import Path
from urllib.parse import urlencode
from urllib.request import urlopen

import pandas as pd

URL_BASE = "https://www.alphavantage.co/query"
PASTA = Path(__file__).resolve().parent.parent      # a pasta do capítulo


def ler_dolar(chave):
    """Uma leitura da cotação USD/BRL: devolve (instante em UTC, cotação)."""
    url = URL_BASE + "?" + urlencode({"function": "CURRENCY_EXCHANGE_RATE", "from_currency": "USD",
                                      "to_currency": "BRL", "apikey": chave})
    with urlopen(url, timeout=30) as resposta:
        dados = json.loads(resposta.read().decode("utf-8"))
    if "Realtime Currency Exchange Rate" not in dados:     # limite atingido ou chave errada
        raise RuntimeError(f"Alpha Vantage: {dados}")
    taxa = dados["Realtime Currency Exchange Rate"]
    instante = pd.Timestamp(taxa["6. Last Refreshed"], tz="UTC")
    return instante, float(taxa["5. Exchange Rate"])


def leituras_gravadas():
    """Fechamentos do pregão de PETR4 de 26/06/2020, minuto a minuto (modo --simular)."""
    tabela = pd.read_csv(PASTA / "dados" / "petr4_intradiario_20200626.csv",
                         parse_dates=["date"], index_col="date").sort_index()
    return tabela["4. close"]


def variacao(anterior, atual):
    """Variação relativa entre duas leituras (0.01 = 1%)."""
    return atual / anterior - 1


def deve_alertar(anterior, atual, limite):
    """True se a variação, em valor absoluto, passou do limite."""
    return anterior is not None and abs(variacao(anterior, atual)) > limite


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--limite", type=float, default=0.002, help="variação que dispara o alerta")
    parser.add_argument("--intervalo", type=float, default=60, help="segundos entre leituras")
    parser.add_argument("--simular", action="store_true", help="usa os dados gravados, sem internet")
    args = parser.parse_args()

    if args.simular:
        gravadas, pausa = leituras_gravadas(), 0.01
    else:
        chave = os.environ.get("ALPHAVANTAGE_API_KEY")
        if not chave:
            raise SystemExit("Defina a variável de ambiente ALPHAVANTAGE_API_KEY (Seção 13.5).")
        pausa = args.intervalo

    saida = PASTA / "saidas" / "monitor.csv"
    saida.parent.mkdir(exist_ok=True)
    anterior, alertas, i = None, 0, 0
    try:
        while True:
            if args.simular:
                if i == len(gravadas):
                    break
                instante, valor = gravadas.index[i], gravadas.iloc[i]
                i += 1
            else:
                instante, valor = ler_dolar(chave)
            with open(saida, "a", encoding="utf-8") as arquivo:
                arquivo.write(f"{instante.isoformat()},{valor}\n")
            if deve_alertar(anterior, valor, args.limite):
                alertas += 1
                print(f"\a{instante:%H:%M:%S}  {valor:.4f}  ALERTA: {variacao(anterior, valor):+.2%}")
            elif not args.simular:
                print(f"{instante:%H:%M:%S}  {valor:.4f}")
            anterior = valor
            time.sleep(pausa)
    except KeyboardInterrupt:          # Ctrl+C encerra o monitor
        pass
    print(f"Fim: {alertas} alertas. Leituras em {saida.relative_to(PASTA)}.")


if __name__ == "__main__":
    main()
