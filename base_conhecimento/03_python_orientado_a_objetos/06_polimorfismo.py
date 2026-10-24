"""
Polimorfismo: a mesma chamada, a resposta da classe do objeto.

Apostila, capítulo 5. Estação Code: tópico "polimorfismo".
Python não tem sobrecarga de Java. O segundo def com o mesmo nome apaga o primeiro.
O caminho aqui é parâmetro opcional.

Rode: python 06_polimorfismo.py
"""

from abc import ABC, abstractmethod


class Pagamento(ABC):
    def __init__(self, valor):
        self.valor = valor

    @abstractmethod
    def processar(self):
        pass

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


def finalizar_compra(pagamento):
    # Não pergunta o tipo. Quem chega precisa saber processar e recibo.
    # Forma nova de pagamento: classe nova. Esta função não muda.
    print(pagamento.processar())
    print(pagamento.recibo())


finalizar_compra(Pix(80, "loja@pix.com"))
finalizar_compra(Cartao(300, parcelas=3))


class Dinheiro:
    """Centavos inteiros evitam 0.1 + 0.2 com erro de float."""

    def __init__(self, centavos):
        self.centavos = centavos

    def __add__(self, outro):
        return Dinheiro(self.centavos + outro.centavos)

    def __eq__(self, outro):
        return self.centavos == outro.centavos

    def __lt__(self, outro):
        return self.centavos < outro.centavos

    def __str__(self):
        return f"R$ {self.centavos / 100:.2f}"

    def __repr__(self):
        # Lista e sorted usam __repr__. Sem isto, o print da lista mostra o endereço.
        return self.__str__()


print(Dinheiro(150) + Dinheiro(275))
print("iguais?", Dinheiro(100) == Dinheiro(100))
print("ordenado:", sorted([Dinheiro(300), Dinheiro(150)]))


class Log:
    def enviar(self, mensagem, prioridade="normal"):
        return f"{prioridade}: {mensagem}"


print(Log().enviar("Pronto"))
print(Log().enviar("Pronto", prioridade="alta"))
