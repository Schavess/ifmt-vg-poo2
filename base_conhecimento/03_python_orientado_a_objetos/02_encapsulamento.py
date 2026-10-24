"""
Encapsulamento: a regra fica dentro do objeto.

Quem usa a conta chama depositar e sacar. Não soma no saldo por fora,
porque por fora a validação some.

O sublinhado _saldo é convenção da turma: "trate como interno".
Python não impede o acesso. A disciplina vem do desenho da classe.

Rode: python 02_encapsulamento.py
"""


class ContaBancaria:
    def __init__(self, titular, saldo=0.0):
        self.titular = titular
        self._saldo = 0.0
        # Passa pelo mesmo caminho de um depósito, para o estado inicial
        # também respeitar a regra. Saldo zero não precisa depositar.
        if saldo:
            self.depositar(saldo)

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Depósito deve ser positivo")
        self._saldo += valor

    def sacar(self, valor):
        if valor <= 0:
            raise ValueError("Saque deve ser positivo")
        if valor > self._saldo:
            raise ValueError("Saldo insuficiente")
        self._saldo -= valor


conta = ContaBancaria("Ana", 100)
print("leitura pelo property:", conta.saldo)

try:
    conta.depositar(-10)
except ValueError as erro:
    print("depósito rejeitado:", erro)

print("saldo segue:", conta.saldo)
print("Atribuir conta._saldo = -1 furaria a regra. Por isso o uso é pelos métodos.")
