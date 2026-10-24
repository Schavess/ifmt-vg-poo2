"""
Sobrescrever save é polimorfismo: a filha muda o que a mãe faria ao gravar.

Se a gravação padrão ainda precisa acontecer, chame super().save(*args, **kwargs).
Sem isso, a regra roda e o registro novo não fica no banco.

Apostila, capítulo 11.4. Estação Code: tópico "save".
O exemplo didático atualiza estoque. No projeto da turma, o mesmo cuidado
vale para qualquer save que você redefinir no model do grupo.

Rode: python 06_save_polimorfismo.py
"""


class Produto:
    def __init__(self, nome, estoque):
        self.nome = nome
        self.estoque = estoque

    def save(self):
        print(f"  gravou produto {self.nome}, estoque {self.estoque}")


class Movimentacao:
    ENTRADA, SAIDA = "E", "S"

    def __init__(self, produto, tipo, quantidade):
        self.produto = produto
        self.tipo = tipo
        self.quantidade = quantidade
        self.gravada = False

    def save(self, *args, **kwargs):
        if self.tipo == self.SAIDA:
            self.produto.estoque -= self.quantidade
        else:
            self.produto.estoque += self.quantidade
        self.produto.save()
        # No Django esta linha é super().save(*args, **kwargs).
        # Aqui o "pai" é só marcar que a movimentação existe.
        self.gravada = True


coxinha = Produto("Coxinha", 10)
entrada = Movimentacao(coxinha, Movimentacao.ENTRADA, 5)
entrada.save()
print("movimentação gravada?", entrada.gravada)


class MovimentacaoEsquecida(Movimentacao):
    def save(self, *args, **kwargs):
        # A regra de estoque rodou. Faltou super().save: no Django a linha não nasce.
        if self.tipo == self.SAIDA:
            self.produto.estoque -= self.quantidade
        else:
            self.produto.estoque += self.quantidade
        self.produto.save()


esquecida = MovimentacaoEsquecida(coxinha, Movimentacao.SAIDA, 1)
esquecida.save()
print("estoque depois da saída:", coxinha.estoque)
print("movimentação esquecida gravada?", esquecida.gravada)
