"""Agenda telefônica no terminal (Capítulo 8).

Uso, no terminal, dentro da pasta programas/:

    python agenda.py

Os contatos ficam no arquivo saidas/agenda.json, na pasta do capítulo (a pasta saidas/
é criada na primeira gravação). O arquivo tem duas partes: a LÓGICA (funções que só
mexem no dicionário e no arquivo, sem input nem print, e que podem ser testadas
sozinhas) e a INTERFACE (o menu de texto).
"""
import json
from pathlib import Path

# __file__ é o caminho deste programa; subimos de programas/ para a pasta do capítulo
ARQUIVO = Path(__file__).resolve().parent.parent / "saidas" / "agenda.json"


# ---------------------------------------------------------------------------
# Lógica: o dicionário {nome: número} e o arquivo JSON
# ---------------------------------------------------------------------------
def carregar_agenda(caminho):
    """Lê a agenda do arquivo JSON; se o arquivo não existir, devolve uma agenda vazia."""
    caminho = Path(caminho)
    if not caminho.exists():
        return {}
    with open(caminho, encoding="utf-8") as arquivo:
        return json.load(arquivo)


def salvar_agenda(agenda, caminho):
    """Grava a agenda no arquivo JSON (cria a pasta, se for preciso)."""
    caminho = Path(caminho)
    caminho.parent.mkdir(parents=True, exist_ok=True)
    with open(caminho, "w", encoding="utf-8") as arquivo:
        json.dump(agenda, arquivo, ensure_ascii=False, indent=2)


def normalizar(nome):
    """Chave usada na agenda: sem espaços nas pontas e em minúsculas."""
    return nome.strip().lower()


def buscar(agenda, nome):
    """Devolve o número de `nome`, ou None se ele não estiver na agenda."""
    return agenda.get(normalizar(nome))


def inserir(agenda, nome, numero):
    """Grava (ou substitui) o número de `nome` no dicionário."""
    agenda[normalizar(nome)] = numero.strip()


def listar(agenda):
    """Devolve as linhas 'Nome: número', em ordem alfabética."""
    return [f"{nome.title()}: {numero}" for nome, numero in sorted(agenda.items())]


# ---------------------------------------------------------------------------
# Interface: o menu de texto
# ---------------------------------------------------------------------------
def perguntar_sim_nao(pergunta):
    """Repete a pergunta até a resposta ser "s" ou "n"; devolve True para "s"."""
    while True:
        resposta = input(f'{pergunta} ("s" ou "n") ').strip().lower()
        if resposta in ("s", "n"):
            return resposta == "s"
        print("Não entendi!")


def menu_inserir(agenda, nome=None):
    if nome is None:
        nome = input("Nome: ")
    numero_antigo = buscar(agenda, nome)
    if numero_antigo is not None:
        pergunta = f"{nome} já está na agenda com o número {numero_antigo}. Substituir?"
        if not perguntar_sim_nao(pergunta):
            return
    inserir(agenda, nome, input("Número: "))
    salvar_agenda(agenda, ARQUIVO)
    print("Contato gravado.")


def menu_buscar(agenda):
    nome = input("Nome: ")
    numero = buscar(agenda, nome)
    if numero is not None:
        print(numero)
    elif perguntar_sim_nao("Esse contato não existe. Deseja inseri-lo?"):
        menu_inserir(agenda, nome)


def main():
    agenda = carregar_agenda(ARQUIVO)
    while True:
        acao = input('Inserir "i", buscar "b", listar "l", sair "s": ').strip().lower()
        if acao == "i":
            menu_inserir(agenda)
        elif acao == "b":
            menu_buscar(agenda)
        elif acao == "l":
            for linha in listar(agenda):
                print(linha)
        elif acao == "s":
            break
        else:
            print("Não entendi!")


if __name__ == "__main__":
    main()
