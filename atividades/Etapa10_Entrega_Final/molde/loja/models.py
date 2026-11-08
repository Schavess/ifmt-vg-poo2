from datetime import date
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.db import models
from django.db import transaction

from .pagamentos import criar_forma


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


class Pedido(models.Model):
    """Composição: o pedido é dono dos seus itens."""

    ABERTO = "ABERTO"
    PAGO = "PAGO"
    STATUS = [(ABERTO, "Aberto"), (PAGO, "Pago")]

    cliente = models.ForeignKey(
        Cliente, on_delete=models.PROTECT, related_name="pedidos", verbose_name="Cliente"
    )
    vendedor = models.ForeignKey(
        Funcionario, on_delete=models.SET_NULL, null=True, blank=True,
        related_name="vendas", verbose_name="Vendedor",
    )
    criado_em = models.DateTimeField("Criado em", auto_now_add=True)
    status = models.CharField("Situação", max_length=10, choices=STATUS, default=ABERTO)

    class Meta:
        ordering = ["-criado_em"]
        verbose_name = "pedido"
        verbose_name_plural = "pedidos"

    def __str__(self):
        return f"Pedido #{self.pk} - {self.cliente.nome}"

    def total(self):
        return sum((item.subtotal() for item in self.itens.all()), Decimal("0.00"))


class ItemPedido(models.Model):
    pedido = models.ForeignKey(
        Pedido, on_delete=models.CASCADE,  # apagou o pedido, os itens vão junto
        related_name="itens",
    )
    produto = models.ForeignKey(Produto, on_delete=models.PROTECT, verbose_name="Produto")
    quantidade = models.PositiveIntegerField("Quantidade", default=1)
    preco_unitario = models.DecimalField(
        "Preço unitário", max_digits=8, decimal_places=2, null=True, blank=True
    )

    class Meta:
        verbose_name = "item do pedido"
        verbose_name_plural = "itens do pedido"

    def __str__(self):
        return f"{self.quantidade}x {self.produto.nome}"

    def save(self, *args, **kwargs):
        # o preço fica "congelado" no item: se o produto mudar de preço depois,
        # o pedido antigo continua com o valor da época
        if self.preco_unitario is None:
            self.preco_unitario = self.produto.preco
        super().save(*args, **kwargs)

    def subtotal(self):
        return self.preco_unitario * self.quantidade


class MovimentacaoEstoque(models.Model):
    """Polimorfismo no save(): gravar uma movimentação também atualiza o estoque."""

    ENTRADA = "E"
    SAIDA = "S"
    TIPOS = [(ENTRADA, "Entrada"), (SAIDA, "Saída")]

    produto = models.ForeignKey(
        Produto, on_delete=models.PROTECT, related_name="movimentacoes", verbose_name="Produto"
    )
    tipo = models.CharField("Tipo", max_length=1, choices=TIPOS)
    quantidade = models.PositiveIntegerField("Quantidade")
    data = models.DateTimeField("Data", auto_now_add=True)
    observacao = models.CharField("Observação", max_length=120, blank=True)

    class Meta:
        ordering = ["-data"]
        verbose_name = "movimentação de estoque"
        verbose_name_plural = "movimentações de estoque"

    def __str__(self):
        return f"{self.get_tipo_display()} de {self.quantidade} - {self.produto.nome}"

    def clean(self):
        # roda na validação do formulário: o erro aparece na tela
        if self.quantidade == 0:
            raise ValidationError("A quantidade precisa ser maior que zero.")
        if self.tipo == self.SAIDA and self.produto_id:
            if self.quantidade > self.produto.estoque:
                raise ValidationError(
                    f"Estoque insuficiente: há {self.produto.estoque} unidade(s) de {self.produto.nome}."
                )

    def save(self, *args, **kwargs):
        if self.pk:
            raise ValidationError("Movimentação não se edita: registre outra para corrigir.")
        with transaction.atomic():  # ou grava as duas coisas, ou nenhuma
            produto = Produto.objects.get(pk=self.produto_id)
            if self.tipo == self.SAIDA:
                if self.quantidade > produto.estoque:
                    raise ValidationError("Estoque insuficiente.")
                produto.estoque -= self.quantidade
            else:
                produto.estoque += self.quantidade
            produto.save(update_fields=["estoque"])
            super().save(*args, **kwargs)  # e só então grava a movimentação


class Pagamento(models.Model):
    """Polimorfismo clássico: cada forma de pagamento calcula o valor do seu jeito
    (as classes estão em pagamentos.py)."""

    PIX = "PIX"
    CARTAO = "CARTAO"
    BOLETO = "BOLETO"
    FORMAS = [(PIX, "Pix"), (CARTAO, "Cartão de crédito"), (BOLETO, "Boleto")]

    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name="pagamento")
    forma = models.CharField("Forma de pagamento", max_length=10, choices=FORMAS)
    parcelas = models.PositiveIntegerField("Parcelas", default=1)
    valor = models.DecimalField("Valor cobrado", max_digits=10, decimal_places=2, editable=False)
    pago_em = models.DateTimeField("Pago em", auto_now_add=True)

    class Meta:
        verbose_name = "pagamento"
        verbose_name_plural = "pagamentos"

    def __str__(self):
        return f"{self.get_forma_display()} - R$ {self.valor}"

    def forma_pagamento(self):
        return criar_forma(self.forma, self.parcelas)

    def clean(self):
        if not 1 <= self.parcelas <= 12:
            raise ValidationError("As parcelas vão de 1 a 12.")
        if self.forma != self.CARTAO and self.parcelas != 1:
            raise ValidationError("Só o cartão aceita parcelamento.")

    def save(self, *args, **kwargs):
        self.valor = self.forma_pagamento().valor_final(self.pedido.total())
        super().save(*args, **kwargs)
        self.pedido.status = Pedido.PAGO
        self.pedido.save(update_fields=["status"])


class AgendamentoEntrega(models.Model):
    """Encapsulamento: as regras da data ficam no clean(), e o que é calculado
    vira @property (lê como atributo, mas ninguém consegue atribuir)."""

    MANHA = "M"
    TARDE = "T"
    TURNOS = [(MANHA, "Manhã"), (TARDE, "Tarde")]

    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name="entrega")
    data = models.DateField("Data da entrega")
    turno = models.CharField("Turno", max_length=1, choices=TURNOS, default=MANHA)
    endereco = models.CharField("Endereço", max_length=200)
    entregue_em = models.DateField("Entregue em", null=True, blank=True)

    class Meta:
        ordering = ["data"]
        verbose_name = "agendamento de entrega"
        verbose_name_plural = "agendamentos de entrega"

    def __str__(self):
        return f"Entrega do pedido #{self.pedido_id} em {self.data:%d/%m/%Y}"

    def clean(self):
        if self.data and self.entregue_em is None:
            if self.data < date.today():
                raise ValidationError("A entrega não pode ser marcada no passado.")
            if self.data.weekday() == 6:  # 6 = domingo
                raise ValidationError("Não entregamos aos domingos.")

    @property
    def atrasado(self):
        return self.entregue_em is None and self.data < date.today()

    @property
    def dias_para_entrega(self):
        return (self.data - date.today()).days
