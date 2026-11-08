"""
Prática do Cap. 1: classes e objetos.

Complete os TODO na ordem. Depois de cada um, rode o arquivo (F5)
e veja a conferência no final: [OK] ou [FALTA].
"""


class Lanche:
    def __init__(self, nome, preco):
        # TODO 1: guarde os dois parâmetros como atributos do objeto: self.nome
        #   = nome e self.preco = preco
        pass

    def descricao(self):
        # TODO 2: devolva (return) o texto f"{self.nome} - R$ {self.preco:.2f}"
        pass

    def aplicar_desconto(self, percentual):
        # TODO 3: diminua o preço: self.preco = self.preco - self.preco *
        #   percentual / 100
        pass


# TODO 4: crie dois objetos: coxinha = Lanche("Coxinha", 6.0) e suco =
#   Lanche("Suco", 4.5)
coxinha = None
suco = None

# TODO 5: aplique 10% de desconto SÓ na coxinha (chame o método aplicar_desconto
#   do objeto coxinha)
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


confira(1, "o lanche guarda nome e preço", lambda: Lanche("Pão", 3).nome == "Pão" and Lanche("Pão", 3).preco == 3)
confira(2, "descricao() monta o texto", lambda: Lanche("Pão", 3).descricao() == "Pão - R$ 3.00")
confira(3, "aplicar_desconto() muda o preço", lambda: (lambda x: (x.aplicar_desconto(50), x.preco)[1])(Lanche("Pão", 4)) == 2)
confira(4, "dois objetos diferentes foram criados", lambda: isinstance(coxinha, Lanche) and isinstance(suco, Lanche) and coxinha is not suco)
confira(5, "o desconto foi só na coxinha", lambda: round(coxinha.preco, 2) == 5.4 and suco.preco == 4.5)
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
