"""Imprime os cubos de 1 a 5 usando uma função (Capítulo 3).

Rode no terminal, nesta pasta:  python cubos.py
"""


def cubo(numero):
    """Devolve o cubo de `numero`."""
    return numero ** 3


for n in range(1, 6):
    print(f"{n} ao cubo é {cubo(n)}")

lista = [cubo(n) for n in range(1, 6)]
print("a lista dos cubos:", lista)
