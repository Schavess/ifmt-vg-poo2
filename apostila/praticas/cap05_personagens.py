"""
Prática do Cap. 5: polimorfismo e métodos especiais.

Mesma mensagem (atacar), respostas diferentes.
"""


class Personagem:
    def __init__(self, nome, forca):
        self.nome = nome
        self.forca = forca

    def atacar(self):
        return self.forca

    def __str__(self):
        # TODO 1: devolva f"{self.nome} ({type(self).__name__})", o texto que o
        #   print vai mostrar
        return super().__str__()


class Guerreiro(Personagem):
    # TODO 2: sobrescreva atacar(self): o guerreiro causa o dobro da força
    #   (self.forca * 2)
    pass


class Mago(Personagem):
    def __init__(self, nome, forca, mana):
        super().__init__(nome, forca)
        self.mana = mana

    # TODO 3: sobrescreva atacar(self): o mago causa força + mana
    pass


def dano_do_time(time):
    # TODO 4: some o atacar() de todos, sem perguntar o tipo de ninguém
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


time = [Personagem("Tuiuiú", 5), Guerreiro("Onça", 10), Mago("Capivara", 3, 7)]
confira(1, "print mostra nome e classe", lambda: str(time[1]) == "Onça (Guerreiro)")
confira(2, "guerreiro dá o dobro", lambda: time[1].atacar() == 20)
confira(3, "mago soma a mana", lambda: time[2].atacar() == 10)
confira(4, "dano do time inteiro", lambda: dano_do_time(time) == 35)
print()
if _resultado["falta"] == 0:
    print("Tudo certo! Prática concluída.")
else:
    print(f"Faltam {_resultado['falta']} item(ns). Volte aos TODO marcados como [FALTA].")
