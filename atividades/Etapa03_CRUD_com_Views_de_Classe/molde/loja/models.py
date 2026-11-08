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
