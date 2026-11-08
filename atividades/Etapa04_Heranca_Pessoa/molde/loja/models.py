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
    # TODO 1: herança: Cliente já ganha nome, email e telefone de Pessoa. Falta só o que é dele:
    #   cpf = models.CharField("CPF", max_length=14, unique=True),
    #   class Meta(Pessoa.Meta) com verbose_name "cliente" e verbose_name_plural "clientes"
    #   e __str__ devolvendo f"{self.nome} (cliente)"
    pass


class Funcionario(Pessoa):
    # TODO 2: o mesmo para Funcionario: campo cargo (CharField, max_length=50), Meta(Pessoa.Meta)
    #   e __str__ devolvendo f"{self.nome} - {self.cargo}"
    pass
