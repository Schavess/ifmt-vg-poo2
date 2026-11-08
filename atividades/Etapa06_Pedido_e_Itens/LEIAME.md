# Etapa 06 · Pedido e itens

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Composição | Cap. 6 e 14 | 2 aulas | [`Etapa05_Classe_Base_e_Fornecedor`](../Etapa05_Classe_Base_e_Fornecedor) |

**Ao final desta etapa:** um pedido é criado junto com os seus itens, numa tela só.

## Antes de começar

Continue **no seu projeto** da etapa anterior. Se você se perdeu ou faltou, copie a pasta
[`ponto_de_partida`](ponto_de_partida): é a loja exatamente como termina a etapa anterior.

```powershell
cd ponto_de_partida
python manage.py migrate
python manage.py runserver
```

## Passo 1 · Os models

`loja/models.py`

```python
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
```

- `on_delete=models.CASCADE` no item: **apagou o pedido, os itens vão junto**. É isso que torna a
  relação uma **composição**: a parte não vive sem o todo.
- `total()` pergunta o subtotal a cada item: o pedido **delega** o cálculo às partes.
- O `save()` do item copia o preço do produto: o pedido antigo não muda se o produto mudar de preço.

## Passo 2 · O formset

`loja/forms.py`

```python
ItemPedidoFormSet = inlineformset_factory(
    Pedido,
    ItemPedido,
    fields=["produto", "quantidade"],
    widgets={
        "produto": forms.Select(attrs={"class": "form-select"}),
        "quantidade": forms.NumberInput(attrs={"class": "form-control", "min": 1}),
    },
    extra=2,
    min_num=1,
    validate_min=True,
    can_delete=False,
)
```

## Passo 3 · A view que salva o todo e as partes

`loja/views.py`

```python
class PedidoNovo(CreateView):
    """Um formulário para o pedido + um formset para os itens, salvos juntos."""

    model = Pedido
    fields = ["cliente", "vendedor"]

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["itens"] = ItemPedidoFormSet(self.request.POST or None)
        return contexto

    def form_valid(self, form):
        itens = ItemPedidoFormSet(self.request.POST)
        if not itens.is_valid():
            return self.form_invalid(form)  # mostra o formulário de novo, com os erros
        self.object = form.save()  # primeiro o todo...
        itens.instance = self.object  # ...depois as partes, presas a ele
        itens.save()
        return redirect("pedido_detalhe", pk=self.object.pk)
```

`loja/templates/loja/pedido_form.html`

```django
{% extends "base.html" %}
{% load crispy_forms_tags %}
{% block conteudo %}
<h1>Novo pedido</h1>
<form method="post">
    {% csrf_token %}
    {{ form|crispy }}
    <h2 class="h5 mt-4">Itens</h2>
    {# o formset precisa do management_form: ele diz ao Django quantos itens vieram #}
    {{ itens.management_form }}
    {% if itens.non_form_errors %}<div class="alert alert-danger">{{ itens.non_form_errors }}</div>{% endif %}
    <table class="table">
        <tr><th>Produto</th><th>Quantidade</th></tr>
        {% for item in itens %}
        <tr>
            <td>{{ item.produto }} {{ item.produto.errors }}</td>
            <td>{{ item.quantidade }} {{ item.quantidade.errors }}</td>
        </tr>
        {% endfor %}
    </table>
    <button type="submit" class="btn btn-primary">Salvar pedido</button>
    <a href="{% url 'pedido_lista' %}" class="btn btn-link">Voltar</a>
</form>
{% endblock %}
```

O `management_form` é obrigatório: é ele que diz ao Django quantas linhas de item vieram.

## Confira

Se você está construindo a loja junto, copie o arquivo [`tests.py`](tests.py) desta pasta para
`loja/tests.py` do seu projeto e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 18 tests ... OK**.

## No seu projeto

- [ ] Uma composição de verdade (o todo cria e apaga as partes), com `CASCADE` justificado.
- [ ] Um método no "todo" que pergunta algo às partes (como `total()`).
- [ ] Uma tela que cria o todo com as partes (formset).
