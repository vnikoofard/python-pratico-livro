"""O jogo de adivinhar um número, agora com janela (Capítulo 3).

Rode no terminal, nesta pasta:  python jogo_adivinhar_janela.py
Para criar um executável:        pyinstaller --onefile --noconsole jogo_adivinhar_janela.py
"""
import random
import tkinter as tk

MAXIMO = 10       # o número sorteado vai de 0 a MAXIMO
TENTATIVAS = 3    # quantas vezes o jogador pode tentar


def avaliar_palpite(palpite, numero_secreto, chances):
    """Devolve a mensagem para o jogador e quantas chances sobram depois do palpite."""
    if chances == 0:
        return "O jogo acabou. Feche a janela para jogar de novo.", 0
    if palpite == numero_secreto:
        return "Você ganhou!", 0
    chances = chances - 1
    if chances == 0:
        return f"Você perdeu! O número era {numero_secreto}.", 0
    return f"Errou! Tentativas restantes: {chances}.", chances


# ----- estado do jogo -----
numero_secreto = random.randint(0, MAXIMO)
chances = TENTATIVAS


def verificar():
    """Chamada pelo botão: lê o palpite, avalia e mostra a mensagem."""
    global chances
    texto = palpite.get().strip()
    if not texto.isdigit():
        mensagem.set("Digite um número inteiro.")
        return
    resposta, chances = avaliar_palpite(int(texto), numero_secreto, chances)
    mensagem.set(resposta)


# ----- interface gráfica -----
janela = tk.Tk()
janela.title("Experimente a sua sorte!")
janela.geometry("340x150")

palpite = tk.StringVar()
mensagem = tk.StringVar(value=f"Tentativas restantes: {chances}.")

tk.Label(janela, text=f"Escolha um número entre 0 e {MAXIMO}").pack(pady=(10, 0))
tk.Label(janela, textvariable=mensagem).pack()
tk.Entry(janela, textvariable=palpite, width=8, justify="center").pack(pady=5)
tk.Button(janela, text="Verificar", command=verificar).pack()

janela.mainloop()
