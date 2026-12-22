# Jogo: adivinhe o número (Seção 2.6). O computador sorteia um número de 1 a 20,
# e você tem 3 chances para acertar.
import random

print("Olá! Qual é o seu nome?")
nome = input()

numero_secreto = random.randint(1, 20)
print(f"Bem, {nome}, estou pensando num número entre 1 e 20.")

for tentativa in range(1, 4):                 # tentativas 1, 2 e 3
    palpite = int(input("Seu palpite: "))     # input devolve texto; int o converte
    if palpite == numero_secreto:
        print(f"Muito bem, {nome}! Você acertou na tentativa {tentativa}.")
        break                                 # sai do for: o jogo acabou

if palpite != numero_secreto:
    print(f"Não foi desta vez. O número era {numero_secreto}.")
