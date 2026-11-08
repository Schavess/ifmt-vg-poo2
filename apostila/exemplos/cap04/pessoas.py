"""Cap. 4: herança e super()."""


class Pessoa:
    def __init__(self, nome, email=""):
        self.nome = nome
        self.email = email

    def apresentar(self):
        return f"Sou {self.nome}"


class Aluno(Pessoa):                          # Aluno É UMA Pessoa
    def __init__(self, nome, matricula, email=""):
        super().__init__(nome, email)         # a mãe cuida de nome e email
        self.matricula = matricula            # a filha acrescenta o que é dela

    def apresentar(self):                     # sobrescreve, aproveitando a mãe
        return super().apresentar() + f", aluno de matrícula {self.matricula}"


class Professor(Pessoa):
    def __init__(self, nome, disciplina, email=""):
        super().__init__(nome, email)
        self.disciplina = disciplina


ana = Aluno("Ana", "2026001")
arthur = Professor("Arthur", "POO II")
print(ana.apresentar())                       # Sou Ana, aluno de matrícula 2026001
print(arthur.apresentar())                    # Sou Arthur  (herdou sem mudar nada)
print(isinstance(ana, Pessoa))                # True
print(Aluno.__mro__)                          # a ordem em que o Python procura os métodos
