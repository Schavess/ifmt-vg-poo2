"""
Classes, objetos, self e __init__.

Revisão da apostila, capítulo 1. A turma já viu isso no nivelamento.
Se este arquivo travar a leitura, os pilares seguintes ficam sem base.

Rode: python 01_classes_objetos_conta.py
"""


class ContaBancaria:
    def __init__(self, titular, saldo=0.0):
        # self é a conta que está sendo criada nesta chamada.
        # titular, sem self, é só o parâmetro e some no fim do método.
        self.titular = titular
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo

    def depositar(self, valor):
        if valor <= 0:
            raise ValueError("Depósito deve ser positivo")
        self._saldo += valor

    def sacar(self, valor):
        if valor > self._saldo:
            raise ValueError("Saldo insuficiente")
        self._saldo -= valor

    def __str__(self):
        # Sobrescreve o texto herdado de object. Sem isto, o print mostra
        # um endereço de memória.
        return f"{self.titular}: R$ {self._saldo:.2f}"


conta_ana = ContaBancaria("Ana", 100)
conta_bruno = ContaBancaria("Bruno")
conta_ana.depositar(50)
conta_ana.sacar(30)

print(conta_ana)
print(conta_bruno)
print("duas contas, dois saldos. A classe é o molde; o objeto é a conta.")

try:
    conta_ana.sacar(1000)
except ValueError as erro:
    print("regra da conta:", erro)

print("saldo depois da tentativa inválida:", conta_ana.saldo)
