# Programas do Capítulo 8

Rode no terminal, dentro desta pasta (`programas/`), com o Python do ambiente do livro.

| Programa | O que faz | Como rodar |
|---|---|---|
| `agenda.py` | agenda telefônica no terminal: inserir (com confirmação antes de substituir), buscar (oferece inserir quem não existe), listar, sair | `python agenda.py` |
| `agenda_janela.py` | a mesma agenda numa janela do Tkinter; importa a lógica de `agenda.py` | `python agenda_janela.py` |

Os dois programas usam o mesmo arquivo, `saidas/agenda.json`, na pasta do capítulo (criado na primeira gravação). As funções de lógica de `agenda.py` (`carregar_agenda`, `salvar_agenda`, `buscar`, `inserir`, `listar`) são testadas no caderno `pratica.ipynb`, seção 4.
