"""
Composição: o objeto tem outro objeto.

"Carro é um motor" é herança errada. "Carro tem um motor" é composição.
Se o comportamento precisa ser trocado em execução, componha com uma estratégia.
Apostila, capítulo 6. Estação Code: tópico "composicao".

Rode: python 07_composicao.py
"""


class Motor:
    def __init__(self, potencia):
        self.potencia = potencia

    def ligar(self):
        return "Vrum"


class Carro:
    def __init__(self, modelo, potencia):
        self.modelo = modelo
        self.motor = Motor(potencia)

    def ligar(self):
        return f"{self.modelo}: {self.motor.ligar()}"


print(Carro("Gol", 80).ligar())


class FreteCorreios:
    def calcular(self, peso):
        return 15 + 2 * peso


class FreteMotoboy:
    def calcular(self, peso):
        return 10.0


class Pedido:
    def __init__(self, peso, frete):
        self.peso = peso
        self.frete = frete

    def custo_frete(self):
        return self.frete.calcular(self.peso)


pedido = Pedido(peso=3, frete=FreteCorreios())
print("correios:", pedido.custo_frete())
pedido.frete = FreteMotoboy()
print("motoboy:", pedido.custo_frete())
print("O pedido não mudou de classe. Mudou a peça que calcula o frete.")
