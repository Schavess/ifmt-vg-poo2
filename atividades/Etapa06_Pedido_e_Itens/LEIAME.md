# Etapa 06 · Pedido e itens

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Composição | Cap. 6 e 14 | 2 aulas | [`Etapa05_Classe_Base_e_Fornecedor`](../Etapa05_Classe_Base_e_Fornecedor) |

**Ao final desta etapa:** um pedido é criado junto com os seus itens, numa tela só.

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa06_Pedido_e_Itens\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa06_Pedido_e_Itens`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa06ComposicaoTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/models.py` | O total do pedido é a soma dos subtotais dos itens | `test_total_soma_os_itens` |
| TODO 2 | `loja/models.py` | Composição: o pedido é DONO dos itens | `test_apagar_pedido_apaga_os_itens` |
| TODO 3 | `loja/models.py` | Congele o preço | `test_preco_fica_congelado_no_item` |
| TODO 4 | `loja/models.py` | Subtotal = preço unitário vezes quantidade | `test_total_soma_os_itens` |
| TODO 5 | `loja/views.py` | Salve o todo e depois as partes | `test_cria_pedido_com_itens_pelo_formulario` |

Terminados os TODO do `models.py`, crie a tabela no banco (sem isso os testes dão *no such table*):

```powershell
python manage.py makemigrations
python manage.py migrate
```

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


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

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 18 tests ... OK**.

## No seu projeto

- [ ] Uma composição de verdade (o todo cria e apaga as partes), com `CASCADE` justificado.
- [ ] Um método no "todo" que pergunta algo às partes (como `total()`).
- [ ] Uma tela que cria o todo com as partes (formset).
