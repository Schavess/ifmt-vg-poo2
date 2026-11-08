"""
Prática do Cap. 6: composição.

A mochila é dona dos seus itens: ela mesma cria cada item.
"""


class Item:
    def __init__(self, nome, peso_kg):
        self.nome = nome
        self.peso_kg = peso_kg


class Mochila:
    def __init__(self, dono):
        self.dono = dono
        # TODO 1: crie a lista interna de itens, vazia: self._itens = []
        pass

    def adicionar(self, nome, peso_kg):
        # TODO 2: a MOCHILA cria o item: self._itens.append(Item(nome, peso_kg))
        pass

    def peso_total(self):
        # TODO 3: devolva a soma dos pesos (pergunte o peso a cada item)
        pass

    def mais_pesado(self):
        # TODO 4: devolva o NOME do item mais pesado, ou None se estiver vazia.
        #   Dica: max(self._itens, key=lambda i: i.peso_kg)
        pass

    def __len__(self):
        return len(self._itens)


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


def _mochila_cheia():
    m = Mochila("Ana")
    m.adicionar("Caderno", 0.5)
    m.adicionar("Notebook", 2.0)
    return m


confira(1, "a mochila nasce vazia", lambda: len(Mochila("Ana")) == 0)
confira(2, "adicionar cria o item", lambda: len(_mochila_cheia()) == 2)
confira(3, "peso total", lambda: _mochila_cheia().peso_total() == 2.5)
confira(4, "o mais pesado", lambda: _mochila_cheia().mais_pesado() == "Notebook" and Mochila("x").mais_pesado() is None)
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
