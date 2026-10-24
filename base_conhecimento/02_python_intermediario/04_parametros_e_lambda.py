"""
Parâmetros flexíveis e lambda.

Valor padrão mutável (lista, dicionário) é criado uma vez só e
compartilhado entre as chamadas. Use None e crie a lista dentro.

Lambda é uma função curta de uma expressão. Se precisar de várias linhas,
escreva def.

Rode: python 04_parametros_e_lambda.py
"""


def registrar(mensagem, etiquetas=None):
    if etiquetas is None:
        etiquetas = []
    etiquetas.append(mensagem)
    return etiquetas


print("chamada 1:", registrar("iniciou"))
print("chamada 2, lista nova:", registrar("terminou"))


def resumo(titulo, *itens, **detalhes):
    """*itens junta argumentos posicionais extras numa tupla.
    **detalhes junta argumentos nomeados extras num dicionário.
    """
    print("titulo:", titulo)
    print("itens:", itens)
    print("detalhes:", detalhes)


resumo("Deploy", "api", "banco", ambiente="lab", responsavel="Ana")

# Lambda cabe em sorted quando a chave é uma conta pequena.
produtos = [("Coxinha", 6.5), ("Refrigerante", 4.0), ("Pastel", 7.0)]
por_preco = sorted(produtos, key=lambda produto: produto[1])
print("ordenados pelo preço:", por_preco)

# O mesmo critério com def, quando o nome ajuda a ler.
def preco_do(produto):
    return produto[1]


print("mesma ordem:", sorted(produtos, key=preco_do))
