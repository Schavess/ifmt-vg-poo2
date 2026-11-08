"""
Prática do Cap. 7: exceções próprias.
"""


class ErroCaixa(Exception):
    """A mãe de todos os erros do caixa eletrônico."""


# TODO 1: crie ValorInvalido e SaldoInsuficiente, as duas herdando de ErroCaixa
#   (corpo: pass)
class ValorInvalido(Exception):
    pass


class SaldoInsuficiente(Exception):
    pass


class Conta:
    def __init__(self, saldo):
        self.saldo = saldo

    def sacar(self, valor):
        # TODO 2: se valor <= 0: raise ValorInvalido("valor deve ser positivo")
        pass
        # TODO 3: se valor > self.saldo: raise SaldoInsuficiente(f"saldo de R$
        #   {self.saldo}")
        pass
        self.saldo -= valor


def tentar_sacar(conta, valor):
    # TODO 4: chame conta.sacar(valor) dentro de um try e devolva "ok". No
    #   except ErroCaixa as erro, devolva f"erro: {erro}"
    return "ok"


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


confira(1, "as duas exceções são filhas de ErroCaixa", lambda: issubclass(ValorInvalido, ErroCaixa) and issubclass(SaldoInsuficiente, ErroCaixa))
confira(2, "valor negativo é recusado", lambda: tentar_sacar(Conta(10), -5) == "erro: valor deve ser positivo")
confira(3, "saque maior que o saldo é recusado", lambda: tentar_sacar(Conta(10), 50) == "erro: saldo de R$ 10")
confira(4, "saque normal funciona e baixa o saldo", lambda: (lambda c: (tentar_sacar(c, 4), c.saldo))(Conta(10)) == ("ok", 6))
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
