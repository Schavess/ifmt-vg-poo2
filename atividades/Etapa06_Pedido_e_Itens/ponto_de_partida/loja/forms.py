from django import forms

from .models import Produto


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ["nome", "categoria", "preco", "estoque"]

    def clean_preco(self):
        # clean_<campo>: validação de um campo só
        preco = self.cleaned_data["preco"]
        if preco <= 0:
            raise forms.ValidationError("O preço precisa ser maior que zero.")
        return preco
