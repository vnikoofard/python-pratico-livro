"""O Reino dos Dragões: um jogo de texto para o terminal (Capítulo 6).

Adaptado do jogo "Dragon Realm", do livro Invent Your Own Computer Games with
Python, de Al Sweigart (No Starch Press, 2016).

Uso, no terminal, dentro da pasta programas/:

    python reino_dos_dragoes.py
"""
import random
import time

PAUSA = 2  # segundos de suspense entre as frases

INTRODUCAO = """Você está numa terra cheia de dragões. À sua frente há duas cavernas.
Numa delas vive um dragão amigável, que divide o seu tesouro com quem chega.
Na outra vive um dragão ganancioso e faminto, que devora qualquer visitante."""

SUSPENSE = [
    "Você se aproxima da caverna...",
    "Está escuro e assustador...",
    "Um dragão enorme salta à sua frente! Ele abre a boca e...",
]


# ---------------------------------------------------------------------------
# Lógica: funções sem input() nem time.sleep(), que podem ser testadas
# ---------------------------------------------------------------------------
def caverna_valida(texto):
    """True se o texto digitado é uma escolha válida ("1" ou "2")."""
    return texto == "1" or texto == "2"


def sortear_caverna():
    """Sorteia o número da caverna do dragão amigável."""
    return random.randint(1, 2)


def resultado(escolhida, amigavel):
    """O desfecho da aventura: as duas cavernas são números inteiros."""
    if escolhida == amigavel:
        return "Ele divide o tesouro com você!"
    return "Ele devora você numa só mordida!"


def resposta_sim(texto):
    """True se o jogador respondeu sim ("sim", "Sim", "s", " SIM "...)."""
    return texto.strip().lower() in ["s", "sim"]


# ---------------------------------------------------------------------------
# Interação com o jogador: print(), input() e time.sleep()
# ---------------------------------------------------------------------------
def mostrar_introducao():
    print(INTRODUCAO)
    print()


def escolher_caverna():
    """Pergunta até receber 1 ou 2; devolve a escolha como inteiro."""
    while True:
        texto = input("Em qual caverna você vai entrar? (1 ou 2) ")
        if caverna_valida(texto):
            return int(texto)
        print("Responda 1 ou 2.")


def explorar_caverna(escolhida):
    """Mostra as frases de suspense, sorteia a caverna amigável e o desfecho."""
    for frase in SUSPENSE:
        print(frase)
        time.sleep(PAUSA)
    amigavel = sortear_caverna()
    print(resultado(escolhida, amigavel))


def main():
    while True:
        mostrar_introducao()
        caverna = escolher_caverna()
        explorar_caverna(caverna)
        if not resposta_sim(input("Você quer jogar de novo? (sim ou não) ")):
            break
        print()
    print("Até a próxima!")


if __name__ == "__main__":
    main()
