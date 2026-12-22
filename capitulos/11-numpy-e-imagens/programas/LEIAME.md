# Programas do Capítulo 11

Rode na pasta do capítulo (`capitulos/11-numpy-e-imagens/`), com o Python do projeto.

| Programa | O que faz | Como rodar |
|---|---|---|
| `visualizador_imagens.py` | janela Tkinter que mostra uma imagem e aplica, com botões, tons de cinza, giro de 90°, aumento de contraste e realce de bordas (Seção 11.10) | `python programas/visualizador_imagens.py` (abre `dados/grace_hopper.jpg`) ou `python programas/visualizador_imagens.py caminho/da/foto.jpg` |
| | testes das funções de processamento, sem abrir janela | `python programas/visualizador_imagens.py --testar` |

Requer NumPy, Matplotlib (para ler a imagem) e Pillow (`PIL`, para mostrá-la no Tkinter).
