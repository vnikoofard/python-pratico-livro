"""A agenda telefônica do Capítulo 8, reorganizada como uma classe (Capítulo 15).

Uso, no terminal, dentro da pasta programas/:

    python agenda.py

Os contatos ficam no arquivo agenda.json, na mesma pasta. A classe Agenda não
pergunta nada ao usuário (não tem input nem print): ela só guarda, busca e grava.
O menu de texto, no fim do arquivo, é a interface.
"""
import json
from pathlib import Path


class Agenda:
    """Uma agenda telefônica guardada num arquivo JSON."""

    def __init__(self, caminho):
        self.caminho = Path(caminho)
        if self.caminho.exists():
            with open(self.caminho, encoding="utf-8") as arquivo:
                self.contatos = json.load(arquivo)
        else:
            self.contatos = {}

    def salvar(self):
        with open(self.caminho, "w", encoding="utf-8") as arquivo:
            json.dump(self.contatos, arquivo, ensure_ascii=False, indent=2)

    def inserir(self, nome, numero):
        self.contatos[nome.lower()] = numero
        self.salvar()

    def existe(self, nome):
        return nome.lower() in self.contatos

    def buscar(self, nome):
        """Devolve o número, ou None se o nome não estiver na agenda."""
        return self.contatos.get(nome.lower())

    def __len__(self):
        return len(self.contatos)

    def __str__(self):
        linhas = [f"{nome:<12}{numero}" for nome, numero in sorted(self.contatos.items())]
        return "\n".join(linhas)


def menu(agenda):
    """A interface de texto: a mesma do Capítulo 8, agora usando a classe."""
    while True:
        acao = input('Inserir: "i", buscar: "b", listar: "l", sair: "s" ')
        if acao == "i":
            nome = input("Nome: ")
            if agenda.existe(nome) and input("Já existe. Substituir? (s/n) ") != "s":
                continue
            agenda.inserir(nome, input("Número: "))
        elif acao == "b":
            numero = agenda.buscar(input("Nome: "))
            print(numero if numero is not None else "Não encontrei esse nome.")
        elif acao == "l":
            print(agenda)
        elif acao == "s":
            break
        else:
            print("Não entendi!")


if __name__ == "__main__":
    menu(Agenda(Path(__file__).parent / "agenda.json"))
