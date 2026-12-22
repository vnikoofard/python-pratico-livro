# Jogo: adivinhe o número, com dicas (Seção 2.7). A cada palpite errado,
# o programa diz se o palpite foi alto ou baixo.
import random

MAXIMO = 20       # o número secreto vai de 1 a MAXIMO
CHANCES = 3       # quantos palpites o jogador tem


# A "receita" que compara o palpite com o número secreto (o Capítulo 3 explica o def e o return)
def avaliar_palpite(palpite, numero_secreto):
    if palpite == numero_secreto:
        return "acertou"
    elif palpite > numero_secreto:
        return "alto"
    else:
        return "baixo"


nome = input("Olá! Qual é o seu nome? ")
numero_secreto = random.randint(1, MAXIMO)
print(f"Bem, {nome}, estou pensando num número entre 1 e {MAXIMO}.")

for tentativa in range(1, CHANCES + 1):
    palpite = int(input(f"Tentativa {tentativa} de {CHANCES}. Seu palpite: "))
    resultado = avaliar_palpite(palpite, numero_secreto)
    if resultado == "acertou":
        print(f"Muito bem, {nome}! Você acertou na tentativa {tentativa}.")
        break
    elif resultado == "alto":
        print("Muito alto.")
    else:
        print("Muito baixo.")

if palpite != numero_secreto:
    print(f"Não foi desta vez. O número era {numero_secreto}.")
