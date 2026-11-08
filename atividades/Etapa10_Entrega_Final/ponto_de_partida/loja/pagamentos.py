"""
Formas de pagamento: polimorfismo clássico.

Todas respondem à mesma mensagem, valor_final(valor), cada uma do seu jeito.
Quem chama (o model Pagamento) não precisa saber qual é: só pede o valor.
"""
from abc import ABC, abstractmethod
from decimal import Decimal

CENTAVO = Decimal("0.01")


class FormaPagamento(ABC):
    """Classe abstrata: o contrato que toda forma de pagamento cumpre."""

    nome = "Forma de pagamento"

    @abstractmethod
    def valor_final(self, valor):
        """Recebe o total do pedido e devolve quanto o cliente paga."""

    def descricao(self, valor):
        return f"{self.nome}: R$ {self.valor_final(valor)}"


class Pix(FormaPagamento):
    nome = "Pix"

    def valor_final(self, valor):
        return (valor * Decimal("0.95")).quantize(CENTAVO)  # 5% de desconto


class Cartao(FormaPagamento):
    nome = "Cartão de crédito"

    def __init__(self, parcelas=1):
        self.parcelas = parcelas

    def valor_final(self, valor):
        if self.parcelas <= 3:
            return valor.quantize(CENTAVO)  # até 3x sem juros
        return (valor * Decimal("1.05")).quantize(CENTAVO)  # acima de 3x: +5%

    def descricao(self, valor):  # sobrescreve para mostrar as parcelas
        total = self.valor_final(valor)
        parcela = (total / self.parcelas).quantize(CENTAVO)
        return f"{self.nome}: {self.parcelas}x de R$ {parcela} (total R$ {total})"


class Boleto(FormaPagamento):
    nome = "Boleto"
    TAXA = Decimal("3.50")

    def valor_final(self, valor):
        return (valor + self.TAXA).quantize(CENTAVO)  # taxa fixa do banco


def criar_forma(codigo, parcelas=1):
    """Fábrica: transforma o código gravado no banco no objeto certo."""
    if codigo == "PIX":
        return Pix()
    if codigo == "CARTAO":
        return Cartao(parcelas)
    if codigo == "BOLETO":
        return Boleto()
    raise ValueError(f"Forma de pagamento desconhecida: {codigo}")
