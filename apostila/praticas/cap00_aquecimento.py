"""
Prática do Cap. 0: aquecimento em Python (antes das classes).

Como fazer:
1. Leia o TODO 1, escreva o código logo abaixo dele, no lugar do pass.
2. Rode o arquivo (F5) e olhe a conferência lá no final.
3. Passou para [OK]? Vá para o TODO 2. Ficou [FALTA]? Leia a mensagem entre parênteses.
"""


def saudacao(nome):
    # TODO 1: devolva (return) o texto f"Olá, {nome}!"
    pass


def media(nota1, nota2):
    # TODO 2: devolva a média das duas notas: (nota1 + nota2) / 2
    pass


def situacao(nota):
    # TODO 3: use if/else: nota >= 6 devolve "aprovado", senão devolve
    #   "recuperação"
    pass


def soma_da_lista(numeros):
    total = 0
    # TODO 4: percorra a lista com for numero in numeros: e acumule total =
    #   total + numero
    pass
    return total


def precos_com_desconto(precos):
    # TODO 5: monte uma lista nova com cada preço * 0.9. Dica: [p * 0.9 for p in
    #   precos]
    return []


def conta_estoque(estoque, produto):
    # TODO 6: estoque é um dicionário {"pão": 10, ...}. Devolva a quantidade do
    #   produto, ou 0 se não existir: estoque.get(produto, 0)
    pass


# ======================================================================
# CONFERÊNCIA AUTOMÁTICA: não mexa daqui para baixo.
# Rode o arquivo (F5) e veja quais TODO ainda faltam.
# ======================================================================
_resultado = {"ok": 0, "falta": 0}


def confira(numero, descricao, teste):
    try:
        certo = bool(teste())
        erro = ""
    except Exception as e:  # o TODO ainda não foi feito, ou foi feito com erro
        certo = False
        erro = f"  ({type(e).__name__}: {e})"
    if certo:
        _resultado["ok"] += 1
        print(f"[OK]    TODO {numero}: {descricao}")
    else:
        _resultado["falta"] += 1
        print(f"[FALTA] TODO {numero}: {descricao}{erro}")


confira(1, "saudação com f-string", lambda: saudacao("Ana") == "Olá, Ana!")
confira(2, "média de duas notas", lambda: media(5, 8) == 6.5)
confira(3, "if/else da situação", lambda: situacao(6) == "aprovado" and situacao(5.9) == "recuperação")
confira(4, "for somando a lista", lambda: soma_da_lista([2, 3, 5]) == 10)
confira(5, "lista nova com desconto", lambda: [round(p, 2) for p in precos_com_desconto([10, 20])] == [9.0, 18.0])
confira(6, "dicionário com valor padrão", lambda: conta_estoque({"pão": 10}, "pão") == 10 and conta_estoque({}, "suco") == 0)
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
