"""
Herança: a filha é um tipo da mãe.

Teste da frase: "aluno é uma pessoa" cabe. "pedido é um produto" não cabe.
Apostila, capítulo 3. Estação Code: tópico "heranca".

Rode: python 04_heranca.py
"""


class Pessoa:
    def __init__(self, nome, cpf):
        self.nome = nome
        self.cpf = cpf

    def apresentar(self):
        return f"Sou {self.nome}"


class Aluno(Pessoa):
    def __init__(self, nome, cpf, matricula):
        # Sem super(), nome e cpf não nascem: o __init__ da filha substitui o da mãe.
        super().__init__(nome, cpf)
        self.matricula = matricula


class Professor(Pessoa):
    def __init__(self, nome, cpf, siape):
        super().__init__(nome, cpf)
        self.siape = siape

    def apresentar(self):
        # Sobrescrita: a versão da filha é a que roda.
        return f"Sou o professor {self.nome}"


ana = Aluno("Ana", "111", "2026001")
prof = Professor("Arthur", "222", "siape")

print(ana.apresentar())
print(prof.apresentar())
print("Ana é Aluno?", isinstance(ana, Aluno))
print("Ana é Pessoa?", isinstance(ana, Pessoa))
print("Aluno é subclasse de Pessoa?", issubclass(Aluno, Pessoa))

# Toda classe herda de object, mesmo sem escrever (object) na definição.
print("Pessoa herda de object?", issubclass(Pessoa, object))


class Monitor:
    def apresentar(self):
        return "Sou monitor"


class AlunoMonitor(Aluno, Monitor):
    """Mixin: um comportamento a mais. Herança múltipla existe; evite no integrado.
    O Django usa mixins como LoginRequiredMixin. A ordem de busca é o MRO.
    """


print("ordem de busca:", [cls.__name__ for cls in AlunoMonitor.__mro__])
