# Programas do Capítulo 1

Cada programa abre uma janela; feche a janela para encerrá-lo. Rode no terminal, de dentro desta pasta
(o Capítulo 3 explica como rodar programas fora do Jupyter), ou copie o conteúdo para uma célula do Jupyter.

| Arquivo | O que faz | Como rodar |
|---|---|---|
| `primeira_janela.py` | a primeira janela, com um rótulo (Seção 1.5) | `python primeira_janela.py` |
| `vitrine_widgets.py` | um exemplo de cada widget básico (Seção 1.6, Figura 1.3) | `python vitrine_widgets.py` |
| `entrar.py` | formulário com `StringVar`, `BooleanVar` e um botão com ação (Seção 1.9, Figura 1.7) | `python entrar.py` |

Testados com Python 3.12 e Tk 9.0. No Linux, se aparecer `ModuleNotFoundError: No module named 'tkinter'`,
instale o pacote do sistema (no Ubuntu: `sudo apt install python3-tk`).
