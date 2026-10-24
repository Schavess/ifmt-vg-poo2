"""
Classe abstrata (contrato formal) e duck typing (contrato informal).

Apostila, capítulo 4. Estação Code: tópico "contratos".
ABC do Python não é a mesma coisa que Meta.abstract = True do Django.
Aquele caso está em 04_django/05_heranca_de_models.py.

Rode: python 05_classes_abstratas_duck_typing.py
"""

from abc import ABC, abstractmethod


class Pagamento(ABC):
    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def processar(self):
        """Toda forma de pagamento precisa implementar isto."""

    def recibo(self):
        return f"Pago R$ {self.valor:.2f} via {self.__class__.__name__}"


class Pix(Pagamento):
    def __init__(self, valor, chave):
        super().__init__(valor)
        self.chave = chave

    def processar(self):
        return f"Pix de R$ {self.valor:.2f} enviado para {self.chave}"


class Cartao(Pagamento):
    def __init__(self, valor, parcelas=1):
        super().__init__(valor)
        self.parcelas = parcelas

    def processar(self):
        return f"Cartão: {self.parcelas}x de R$ {self.valor / self.parcelas:.2f}"


class Boleto:
    """Não herda de Pagamento. Ainda assim tem processar. Isso é duck typing."""

    def __init__(self, valor):
        self.valor = valor

    def processar(self):
        return "Boleto gerado"


try:
    Pagamento(100)
except TypeError as erro:
    print("não instancia o contrato:", erro.__class__.__name__)

print(Pix(50, "a@b.com").processar())

for meio in (Pix(50, "a@b.com"), Boleto(30)):
    print(meio.processar())
