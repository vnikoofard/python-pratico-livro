"""Testes da lógica da calculadora (Capítulo 9). Uso: python testar_calculadora.py"""
from calculadora import avaliar, calcular

# Contas com resposta conhecida
assert avaliar("2+3") == 5
assert avaliar("2+3×4") == 14                 # × antes de +
assert avaliar("(2+3)×4") == 20               # parênteses primeiro
assert avaliar("7÷2") == 3.5
assert avaliar("-3+10") == 7                  # sinal de menos na frente
assert avaliar("1.5×4") == 6.0

# O que o visor mostra
assert calcular("6÷3") == "2"                 # 2.0 aparece como 2
assert calcular("0.1+0.2") == "0.3"
assert calcular("1÷0") == "Divisão por zero"
assert calcular("2+") == "Expressão inválida"
assert calcular("") == "Expressão inválida"
assert calcular("08+1") == "Expressão inválida"   # zero à esquerda não é número em Python

# O que o eval aceitaria, mas o avaliador recusa
for perigoso in ["__import__('os').getcwd()", "2**10", "abs(-3)", "x+1", "True+1", "'a'×3"]:
    assert calcular(perigoso) == "Expressão inválida", perigoso

print("todos os testes passaram")
