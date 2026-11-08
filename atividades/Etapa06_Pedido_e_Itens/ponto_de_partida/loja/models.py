from django.db import models


# Os models da loja entram a partir da Etapa 2.


class Categoria(models.Model):
    """Abstração: de uma categoria, a loja só precisa do nome e da descrição."""

    nome = models.CharField("Nome", max_length=60, unique=True)
    descricao = models.TextField("Descrição", blank=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "categoria"
        verbose_name_plural = "categorias"

    def __str__(self):
        return self.nome


class Produto(models.Model):
    """Associação: o produto conhece a sua categoria (ForeignKey)."""

    nome = models.CharField("Nome", max_length=100)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,  # não deixa apagar categoria que ainda tem produto
        related_name="produtos",
        verbose_name="Categoria",
    )
    preco = models.DecimalField("Preço (R$)", max_digits=8, decimal_places=2)
    estoque = models.PositiveIntegerField("Estoque", default=0)

    class Meta:
        ordering = ["nome"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return f"{self.nome} (R$ {self.preco})"


class Pessoa(models.Model):
    """Herança de model: Pessoa NÃO vira tabela (abstract = True).
    Os campos descem para Cliente e Funcionario."""

    nome = models.CharField("Nome", max_length=100)
    email = models.EmailField("E-mail", blank=True)
    telefone = models.CharField("Telefone", max_length=20, blank=True)

    class Meta:
        abstract = True
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Cliente(Pessoa):
    cpf = models.CharField("CPF", max_length=14, unique=True)

    class Meta(Pessoa.Meta):
        verbose_name = "cliente"
        verbose_name_plural = "clientes"

    def __str__(self):  # polimorfismo: cada filha se apresenta do seu jeito
        return f"{self.nome} (cliente)"


class Funcionario(Pessoa):
    cargo = models.CharField("Cargo", max_length=50)

    class Meta(Pessoa.Meta):
        verbose_name = "funcionário"
        verbose_name_plural = "funcionários"

    def __str__(self):
        return f"{self.nome} - {self.cargo}"


class Fornecedor(models.Model):
    """Fornecedor é empresa, não pessoa: por isso não herda de Pessoa."""

    razao_social = models.CharField("Razão social", max_length=120)
    cnpj = models.CharField("CNPJ", max_length=18, unique=True)
    contato = models.CharField("Contato", max_length=100, blank=True)

    class Meta:
        ordering = ["razao_social"]
        verbose_name = "fornecedor"
        verbose_name_plural = "fornecedores"

    def __str__(self):
        return self.razao_social
