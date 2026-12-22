"""Conversor de temperatura: de graus Fahrenheit para graus Celsius (Capítulo 5).

Uso, no terminal, dentro da pasta programas/:

    python conversor.py

O arquivo tem duas partes. A primeira é a LÓGICA: funções que recebem números ou
textos e devolvem números ou textos, sem nenhuma janela; elas podem ser testadas
sozinhas (veja testar_conversor.py). A segunda é a INTERFACE: a função
criar_janela() monta a janela com Tkinter e usa as funções da lógica.
"""
import tkinter as tk

ZERO_ABSOLUTO_F = -459.67  # a menor temperatura possível, em graus Fahrenheit


# ---------------------------------------------------------------------------
# Lógica: só cálculos e textos, nenhuma janela
# ---------------------------------------------------------------------------
def fahrenheit_para_celsius(fahrenheit):
    """Converte uma temperatura de graus Fahrenheit para graus Celsius."""
    return (fahrenheit - 32) * 5 / 9


def celsius_para_fahrenheit(celsius):
    """Converte uma temperatura de graus Celsius para graus Fahrenheit."""
    return celsius * 9 / 5 + 32


def ler_numero(texto):
    """Transforma o texto digitado num float; aceita vírgula decimal ("36,6").

    Se o texto não for um número, o float() levanta ValueError.
    """
    return float(texto.strip().replace(",", "."))


def converter_texto(texto):
    """Recebe o texto da caixa de entrada (em °F) e devolve o texto do resultado (em °C)."""
    try:
        fahrenheit = ler_numero(texto)
    except ValueError:
        return "Digite um número"
    if fahrenheit < ZERO_ABSOLUTO_F:
        return "Abaixo do zero absoluto"
    celsius = fahrenheit_para_celsius(fahrenheit)
    return f"{celsius:.1f} \N{DEGREE CELSIUS}".replace(".", ",")


# ---------------------------------------------------------------------------
# Interface: a janela
# ---------------------------------------------------------------------------
def criar_janela():
    """Monta a janela do conversor e a devolve (sem chamar mainloop)."""
    janela = tk.Tk()
    janela.title("Conversor de temperatura")
    janela.resizable(width=False, height=False)

    # Caixa de entrada e símbolo °F, agrupados num Frame
    quadro_entrada = tk.Frame(master=janela)
    entrada_temperatura = tk.Entry(master=quadro_entrada, width=10)
    rotulo_unidade = tk.Label(master=quadro_entrada, text="\N{DEGREE FAHRENHEIT}")
    entrada_temperatura.grid(row=0, column=0, sticky="e")
    rotulo_unidade.grid(row=0, column=1, sticky="w")

    # Texto do resultado, monitorado por uma StringVar
    resultado = tk.StringVar(value="\N{DEGREE CELSIUS}")

    def converter(evento=None):
        """Callback do botão e da tecla Enter: lê a entrada e mostra o resultado."""
        resultado.set(converter_texto(entrada_temperatura.get()))

    botao_converter = tk.Button(master=janela, text="\N{RIGHTWARDS ARROW}",
                                command=converter)
    rotulo_resultado = tk.Label(master=janela, textvariable=resultado, width=22)

    # A grade principal: uma linha, três colunas
    quadro_entrada.grid(row=0, column=0, padx=10)
    botao_converter.grid(row=0, column=1, pady=10)
    rotulo_resultado.grid(row=0, column=2, padx=10)

    entrada_temperatura.bind("<Return>", converter)  # Enter também converte
    entrada_temperatura.focus()                      # o cursor já começa na caixa
    return janela


if __name__ == "__main__":
    criar_janela().mainloop()
