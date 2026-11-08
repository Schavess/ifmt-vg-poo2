"""Cap. 7: exceções próprias (que também são herança)."""


class ErroDaLoja(Exception):            # a mãe de todos os erros da loja
    pass


class EstoqueInsuficiente(ErroDaLoja):
    def __init__(self, produto, pedido, disponivel):
        super().__init__(f"{produto}: pediu {pedido}, há {disponivel}")
        self.disponivel = disponivel


class ProdutoInexistente(ErroDaLoja):
    pass


estoque = {"coxinha": 3, "suco": 0}


def vender(produto, quantidade):
    if produto not in estoque:
        raise ProdutoInexistente(f"não vendemos {produto}")
    if quantidade > estoque[produto]:
        raise EstoqueInsuficiente(produto, quantidade, estoque[produto])
    estoque[produto] -= quantidade
    return f"vendido: {quantidade} {produto}"


for produto, qtd in [("coxinha", 2), ("suco", 1), ("pastel", 1), ("coxinha", 1)]:
    try:
        print(vender(produto, qtd))
    except EstoqueInsuficiente as erro:     # o mais específico primeiro
        print("Sem estoque ->", erro)
    except ErroDaLoja as erro:              # pega qualquer outro erro da loja
        print("Erro da loja ->", erro)
    finally:
        pass                                # rodaria sempre, com ou sem erro
print("Sobrou:", estoque)
