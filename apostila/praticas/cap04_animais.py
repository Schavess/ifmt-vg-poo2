"""
Prática do Cap. 4: herança e super().
"""


class Animal:
    def __init__(self, nome):
        self.nome = nome

    def falar(self):
        return "..."

    def apresentar(self):
        return f"{self.nome} diz {self.falar()}"


# TODO 1: crie a classe Cachorro herdando de Animal: class Cachorro(Animal):
class Cachorro:
    def __init__(self, nome, raca):
        # TODO 2: chame o construtor da mãe com super().__init__(nome) e guarde
        #   a raça em self.raca
        pass

    def falar(self):
        # TODO 3: sobrescreva: o cachorro diz "Au!"
        pass


class Gato(Animal):
    def falar(self):
        return "Miau!"

    def apresentar(self):
        # TODO 4: aproveite a mãe: devolva super().apresentar() + " e ignora
        #   você"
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


confira(1, "Cachorro é um Animal", lambda: issubclass(Cachorro, Animal))
confira(2, "o cachorro tem nome (da mãe) e raça (dele)", lambda: (Cachorro("Rex", "vira-lata").nome, Cachorro("Rex", "vira-lata").raca) == ("Rex", "vira-lata"))
confira(3, "o cachorro late", lambda: Cachorro("Rex", "x").apresentar() == "Rex diz Au!")
confira(4, "o gato usa super()", lambda: Gato("Mimi").apresentar() == "Mimi diz Miau! e ignora você")
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
