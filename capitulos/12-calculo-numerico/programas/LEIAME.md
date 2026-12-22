# Programas do Capítulo 12

Rode na pasta do capítulo (`capitulos/12-calculo-numerico/`), com o Python do projeto.

| Programa | O que faz | Como rodar |
|---|---|---|
| `orbita_satelite.py` | resolve as equações de Newton para um satélite em 3D com `solve_ivp` (parando se ele cair na Terra), grava um gráfico interativo do Plotly em `saidas/orbita_satelite.html` e o abre no navegador (Seção 12.7) | `python programas/orbita_satelite.py` (velocidade inicial do texto) ou `python programas/orbita_satelite.py -3 0 0` (outra velocidade, vx vy vz) |
| | testes (período de Kepler, volta ao ponto inicial, energia conservada, detecção de queda), sem gráfico | `python programas/orbita_satelite.py --testar` |

Requer NumPy, SciPy e Plotly.
