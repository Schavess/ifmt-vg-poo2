"""Cap. 2: encapsulamento com _ e @property."""


class ContaCantina:
    def __init__(self, aluno):
        self.aluno = aluno       # passa pelo setter abaixo, que valida
        self._saldo = 0.0        # _ no começo: "uso interno, não mexa de fora"

    @property
    def aluno(self):
        return self._aluno

    @aluno.setter
    def aluno(self, nome):
        if not nome or not nome.strip():
            raise ValueError("Nome do aluno obrigatório")
        self._aluno = nome.strip()

    @property
    def saldo(self):             # só leitura: não existe @saldo.setter
        return self._saldo

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Depósito deve ser positivo")
        self._saldo += valor

    def pagar(self, valor):
        if valor <= 0 or valor > self._saldo:
            return False
        self._saldo -= valor
        return True


conta = ContaCantina("Bruno")
conta.depositar(15)
print("Pagou o suco?", conta.pagar(5))       # True
print("Pagou o almoço?", conta.pagar(18))    # False
print("Saldo:", conta.saldo)                 # 10.0

try:
    conta.saldo = 1000                       # não deixa: saldo é só leitura
except AttributeError as erro:
    print("Recusado:", erro)

try:
    ContaCantina("   ")
except ValueError as erro:
    print("Recusado:", erro)
