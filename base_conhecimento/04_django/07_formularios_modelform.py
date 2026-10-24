"""
ModelForm: o formulário protege o model antes de gravar.

clean_preco olha um campo. clean olha o conjunto.
ValidationError volta para o template. print não impede o save.

Apostila, capítulo 13. Estação Code: tópico "forms".
No projeto:
    class ProdutoForm(forms.ModelForm):
        class Meta:
            model = Produto
            fields = ["nome", "preco", "estoque"]

Rode: python 07_formularios_modelform.py
"""


class ValidationError(Exception):
    pass


class ProdutoForm:
    def __init__(self, dados):
        self.dados = dados
        self.cleaned_data = {}

    def clean_preco(self):
        preco = self.cleaned_data["preco"]
        if preco <= 0:
            raise ValidationError("O preço deve ser positivo.")
        return preco

    def clean(self):
        # No Django: dados = super().clean()
        dados = dict(self.cleaned_data)
        if dados.get("estoque", 0) > 1000:
            raise ValidationError("Estoque acima do limite.")
        return dados

    def is_valid(self):
        self.cleaned_data = {
            "nome": self.dados["nome"].strip(),
            "preco": self.dados["preco"],
            "estoque": self.dados["estoque"],
        }
        try:
            self.cleaned_data["preco"] = self.clean_preco()
            self.cleaned_data = self.clean()
        except ValidationError as erro:
            print("formulário inválido:", erro)
            return False
        return True


valido = ProdutoForm({"nome": " Coxinha ", "preco": 6.5, "estoque": 10})
print("válido?", valido.is_valid(), valido.cleaned_data)

invalido = ProdutoForm({"nome": "Coxinha", "preco": 0, "estoque": 10})
print("preço zero aceito?", invalido.is_valid())
print("O form não cobre todo save() feito fora dele, no shell ou em outra view.")
