# Etapa 10 · Entrega final

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Integração | Cap. 16 e 18 | 2 aulas | [`Etapa09_Entrega_e_Encapsulamento`](../Etapa09_Entrega_e_Encapsulamento) |

**Ao final desta etapa:** o projeto está pronto para entregar e apresentar.

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa10_Entrega_Final\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa10_Entrega_Final`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa10EntregaFinalTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/views.py` | O painel da página inicial | os números aparecem na página inicial |
| TODO 2 | `loja/management/commands/popular_loja.py` | Se ainda não há pedido, crie um de exemplo | `test_comando_popular_loja` |
| TODO 3 | `setup/settings.py` | Para publicar: a chave e o DEBUG vêm de variáveis de ambiente | no PowerShell, `$env:DJANGO_DEBUG = "0"`, e o site roda sem a tela amarela de erro |

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


## Passo 1 · Dados de exemplo com um comando

`loja/management/commands/popular_loja.py`

```python
"""
Comando para encher o banco com dados de exemplo:

    python manage.py popular_loja

Um comando do Django também é uma classe que herda de BaseCommand
e sobrescreve handle(): herança e polimorfismo de novo.
"""
from datetime import date, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand

from loja.models import (
    AgendamentoEntrega, Categoria, Cliente, Fornecedor, Funcionario,
    ItemPedido, MovimentacaoEstoque, Pagamento, Pedido, Produto,
)


class Command(BaseCommand):
    help = "Cria dados de exemplo para a Loja do Campus (pode rodar mais de uma vez)."

    def handle(self, *args, **options):
        lanches, _ = Categoria.objects.get_or_create(nome="Lanches")
        papelaria, _ = Categoria.objects.get_or_create(nome="Papelaria")

        produtos = []
        for nome, categoria, preco in [
            ("Pão de queijo", lanches, "3.50"),
            ("Suco de caju", lanches, "5.00"),
            ("Caderno 10 matérias", papelaria, "24.90"),
            ("Caneta azul", papelaria, "2.50"),
        ]:
            produto, criado = Produto.objects.get_or_create(
                nome=nome, defaults={"categoria": categoria, "preco": Decimal(preco)}
            )
            if criado:
                MovimentacaoEstoque.objects.create(
                    produto=produto, tipo=MovimentacaoEstoque.ENTRADA, quantidade=50,
                    observacao="estoque inicial",
                )
            produtos.append(produto)

        ana, _ = Cliente.objects.get_or_create(cpf="111.111.111-11", defaults={"nome": "Ana Souza"})
        Cliente.objects.get_or_create(cpf="222.222.222-22", defaults={"nome": "Bruno Lima"})
        vendedor, _ = Funcionario.objects.get_or_create(nome="Carla Dias", defaults={"cargo": "Atendente"})
        Fornecedor.objects.get_or_create(
            cnpj="12.345.678/0001-90", defaults={"razao_social": "Distribuidora Pantanal Ltda."}
        )

        if not Pedido.objects.exists():
            pedido = Pedido.objects.create(cliente=ana, vendedor=vendedor)
            ItemPedido.objects.create(pedido=pedido, produto=produtos[0], quantidade=4)
            ItemPedido.objects.create(pedido=pedido, produto=produtos[2], quantidade=1)
            Pagamento.objects.create(pedido=pedido, forma=Pagamento.PIX)
            proximo_dia_util = date.today() + timedelta(days=1)
            if proximo_dia_util.weekday() == 6:
                proximo_dia_util += timedelta(days=1)
            AgendamentoEntrega.objects.create(
                pedido=pedido, data=proximo_dia_util, endereco="IFMT Campus Várzea Grande"
            )

        self.stdout.write(self.style.SUCCESS("Loja populada: abra http://127.0.0.1:8000/"))
```

```powershell
python manage.py popular_loja
```

Um comando do Django também é uma classe: herda de `BaseCommand` e sobrescreve `handle()`.

## Passo 2 · O painel da página inicial

`loja/views.py`

```python
class HomeView(TemplateView):
    template_name = "home.html"

    def get_context_data(self, **kwargs):
        # sobrescrever + super(): aproveita o que a mãe faz e acrescenta
        contexto = super().get_context_data(**kwargs)
        contexto["numeros"] = [
            ("Produtos", Produto.objects.count()),
            ("Clientes", Cliente.objects.count()),
            ("Pedidos", Pedido.objects.count()),
            ("Entregas pendentes", AgendamentoEntrega.objects.filter(entregue_em__isnull=True).count()),
        ]
        return contexto
```

## Passo 3 · Segredos fora do código

Em `setup/settings.py`:

```python
SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "django-insecure-...")
DEBUG = os.environ.get("DJANGO_DEBUG", "1") == "1"
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
```

Com o `DEBUG` desligado, o Django só atende os endereços de `ALLOWED_HOSTS`: com a lista vazia, o
`runserver` nem sobe. Para testar no PowerShell:

```powershell
$env:DJANGO_DEBUG = "0"
python manage.py runserver
```

Abra um endereço que não existe (http://127.0.0.1:8000/nada/): aparece só "Not Found", sem a tela
amarela com os detalhes do código. Para voltar ao normal: `Remove-Item Env:DJANGO_DEBUG`.

A chave de verdade de um servidor nunca vai para o GitHub.

## Passo 4 · Os testes cobrem o sistema inteiro

O `tests.py` final testa as 10 etapas. Rode-o antes de entregar.

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 32 tests ... OK**.

## Checklist de entrega (no seu projeto)

| Item | Onde fica |
|---|---|
| Diagrama de classes final das 10 entidades | `docs/diagrama.md` (Mermaid) |
| 10 models com `__str__`, migrations e admin | `models.py`, `migrations/`, `admin.py` |
| Herança de model (classe abstrata) | Etapa 4 |
| Classe base de views usada por 3+ CRUDs | Etapa 5 |
| Composição com formset | Etapa 6 |
| `save()` ou `clean()` com regra do tema | Etapas 7 e 9 |
| Polimorfismo com classe abstrata | Etapa 8 |
| Testes passando (`python manage.py test`) | `tests.py` |
| `README.md` do projeto: como instalar, rodar e popular | raiz do projeto |
| Apresentação de 5 minutos: mostrar **onde** está cada conceito de OO | na aula |
