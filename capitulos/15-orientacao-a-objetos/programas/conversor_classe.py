"""O conversor de temperatura do Capítulo 5, escrito como uma classe (Capítulo 15).

Uso, no terminal, dentro da pasta programas/:

    python conversor_classe.py

A lógica (converter_texto) é a mesma do Capítulo 5 e não depende de janelas.
A interface é a classe Conversor, que herda de tk.Tk: um Conversor É uma janela.
"""
import tkinter as tk


def converter_texto(texto):
    """Recebe o texto digitado (em °F) e devolve o texto do resultado (em °C)."""
    try:
        fahrenheit = float(texto.strip().replace(",", "."))
    except ValueError:
        return "Digite um número"
    celsius = (fahrenheit - 32) * 5 / 9
    return f"{celsius:.1f} \N{DEGREE CELSIUS}".replace(".", ",")


class Conversor(tk.Tk):
    """A janela do conversor de temperatura."""

    def __init__(self):
        super().__init__()                      # monta a janela de tk.Tk
        self.title("Conversor de temperatura")
        self.resizable(width=False, height=False)

        self.entrada = tk.Entry(self, width=10)
        self.entrada.grid(row=0, column=0, padx=(10, 0))
        tk.Label(self, text="\N{DEGREE FAHRENHEIT}").grid(row=0, column=1)
        tk.Button(self, text="\N{RIGHTWARDS ARROW}",
                  command=self.converter).grid(row=0, column=2, pady=10)
        self.resultado = tk.StringVar(value="\N{DEGREE CELSIUS}")
        tk.Label(self, textvariable=self.resultado, width=22).grid(row=0, column=3)

        self.entrada.bind("<Return>", self.converter)
        self.entrada.focus()

    def converter(self, evento=None):
        self.resultado.set(converter_texto(self.entrada.get()))


if __name__ == "__main__":
    Conversor().mainloop()
