"""Cap. 5: polimorfismo, métodos especiais e duck typing."""


class Ingresso:
    def __init__(self, evento, valor):
        self.evento = evento
        self.valor = valor

    def preco(self):
        return self.valor

    def __str__(self):                        # o que aparece no print
        return f"{self.evento}: R$ {self.preco():.2f}"

    def __eq__(self, outro):                  # o que o == compara
        return isinstance(outro, Ingresso) and self.preco() == outro.preco()


class MeiaEntrada(Ingresso):
    def preco(self):                          # mesma mensagem, outra resposta
        return self.valor / 2


class Cortesia(Ingresso):
    def preco(self):
        return 0.0


vendidos = [Ingresso("Show na Orla", 80), MeiaEntrada("Show na Orla", 80), Cortesia("Show na Orla", 80)]
for ingresso in vendidos:
    print(ingresso)                           # cada um responde do seu jeito
print("Total:", sum(i.preco() for i in vendidos))
print("Inteira == meia?", vendidos[0] == vendidos[1])


class Rifa:                                   # NÃO herda de Ingresso...
    def preco(self):
        return 5.0


# ...mas tem preco(): o Python aceita ("se anda como pato e grasna como pato...")
print("Com a rifa:", sum(x.preco() for x in vendidos + [Rifa()]))
