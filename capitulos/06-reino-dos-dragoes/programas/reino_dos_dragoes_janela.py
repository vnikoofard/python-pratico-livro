"""O Reino dos Dragões com janela (Capítulo 6).

Usa a mesma lógica do jogo de terminal (reino_dos_dragoes.py). As pausas de
suspense são feitas com janela.after(), e não com time.sleep(), para que a
janela continue respondendo enquanto o jogador espera.

Uso, no terminal, dentro da pasta programas/:

    python reino_dos_dragoes_janela.py
"""
import tkinter as tk

from reino_dos_dragoes import INTRODUCAO, SUSPENSE, resultado, sortear_caverna

PAUSA_MS = 1500  # milissegundos entre as frases


def criar_janela(pausa_ms=PAUSA_MS):
    """Monta a janela do jogo e a devolve (sem chamar mainloop)."""
    janela = tk.Tk()
    janela.title("O Reino dos Dragões")
    janela.geometry("520x330")
    janela.columnconfigure(0, weight=1)
    janela.columnconfigure(1, weight=1)

    rotulo_intro = tk.Label(janela, text=INTRODUCAO, wraplength=480, font=("Helvetica", 11))
    rotulo_intro.grid(row=0, column=0, columnspan=2, padx=20, pady=15)

    # Uma StringVar para cada frase de suspense e uma para o desfecho
    frases = [tk.StringVar(), tk.StringVar(), tk.StringVar()]
    desfecho = tk.StringVar()

    def terminar(escolhida):
        """Última etapa: sorteia, mostra o desfecho e libera os botões."""
        desfecho.set(resultado(escolhida, sortear_caverna()))
        botao1.config(state="normal")
        botao2.config(state="normal")

    def entrar(escolhida):
        """Callback dos botões: agenda as frases, uma a cada pausa_ms."""
        botao1.config(state="disabled")  # nada de cliques durante o suspense
        botao2.config(state="disabled")
        desfecho.set("")
        for i in range(3):
            frases[i].set("")
            janela.after((i + 1) * pausa_ms, frases[i].set, SUSPENSE[i])
        janela.after(4 * pausa_ms, terminar, escolhida)

    botao1 = tk.Button(janela, text="Caverna 1", padx=15, pady=10, command=lambda: entrar(1))
    botao2 = tk.Button(janela, text="Caverna 2", padx=15, pady=10, command=lambda: entrar(2))
    botao1.grid(row=1, column=0, sticky="e", padx=10)
    botao2.grid(row=1, column=1, sticky="w", padx=10)

    for i in range(3):
        tk.Label(janela, textvariable=frases[i]).grid(row=2 + i, column=0, columnspan=2)
    tk.Label(janela, textvariable=desfecho, fg="red", font=("Helvetica", 12, "bold")).grid(
        row=5, column=0, columnspan=2, pady=10)
    return janela


if __name__ == "__main__":
    criar_janela().mainloop()
