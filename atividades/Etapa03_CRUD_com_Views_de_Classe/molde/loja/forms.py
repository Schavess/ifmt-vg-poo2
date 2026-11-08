from django import forms

from .models import Produto


class ProdutoForm(forms.ModelForm):
    class Meta:
        model = Produto
        fields = ["nome", "categoria", "preco", "estoque"]

    # TODO 4: validação de um campo só: crie clean_preco(self). Leia self.cleaned_data["preco"];
    #   se for <= 0, raise forms.ValidationError("O preço precisa ser maior que zero.");
    #   no fim, devolva o preço
