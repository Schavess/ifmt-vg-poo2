"""Cap. 3: abstração e classe abstrata (ABC)."""
from abc import ABC, abstractmethod


class FormaPagamento(ABC):
    """O contrato: toda forma de pagamento sabe calcular o valor final."""

    @abstractmethod
    def valor_final(self, valor):
        ...

    def recibo(self, valor):                 # método concreto: vem pronto para as filhas
        return f"{type(self).__name__}: R$ {self.valor_final(valor):.2f}"


class Pix(FormaPagamento):
    def valor_final(self, valor):
        return valor * 0.95


class Boleto(FormaPagamento):
    def valor_final(self, valor):
        return valor + 3.50


print(Pix().recibo(100))       # Pix: R$ 95.00
print(Boleto().recibo(100))    # Boleto: R$ 103.50

try:
    FormaPagamento()           # não dá para criar a abstrata
except TypeError as erro:
    print("Erro:", erro)


class Cheque(FormaPagamento):  # esqueceu de implementar valor_final
    pass


try:
    Cheque()
except TypeError as erro:
    print("Erro:", erro)
