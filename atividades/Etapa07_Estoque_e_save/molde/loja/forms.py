from django import forms
from django.forms import inlineformset_factory

from .models import Produto
from .models import ItemPedido, Pedido


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        # TODO 4: a partir de agora o estoque só muda por movimentação: tire "estoque" da lista
        fields = ["nome", "categoria", "preco", "estoque"]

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
