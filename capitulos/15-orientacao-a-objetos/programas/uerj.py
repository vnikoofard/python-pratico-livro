"""Classes Humano, Uerjiano e Moradia (Capítulo 15).

Uso, no terminal, dentro da pasta programas/:

    python uerj.py          # roda os testes e um pequeno exemplo

Ou, num outro programa (ou no Jupyter) aberto nesta mesma pasta:

    from uerj import Humano, Uerjiano
"""
import random


class Humano:
    """Um ser humano, bem simplificado."""

    def __init__(self, nome, naturalidade):
        self.nome = nome
        self.naturalidade = naturalidade
        self.status = "acordado"
        self.idade = 0

    def dormir(self):
        self.status = "dormindo"
        print(f"{self.nome} está {self.status}")

    def acordar(self):
        self.status = "acordado"
        print(f"{self.nome} está {self.status}")

    def descrever(self):
        print(f"{self.nome}, natural de {self.naturalidade}, está {self.status}.")

    def aniversario(self):
        self.idade += 1
        print(f"{self.nome} fez aniversário e agora tem {self.idade} ano(s)")

    def esta_feliz(self):
        """Devolve True com probabilidade 0,9."""
        return random.random() < 0.9

    def __str__(self):
        return f"{self.nome}, {self.idade} ano(s), {self.status}"


class Moradia:
    """O lugar onde uma pessoa mora."""

    def __init__(self, tipo="república"):
        self.tipo = tipo

    def descrever(self):
        print(f"Mora em: {self.tipo}")


class Uerjiano(Humano):
    """Um estudante da Faculdade de Tecnologia da UERJ (que também é um Humano)."""

    CURSOS = ("mecânica", "produção", "química")

    def __init__(self, nome, naturalidade, curso, ano_ingresso):
        super().__init__(nome, naturalidade)
        if curso.lower() not in self.CURSOS:
            raise ValueError(f"Não há o curso {curso} na FAT")
        self.curso = curso
        self.ano_ingresso = ano_ingresso
        self.moradia = Moradia()

    def periodo(self, ano_atual):
        """Número de semestres desde o ingresso (dois por ano)."""
        return 2 * (ano_atual - self.ano_ingresso)

    def esta_feliz(self):
        """Devolve True com probabilidade 0,2 (substitui o método de Humano)."""
        return random.random() < 0.2

    def __str__(self):
        return f"{super().__str__()}, aluno(a) de {self.curso}"


def contar_dias_felizes(pessoa, dias=365):
    """Quantos dos `dias` sorteados a pessoa passou feliz."""
    return sum(pessoa.esta_feliz() for _ in range(dias))


if __name__ == "__main__":
    # Testes
    p = Humano("Teste", "Resende")
    assert p.status == "acordado" and p.idade == 0
    p.dormir()
    assert p.status == "dormindo"
    p.aniversario()
    assert p.idade == 1
    assert str(p) == "Teste, 1 ano(s), dormindo"
    u = Uerjiano("Aluna", "Resende", "Química", 2024)
    assert isinstance(u, Humano) and u.periodo(2026) == 4
    assert u.moradia.tipo == "república"
    try:
        Uerjiano("Outro", "Resende", "Física", 2024)
    except ValueError:
        pass
    else:
        raise AssertionError("deveria recusar o curso de Física")
    random.seed(1)
    assert 300 < contar_dias_felizes(p) < 360      # esperado: 0,9 * 365 = 328,5
    assert 40 < contar_dias_felizes(u) < 110       # esperado: 0,2 * 365 = 73
    print("testes ok")
    print(u)
