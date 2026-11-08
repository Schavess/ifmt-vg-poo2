"""Cap. 6: composição ("tem um") e associação."""


class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


class ItemPedido:
    def __init__(self, produto, quantidade):
        self.produto = produto        # associação: o produto existe fora do item
        self.quantidade = quantidade

    def subtotal(self):
        return self.produto.preco * self.quantidade


class Pedido:
    def __init__(self, cliente):
        self.cliente = cliente
        self._itens = []              # composição: o pedido é dono da lista

    def adicionar(self, produto, quantidade=1):
        self._itens.append(ItemPedido(produto, quantidade))   # quem cria a parte é o todo

    def total(self):
        return sum(item.subtotal() for item in self._itens)  # o todo delega às partes

    def __len__(self):
        return len(self._itens)


coxinha = Produto("Coxinha", 6.0)
suco = Produto("Suco", 4.5)

pedido = Pedido("Ana")
pedido.adicionar(coxinha, 2)
pedido.adicionar(suco)
print(f"Pedido de {pedido.cliente}: {len(pedido)} itens, total R$ {pedido.total():.2f}")
