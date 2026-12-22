"""Testes da lógica do conversor (Capítulo 5). Não abre nenhuma janela.

Uso, no terminal, dentro da pasta programas/:

    python testar_conversor.py
"""
import math

from conversor import celsius_para_fahrenheit, converter_texto, fahrenheit_para_celsius

# Pontos conhecidos das duas escalas
assert fahrenheit_para_celsius(32) == 0          # água congela
assert fahrenheit_para_celsius(212) == 100       # água ferve (ao nível do mar)
assert fahrenheit_para_celsius(-40) == -40       # as escalas se cruzam
assert math.isclose(fahrenheit_para_celsius(98.6), 37)  # corpo humano

# Ida e volta devolvem o valor original
for c in [-273.15, -40, 0, 36.6, 100, 1000]:
    assert math.isclose(fahrenheit_para_celsius(celsius_para_fahrenheit(c)), c, abs_tol=1e-9)

# O texto mostrado na janela
assert converter_texto("212") == "100,0 \N{DEGREE CELSIUS}"
assert converter_texto(" 98,6 ") == "37,0 \N{DEGREE CELSIUS}"
assert converter_texto("abc") == "Digite um número"
assert converter_texto("") == "Digite um número"
assert converter_texto("-500") == "Abaixo do zero absoluto"

print("Todos os testes passaram.")
