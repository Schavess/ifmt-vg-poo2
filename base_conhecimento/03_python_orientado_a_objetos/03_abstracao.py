"""
Abstração: representar só o que o problema precisa.

O mesmo aluno, na secretaria, tem matrícula. Na cantina, tem saldo.
São duas classes porque são dois problemas. Apostila, capítulo 2.

Estação Code: tópico "abstracao".

Rode: python 03_abstracao.py
"""


class AlunoSecretaria:
    """O que a secretaria consulta. Cor do estojo não entra."""

    def __init__(self, nome, matricula, turma):
        self.nome = nome
        self.matricula = matricula
        self.turma = turma

    def ficha(self):
        return f"{self.matricula} {self.nome} ({self.turma})"


class AlunoCantina:
    """O que a cantina precisa para debitar. Matrícula não entra."""

    def __init__(self, nome, saldo=0.0):
        self.nome = nome
        self._saldo = saldo

    def debitar(self, valor):
        if valor > self._saldo:
            raise ValueError("Saldo da cantina insuficiente")
        self._saldo -= valor

    @property
    def saldo(self):
        return self._saldo


secretaria = AlunoSecretaria("Ana", "2026001", "4INF")
cantina = AlunoCantina("Ana", 20)
cantina.debitar(6.5)

print(secretaria.ficha())
print(f"cantina de {cantina.nome}: R$ {cantina.saldo:.2f}")
print("Quem chama debitar não precisa saber se o saldo está em lista ou em banco.")
