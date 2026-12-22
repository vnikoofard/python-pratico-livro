"""Organizador de pastas por tipo de arquivo (Capítulo 10).

Uso, no terminal, dentro da pasta programas/:

    python organizador.py              SIMULAÇÃO: só mostra o que faria
    python organizador.py --executar   move os arquivos de verdade

Por segurança, o programa trabalha só na pasta de testes que ele mesmo cria,
saidas/laboratorio (dentro da pasta do capítulo), e recusa qualquer pasta fora de
saidas/. Ele nunca sobrescreve: se já existe um arquivo com o mesmo nome no destino,
o arquivo movido ganha um número, como "relatorio (1).pdf".
"""
import shutil
import sys
from pathlib import Path

CAPITULO = Path(__file__).resolve().parents[1]
SAIDAS = CAPITULO / "saidas"
LABORATORIO = SAIDAS / "laboratorio"

ARQUIVOS_DE_EXEMPLO = [
    "relatorio.pdf", "artigo.PDF", "foto_praia.jpg", "foto_bolo.jpg", "dados.csv",
    "notas.txt", "lista_de_compras.txt", "musica.mp3", "calculadora.py", "LEIAME",
]


def criar_pasta_de_testes(pasta=LABORATORIO):
    """Cria a pasta de testes com arquivos pequenos de vários tipos e a devolve."""
    pasta.mkdir(parents=True, exist_ok=True)
    for nome in ARQUIVOS_DE_EXEMPLO:
        (pasta / nome).write_text(f"conteúdo de teste de {nome}\n", encoding="utf-8")
    return pasta


def conferir_pasta(pasta):
    """Levanta ValueError se `pasta` não estiver dentro de saidas/."""
    if not pasta.resolve().is_relative_to(SAIDAS.resolve()):
        raise ValueError(f"por segurança, só organizo pastas dentro de {SAIDAS}")


def nome_da_pasta(arquivo):
    """Nome da pasta de destino: a extensão em minúsculas ('foto.JPG' -> 'jpg')."""
    return arquivo.suffix.lower().lstrip(".") or "sem_extensao"


def destino_livre(destino):
    """Devolve `destino` se ele não existe; senão, 'nome (1).ext', 'nome (2).ext'..."""
    livre = destino
    n = 1
    while livre.exists():
        livre = destino.with_name(f"{destino.stem} ({n}){destino.suffix}")
        n += 1
    return livre


def planejar(pasta):
    """Lista de pares (origem, destino) para cada arquivo de `pasta`. Não move nada."""
    plano = []
    for arquivo in sorted(pasta.iterdir()):
        if arquivo.is_file() and not arquivo.name.startswith("."):   # pula ocultos
            destino = pasta / nome_da_pasta(arquivo) / arquivo.name
            plano.append((arquivo, destino_livre(destino)))
    return plano


def executar(plano, simular=True):
    """Mostra cada movimento; se simular=False, faz o movimento de verdade."""
    for origem, destino in plano:
        if simular:
            print(f"[simulação] {origem.name:22} -> {destino.parent.name}/{destino.name}")
        else:
            destino.parent.mkdir(exist_ok=True)
            destino = destino_livre(destino)   # confere de novo na hora de mover
            shutil.move(origem, destino)
            print(f"movido:     {origem.name:22} -> {destino.parent.name}/{destino.name}")


if __name__ == "__main__":
    simular = "--executar" not in sys.argv
    pasta = criar_pasta_de_testes()
    conferir_pasta(pasta)
    print(f"Pasta: {pasta.relative_to(CAPITULO)}")
    executar(planejar(pasta), simular)
    if simular:
        print("Nada foi movido. Para mover de verdade: python organizador.py --executar")
