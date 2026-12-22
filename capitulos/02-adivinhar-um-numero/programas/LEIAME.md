# Programas do Capítulo 2

Os dois programas conversam com o usuário pelo terminal (com `input`). Rode de dentro desta pasta
(o Capítulo 3 explica como rodar programas fora do Jupyter) ou copie o conteúdo para uma célula do Jupyter.

| Arquivo | O que faz | Como rodar |
|---|---|---|
| `adivinhe_o_numero.py` | o jogo da Seção 2.7: um número de 1 a 20, três chances, sem dicas | `python adivinhe_o_numero.py` |
| `adivinhe_com_dicas.py` | a versão da Seção 2.8: diz se o palpite foi alto ou baixo; as regras ficam nas constantes `MAXIMO` e `CHANCES` | `python adivinhe_com_dicas.py` |

Nenhum dos dois fixa a semente do sorteio: cada partida tem um número secreto diferente. Se você digitar algo que
não é um número inteiro, o programa para com um `ValueError` (o Capítulo 5 mostra como tratar esse erro).
Testados com Python 3.12.
