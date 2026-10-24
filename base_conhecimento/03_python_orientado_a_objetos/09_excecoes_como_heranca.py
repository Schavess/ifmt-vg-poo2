"""
Exceções próprias: herança numa hierarquia que a turma já usa com try.

except na classe mãe captura as filhas, porque a filha é um tipo da mãe.
Apostila, capítulo 8.

Rode: python 09_excecoes_como_heranca.py
"""


class ErroLoja(Exception):
    """Base para os erros deste domínio. Quem captura ErroLoja pega as filhas."""


class EstoqueInsuficiente(ErroLoja):
    def __init__(self, produto, pedido):
        super().__init__(f"Estoque insuficiente de {produto} para {pedido} unidades")
        self.produto = produto
        self.pedido = pedido


class PagamentoRecusado(ErroLoja):
    pass


def vender(produto, quantidade, estoque):
    if quantidade > estoque:
        raise EstoqueInsuficiente(produto, quantidade)
    return estoque - quantidade


try:
    vender("Coxinha", 50, estoque=10)
except ErroLoja as erro:
    print("problema da loja:", erro)

try:
    raise PagamentoRecusado("operadora recusou")
except EstoqueInsuficiente:
    print("isto não roda: pagamento recusado não é estoque")
except ErroLoja as erro:
    print("caiu na mãe:", erro)
