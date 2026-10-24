"""
Model abstrato: a mãe não vira tabela. Os campos descem para as filhas.

No Django:
    class Pessoa(models.Model):
        nome = models.CharField(max_length=100)

        class Meta:
            abstract = True

Isso não é ABC nem @abstractmethod. ABC exige método. abstract = True
compartilha colunas. Apostila, capítulo 11.3. Estação Code: "modelabstrato".

Rode: python 05_heranca_de_models.py
"""


class Pessoa:
    """Meta.abstract = True. Não há tabela pessoa."""

    colunas_comuns = ("nome", "email")

    def __init__(self, nome, email):
        self.nome = nome
        self.email = email

    def __str__(self):
        return self.nome


class Cliente(Pessoa):
    # Tabela cliente: nome, email e cpf. As duas primeiras vieram da mãe.
    def __init__(self, nome, email, cpf):
        super().__init__(nome, email)
        self.cpf = cpf


class Funcionario(Pessoa):
    def __init__(self, nome, email, cargo):
        super().__init__(nome, email)
        self.cargo = cargo

    def __str__(self):
        # Sobrescrita. O admin mostraria este texto, não o da mãe.
        return f"{self.nome} ({self.cargo})"


tabelas = {
    "pessoa": None,
    "cliente": ("nome", "email", "cpf"),
    "funcionario": ("nome", "email", "cargo"),
}

print("tabela pessoa:", tabelas["pessoa"])
print("tabela cliente:", tabelas["cliente"])
print(Cliente("Ana", "ana@exemplo.local", "000.000.000-00"))
print(Funcionario("Bruno", "bruno@exemplo.local", "suporte"))
print("Herança multi-tabela (sem abstract) existe e não entra nesta disciplina.")
