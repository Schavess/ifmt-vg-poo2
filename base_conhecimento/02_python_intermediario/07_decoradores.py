"""
Decoradores: uma função que embrulha outra.

@property, @abstractmethod, @dataclass e @admin.register são decoradores.
A ideia é a mesma: receber uma função (ou classe) e devolver outra,
com um comportamento a mais.

Rode: python 07_decoradores.py
"""


def avisar(funcao):
    def embrulho(*args, **kwargs):
        print("entrou em", funcao.__name__)
        resultado = funcao(*args, **kwargs)
        print("saiu de", funcao.__name__)
        return resultado

    return embrulho


@avisar
def dobrar(numero):
    return numero * 2


# @avisar acima de def é o mesmo que: dobrar = avisar(dobrar)
print("resultado:", dobrar(4))


class Conta:
    def __init__(self, saldo):
        # O sublinhado avisa: use a property, não mexa direto.
        self._saldo = saldo

    @property
    def saldo(self):
        return self._saldo


conta = Conta(100)
print("saldo lido como atributo:", conta.saldo)
# conta.saldo = 0  quebra: esta property não tem setter. Isso é encapsulamento.
