"""Cap. 1: classe, objeto, self e __init__."""


class CartaoCantina:
    def __init__(self, dono, saldo=0.0):   # roda no momento em que o objeto nasce
        self.dono = dono                    # self é "este objeto aqui"
        self.saldo = saldo

    def pagar(self, valor):                 # método: algo que o objeto sabe fazer
        if valor > self.saldo:
            return False
        self.saldo -= valor
        return True


ana = CartaoCantina("Ana", 20.0)            # cada chamada cria um objeto novo
bruno = CartaoCantina("Bruno")

print("Salgado:", ana.pagar(6.5))           # True
print("Combo:", ana.pagar(30))              # False: não tem saldo
print(ana.dono, "tem R$", ana.saldo)        # Ana tem R$ 13.5
print(bruno.dono, "tem R$", bruno.saldo)    # objetos diferentes, dados diferentes

copia = ana                                 # NÃO copia: as duas variáveis apontam para o mesmo objeto
copia.saldo = 100
print("ana.saldo agora:", ana.saldo)        # 100
print("ana is copia?", ana is copia)        # True
