# Programas do Capítulo 3

Rode cada programa num terminal, dentro desta pasta (conforme a instalação, o comando é
`python`, `python3` ou `py`):

| Arquivo | O que faz | Comando |
|---|---|---|
| `cubos.py` | define `cubo()` e mostra os cubos de 1 a 5 (sem janela) | `python cubos.py` |
| `botao_rotulo.py` | um botão que cria um rótulo novo a cada clique | `python botao_rotulo.py` |
| `contador.py` | um contador de cliques com `IntVar` | `python contador.py` |
| `jogo_adivinhar_janela.py` | o jogo de adivinhar um número (0 a 10, três chances) com janela | `python jogo_adivinhar_janela.py` |

Os programas com janela ficam abertos até você fechar a janela. Para criar um executável do jogo
(requer `pip install pyinstaller`; o resultado aparece em `dist/`):

```
pyinstaller --onefile --noconsole jogo_adivinhar_janela.py
```
