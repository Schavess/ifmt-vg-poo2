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

    # TODO 1: a Categoria se apresenta pelo nome: crie __str__(self) devolvendo self.nome


class Produto(models.Model):
    """Associação: o produto conhece a sua categoria (ForeignKey)."""

    nome = models.CharField("Nome", max_length=100)
    # TODO 2: associação: o produto conhece a sua categoria. Crie o campo
    #   categoria = models.ForeignKey(Categoria, on_delete=models.PROTECT,
    #       related_name="produtos", verbose_name="Categoria")
    # TODO 3: crie os campos preco (DecimalField, max_digits=8, decimal_places=2)
    #   e estoque (PositiveIntegerField, default=0)

    class Meta:
        ordering = ["nome"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    # TODO 4: o produto se apresenta como "Pão de queijo (R$ 3.50)":
    #   crie __str__(self) devolvendo f"{self.nome} (R$ {self.preco})"
