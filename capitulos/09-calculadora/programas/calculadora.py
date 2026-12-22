"""Calculadora com Tkinter (Capítulo 9).

Uso, no terminal, dentro da pasta programas/:

    python calculadora.py          abre a calculadora
    python testar_calculadora.py   roda os testes da lógica (sem janela)

O arquivo tem duas partes. A LÓGICA (avaliar, calcular) recebe e devolve textos e números,
sem nenhuma janela, e pode ser testada sozinha. A INTERFACE (criar_janela) monta a grade de
botões e liga cada botão a uma função.

A conta é feita por um avaliador próprio, e não por eval(): ele aceita só números,
+ - × ÷ e parênteses (veja a Seção 9.5 do capítulo).
"""
import ast
import tkinter as tk

# ---------------------------------------------------------------------------
# Lógica: só textos e números, nenhuma janela
# ---------------------------------------------------------------------------
# Para cada tipo de nó de operação da árvore, a conta que ele representa
OPERACOES = {
    ast.Add: lambda a, b: a + b,
    ast.Sub: lambda a, b: a - b,
    ast.Mult: lambda a, b: a * b,
    ast.Div: lambda a, b: a / b,
}
SINAIS = {
    ast.UAdd: lambda a: +a,
    ast.USub: lambda a: -a,
}
# Mensagens que o visor mostra no lugar do resultado
ERROS = ("Divisão por zero", "Expressão inválida")


def valor_do_no(no):
    """Calcula o valor de um nó da árvore; recusa tudo o que não for conta."""
    if isinstance(no, ast.Constant) and type(no.value) in (int, float):
        return no.value
    if isinstance(no, ast.BinOp) and type(no.op) in OPERACOES:
        conta = OPERACOES[type(no.op)]
        return conta(valor_do_no(no.left), valor_do_no(no.right))
    if isinstance(no, ast.UnaryOp) and type(no.op) in SINAIS:
        return SINAIS[type(no.op)](valor_do_no(no.operand))
    raise ValueError("só são aceitos números, + - × ÷ e parênteses")


def avaliar(texto):
    """Calcula uma expressão como "2+3×(4-1)". Levanta SyntaxError ou ValueError se inválida."""
    texto = texto.replace("×", "*").replace("÷", "/")   # símbolos dos botões -> Python
    arvore = ast.parse(texto, mode="eval")
    return valor_do_no(arvore.body)


def calcular(texto):
    """Devolve o texto que o visor deve mostrar depois do "=": o resultado ou uma mensagem."""
    try:
        resultado = avaliar(texto)
    except ZeroDivisionError:
        return ERROS[0]
    except (SyntaxError, ValueError, OverflowError):
        return ERROS[1]
    if isinstance(resultado, float):
        return f"{resultado:.12g}"   # 12 algarismos: 0.1+0.2 aparece como 0.3
    return str(resultado)


# ---------------------------------------------------------------------------
# Interface: a janela
# ---------------------------------------------------------------------------
LINHAS = [
    ["C", "(", ")", "÷"],
    ["7", "8", "9", "×"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["0", ".", "="],
]
OPERADORES = "C()÷×-+="


def criar_janela():
    """Monta a calculadora e a devolve (sem chamar mainloop)."""
    janela = tk.Tk()
    janela.title("Calculadora")
    janela.resizable(width=False, height=False)

    visor = tk.StringVar()   # o estado do aplicativo: o texto do visor

    def clicar(tecla):
        texto = visor.get()
        if texto in ERROS:   # depois de um erro, recomeça do zero
            texto = ""
        visor.set(texto + tecla)

    def limpar():
        visor.set("")

    def igual(evento=None):
        visor.set(calcular(visor.get()))

    entrada = tk.Entry(janela, textvariable=visor, font=("Helvetica", 20),
                       justify="right", bd=8, relief="flat", bg="#eeeeee")
    entrada.grid(row=0, column=0, columnspan=4, sticky="nsew", ipady=6)

    for l, linha in enumerate(LINHAS, start=1):   # linha 0 é a do visor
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
                              font=("Helvetica", 16), bd=0,
                              bg="#e4e4e4" if tecla in OPERADORES else "white")
            botao.grid(row=l, column=c, columnspan=largura, sticky="nsew", padx=1, pady=1)
            c += largura

    entrada.bind("<Return>", igual)   # Enter no teclado também calcula
    entrada.focus()
    return janela


if __name__ == "__main__":
    criar_janela().mainloop()
