"""
Prática do Cap. 2: encapsulamento e @property.

Uma garrafa tem capacidade fixa e um volume que só muda por encher() e beber().
"""


class Garrafa:
    def __init__(self, capacidade_ml):
        self.capacidade_ml = capacidade_ml
        # TODO 1: crie o atributo interno self._volume começando em 0 (o _
        #   indica: não mexa de fora)
        pass

    @property
    def volume(self):
        # TODO 2: devolva self._volume. Como não existe @volume.setter, a
        #   propriedade fica só de leitura
        pass

    def encher(self, ml):
        # TODO 3: some ml ao _volume, mas sem passar da capacidade. Dica:
        #   self._volume = min(self.capacidade_ml, self._volume + ml)
        pass

    def beber(self, ml):
        # TODO 4: se ml for maior que o _volume, devolva False sem mudar nada.
        #   Senão, subtraia ml do _volume e devolva True
        pass

    @property
    def vazia(self):
        # TODO 5: devolva True quando o _volume for 0 (uma property calculada)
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


def _nao_aceita_atribuir():
    g = Garrafa(500)
    try:
        g.volume = 999
    except AttributeError:
        return True
    return False


confira(1, "a garrafa nasce vazia", lambda: Garrafa(500)._volume == 0)
confira(2, "volume pode ser lido", lambda: Garrafa(500).volume == 0)
confira(2, "volume NÃO pode ser alterado de fora", lambda: _nao_aceita_atribuir())
confira(3, "encher não passa da capacidade", lambda: (lambda g: (g.encher(300), g.encher(300), g.volume)[2])(Garrafa(500)) == 500)
confira(4, "beber mais do que tem é recusado", lambda: (lambda g: (g.encher(100), g.beber(200), g.volume))(Garrafa(500))[1:] == (False, 100))
confira(4, "beber o que tem funciona", lambda: (lambda g: (g.encher(100), g.beber(60), g.volume))(Garrafa(500))[1:] == (True, 40))
confira(5, "vazia é calculada", lambda: Garrafa(500).vazia is True)
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
