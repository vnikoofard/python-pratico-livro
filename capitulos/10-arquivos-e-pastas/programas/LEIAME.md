# Programas do Capítulo 10

Rode no terminal, dentro desta pasta (`programas/`), com o Python do projeto:

| Arquivo | O que faz | Como rodar |
|---|---|---|
| `organizador.py` | cria a pasta de testes `../saidas/laboratorio` com dez arquivos de mentira e mostra como os organizaria por extensão (simulação) | `python organizador.py` |
| `organizador.py --executar` | o mesmo, movendo os arquivos de verdade; rodado de novo, mostra que nada é sobrescrito | `python organizador.py --executar` |

Por segurança, o organizador só trabalha dentro de `../saidas/` e nunca sobrescreve um arquivo
(um nome repetido vira `nome (1).ext`). Para recomeçar, apague a pasta `../saidas/laboratorio`.
