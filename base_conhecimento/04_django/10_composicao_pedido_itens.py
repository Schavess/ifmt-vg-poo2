"""
Composição no domínio: o pedido tem itens. O produto do catálogo não é parte do pedido.

Apagar o pedido pode apagar os itens (CASCADE na FK do item para o pedido).
Apagar o pedido não apaga o produto: outros pedidos ainda podem citá-lo.
Para essa ligação, PROTECT ou uma regra equivalente impede o acidente.

Apostila, capítulo 15. Estação Code: tópico "dominio".
Não é um CRUD novo. É o mapa para reconhecer a relação no projeto do grupo.

Rode: python 10_composicao_pedido_itens.py
"""


class Produto:
    def __init__(self, nome):
        self.nome = nome

    def __repr__(self):
        return self.nome


class ItemPedido:
    def __init__(self, pedido, produto, quantidade):
        self.pedido = pedido
        self.produto = produto
        self.quantidade = quantidade
        pedido.itens.append(self)


class Pedido:
    def __init__(self, numero):
        self.numero = numero
        self.itens = []

    def apagar(self, catalogo):
        # Itens vivem com este pedido. O catálogo fica.
        self.itens.clear()
        print(f"pedido {self.numero} removido. Catálogo segue: {catalogo}")


coxinha = Produto("Coxinha")
catalogo = [coxinha]
pedido = Pedido(101)
ItemPedido(pedido, coxinha, quantidade=2)

print("pedido tem itens:", [(item.produto, item.quantidade) for item in pedido.itens])
print("frase: o pedido tem itens. O item não é um produto. O item referencia um produto.")
pedido.apagar(catalogo)
