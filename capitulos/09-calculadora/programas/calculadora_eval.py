"""Primeira versão da calculadora, com eval() (Capítulo 9, Seções 9.2 a 9.4).

Uso, no terminal, dentro da pasta programas/:

    python calculadora_eval.py

É a versão das notas originais, modernizada: o estado fica na variável global
`expressao` e a conta é feita pelo eval(). Ela tem os defeitos discutidos nas
Seções 9.4 a 9.6 (dois estados que se desencontram, eval inseguro, erro sem aviso
na divisão por zero). A versão corrigida é calculadora.py.
"""
import tkinter as tk

LINHAS = [
    ["C", "(", ")", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="],
]

expressao = ""   # o que foi digitado até agora


def clicar(tecla):
    global expressao
    expressao = expressao + tecla
    visor.set(expressao)


def limpar():
    global expressao
    expressao = ""
    visor.set("")


def igual():
    global expressao
    resultado = str(eval(expressao))   # perigoso: veja a Seção 9.5
    visor.set(resultado)
    expressao = ""


janela = tk.Tk()
janela.title("Calculadora (eval)")
janela.resizable(width=False, height=False)
visor = tk.StringVar()

entrada = tk.Entry(janela, textvariable=visor, font=("Helvetica", 20),
                   justify="right", bd=8, relief="flat", bg="#eeeeee")
entrada.grid(row=0, column=0, columnspan=4, sticky="nsew", ipady=6)

for l, linha in enumerate(LINHAS, start=1):
    c = 0
    for tecla in linha:
        if tecla == "C":
            acao = limpar
        elif tecla == "=":
            acao = igual
        else:
            acao = lambda t=tecla: clicar(t)
        largura = 2 if tecla == "0" else 1
        botao = tk.Button(janela, text=tecla, command=acao, width=4, height=2,
                          font=("Helvetica", 16))
        botao.grid(row=l, column=c, columnspan=largura, sticky="nsew", padx=1, pady=1)
        c += largura

janela.mainloop()
