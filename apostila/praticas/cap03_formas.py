"""
Prática do Cap. 3: abstração e classe abstrata.

Forma é um contrato: toda forma sabe calcular a área. Retângulo e círculo cumprem o contrato.
"""
import math
from abc import ABC, abstractmethod


class Forma(ABC):
    # TODO 1: declare o contrato: um método area(self) marcado com
    #   @abstractmethod, com corpo ... (três pontos)
    pass

    def descricao(self):
        return f"{type(self).__name__} com área {self.area():.2f}"


class Retangulo(Forma):
    def __init__(self, base, altura):
        self.base = base
        self.altura = altura

    # TODO 2: implemente area(self): devolva base * altura
    pass


class Circulo(Forma):
    def __init__(self, raio):
        self.raio = raio

    # TODO 3: implemente area(self): devolva math.pi * raio ** 2
    pass


def area_total(formas):
    # TODO 4: some a área de todas as formas da lista, SEM nenhum if sobre o
    #   tipo. Dica: return sum(f.area() for f in formas)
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


def _forma_e_abstrata():
    try:
        Forma()
    except TypeError:
        return True
    return False


confira(1, "Forma é abstrata (não dá para criar)", _forma_e_abstrata)
confira(2, "área do retângulo 3 x 4", lambda: Retangulo(3, 4).area() == 12)
confira(3, "área do círculo de raio 1", lambda: round(Circulo(1).area(), 2) == 3.14)
confira(4, "área total sem if", lambda: round(area_total([Retangulo(3, 4), Circulo(1)]), 2) == 15.14)
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
