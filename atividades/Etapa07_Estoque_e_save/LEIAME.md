# Etapa 07 · Estoque e o save() sobrescrito

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Polimorfismo e regra de negócio | Cap. 15 | 1 aula | [`Etapa06_Pedido_e_Itens`](../Etapa06_Pedido_e_Itens) |

**Ao final desta etapa:** o estoque só muda por movimentação, e uma saída maior que o estoque é recusada.

## Antes de começar

Continue **no seu projeto** da etapa anterior. Se você se perdeu ou faltou, copie a pasta
[`ponto_de_partida`](ponto_de_partida): é a loja exatamente como termina a etapa anterior.

```powershell
cd ponto_de_partida
python manage.py migrate
python manage.py runserver
```

## Passo 1 · O model

`loja/models.py`

```python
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
            super().save(*args, **kwargs)
```

- `clean()` roda na validação do formulário: o erro aparece **na tela**.
- `save()` sobrescrito: gravar uma movimentação **também** atualiza o produto. A regra vale para a tela,
  o admin e qualquer código que crie uma movimentação.
- `transaction.atomic()`: ou grava as duas coisas, ou nenhuma.

## Passo 2 · O estoque sai do formulário de produto

`loja/forms.py`

```python
from django import forms
from django.forms import inlineformset_factory

from .models import Produto
from .models import ItemPedido, Pedido


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        # a partir da Etapa 7, o estoque só muda por movimentação
        fields = ["nome", "categoria", "preco"]

    def clean_preco(self):
        # clean_<campo>: validação de um campo só
        preco = self.cleaned_data["preco"]
        if preco <= 0:
            raise forms.ValidationError("O preço precisa ser maior que zero.")
        return preco


# Formset: vários formulários de ItemPedido presos a um Pedido (composição)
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

## Passo 3 · Views e telas

`loja/views.py`

```python
class MovimentacaoLista(ListView):
    model = MovimentacaoEstoque

    def get_queryset(self):
        return super().get_queryset().select_related("produto")


class MovimentacaoNova(CreateView):
    model = MovimentacaoEstoque
    fields = ["produto", "tipo", "quantidade", "observacao"]
    success_url = reverse_lazy("movimentacao_lista")
```

## Confira

Se você está construindo a loja junto, copie o arquivo [`tests.py`](tests.py) desta pasta para
`loja/tests.py` do seu projeto e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 22 tests ... OK**.

## No seu projeto

- [ ] Um `save()` sobrescrito que aplica uma regra do tema, chamando `super().save()`.
- [ ] Um `clean()` cuja mensagem aparece no formulário.
- [ ] Um teste provando que a regra recusa o caso errado.
