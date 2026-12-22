# Programas do Capítulo 13

Rode na pasta do capítulo (`capitulos/13-dados-de-mercado`).

* `monitorar_cotacao.py`: monitora a cotação do dólar (USD/BRL) pela API da Alpha Vantage e escreve um alerta, com sinal sonoro do terminal, quando a variação entre duas leituras passa do limite. Precisa da chave na variável de ambiente `ALPHAVANTAGE_API_KEY`.
  * `python programas/monitorar_cotacao.py` (uma leitura a cada 60 s; Ctrl+C para parar)
  * `python programas/monitorar_cotacao.py --limite 0.001 --intervalo 600`
  * `python programas/monitorar_cotacao.py --simular --limite 0.004` (sem internet: repete o pregão gravado da PETR4)
  
  As leituras são acrescentadas a `saidas/monitor.csv`.
