# Etapa 08 · Pagamentos

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Polimorfismo clássico e classe abstrata | Cap. 3 e 15 | 1 aula | [`Etapa07_Estoque_e_save`](../Etapa07_Estoque_e_save) |

**Ao final desta etapa:** o pedido é pago por Pix (5% de desconto), cartão (até 3x sem juros) ou boleto

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa08_Pagamentos_Polimorfismo\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa08_Pagamentos_Polimorfismo`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa08PagamentoTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/pagamentos.py` | Pix tem 5% de desconto | `test_cada_forma_calcula_do_seu_jeito` |
| TODO 2 | `loja/pagamentos.py` | Cartão: sem juros até 3x, mais 5% acima disso | `test_cada_forma_calcula_do_seu_jeito` |
| TODO 3 | `loja/pagamentos.py` | Boleto: soma a taxa fixa | `test_cada_forma_calcula_do_seu_jeito` |
| TODO 4 | `loja/pagamentos.py` | A fábrica: do código gravado no banco ao objeto certo | `test_pagamento_grava_o_valor_e_fecha_o_pedido` |
| TODO 5 | `loja/models.py` | Regras do formulário | `test_pix_nao_parcela` |
| TODO 6 | `loja/models.py` | Polimorfismo no save(): o valor vem da forma de pagamento | `test_pagamento_grava_o_valor_e_fecha_o_pedido`, `test_paga_pelo_formulario` |

Terminados os TODO do `models.py`, crie a tabela no banco (sem isso os testes dão *no such table*):

```powershell
python manage.py makemigrations
python manage.py migrate
```

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.

(taxa de R$ 3,50), e cada forma calcula o valor do seu jeito.

## Passo 1 · As classes de pagamento (Python puro)

`loja/pagamentos.py`

```python
"""
Formas de pagamento: polimorfismo clássico.

Todas respondem à mesma mensagem, valor_final(valor), cada uma do seu jeito.
Quem chama (o model Pagamento) não precisa saber qual é: só pede o valor.
"""
from abc import ABC, abstractmethod
from decimal import Decimal

CENTAVO = Decimal("0.01")


class FormaPagamento(ABC):
    """Classe abstrata: o contrato que toda forma de pagamento cumpre."""

    nome = "Forma de pagamento"

    @abstractmethod
    def valor_final(self, valor):
        """Recebe o total do pedido e devolve quanto o cliente paga."""

    def descricao(self, valor):
        return f"{self.nome}: R$ {self.valor_final(valor)}"


class Pix(FormaPagamento):
    nome = "Pix"

    def valor_final(self, valor):
        return (valor * Decimal("0.95")).quantize(CENTAVO)  # 5% de desconto


class Cartao(FormaPagamento):
    nome = "Cartão de crédito"

    def __init__(self, parcelas=1):
        self.parcelas = parcelas

    def valor_final(self, valor):
        if self.parcelas <= 3:
            return valor.quantize(CENTAVO)  # até 3x sem juros
        return (valor * Decimal("1.05")).quantize(CENTAVO)  # acima de 3x: +5%

    def descricao(self, valor):  # sobrescreve para mostrar as parcelas
        total = self.valor_final(valor)
        parcela = (total / self.parcelas).quantize(CENTAVO)
        return f"{self.nome}: {self.parcelas}x de R$ {parcela} (total R$ {total})"


class Boleto(FormaPagamento):
    nome = "Boleto"
    TAXA = Decimal("3.50")

    def valor_final(self, valor):
        return (valor + self.TAXA).quantize(CENTAVO)  # taxa fixa do banco


def criar_forma(codigo, parcelas=1):
    """Fábrica: transforma o código gravado no banco no objeto certo."""
    if codigo == "PIX":
        return Pix()
    if codigo == "CARTAO":
        return Cartao(parcelas)
    if codigo == "BOLETO":
        return Boleto()
    raise ValueError(f"Forma de pagamento desconhecida: {codigo}")
```

`FormaPagamento` é **abstrata** (`ABC` + `@abstractmethod`): não dá para criar uma "forma de pagamento"
genérica, só Pix, Cartão ou Boleto. Todas respondem a `valor_final()`.

## Passo 2 · O model usa o polimorfismo

`loja/models.py`

```python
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
```

`self.forma_pagamento().valor_final(...)`: o model **não tem nenhum `if`** sobre a forma. Quem decide o
cálculo é o objeto. Uma forma nova (por exemplo, `ValeRefeicao`) entra sem mexer no `save()`.

## Passo 3 · A tela

`loja/views.py`

```python
class PagamentoNovo(CreateView):
    model = Pagamento
    fields = ["forma", "parcelas"]

    def dispatch(self, request, *args, **kwargs):
        self.pedido = get_object_or_404(Pedido, pk=kwargs["pk"])
        if Pagamento.objects.filter(pedido=self.pedido).exists():
            return redirect("pedido_detalhe", pk=self.pedido.pk)  # já foi pago
        return super().dispatch(request, *args, **kwargs)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.instance.pedido = self.pedido  # o pagamento já nasce preso ao pedido
        return form

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["pedido"] = self.pedido
        return contexto

    def get_success_url(self):
        return reverse("pedido_detalhe", kwargs={"pk": self.pedido.pk})
```

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 26 tests ... OK**.

## No seu projeto

- [ ] Uma classe abstrata com `@abstractmethod` e pelo menos três filhas, num caso real do tema
  (formas de pagamento, tipos de frete, categorias de ingresso...).
- [ ] O código que usa as filhas sem `if` sobre o tipo.
