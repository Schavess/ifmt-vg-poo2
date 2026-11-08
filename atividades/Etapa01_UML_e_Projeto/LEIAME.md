# Etapa 01 · Do enunciado ao UML e ao projeto

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Abstração | Cap. 1, 8 e 17 | 2 aulas | nenhuma: é o começo |


**Ao final desta etapa:** o diagrama de classes das 10 entidades está pronto e o projeto Django abre no navegador.

## Mão na massa: complete o molde

A pasta `molde` é o projeto como sai dos comandos `django-admin startproject setup .` e
`python manage.py startapp loja` (Passo 3, mais abaixo), com **lacunas marcadas `# TODO`**.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa01_UML_e_Projeto\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa01_UML_e_Projeto`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa01ProjetoTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `setup/settings.py` | Registre o nosso app | `python manage.py check` sem erro |
| TODO 2 | `setup/settings.py` | Deixe o Django em português e no fuso de Cuiabá | a tela de erro do Django em português |
| TODO 3 | `setup/settings.py` | Diga onde ficam os templates do projeto | - |
| TODO 4 | `loja/views.py` | Crie a view da página inicial | - |
| TODO 5 | `loja/urls.py` | Ligue o endereço vazio "" à HomeView, com o nome "home" | - |
| TODO 6 | `setup/urls.py` | Inclua as rotas do app | `test_pagina_inicial_abre` |

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


## O enunciado

> A **Loja do Campus** vende lanches e material de papelaria. Cada **produto** pertence a uma **categoria**,
> tem preço e quantidade em estoque. A loja atende **clientes** e tem **funcionários**; clientes e
> funcionários são **pessoas** com nome, e-mail e telefone. Os produtos chegam de **fornecedores**.
> Um **pedido** de um cliente tem vários **itens**, cada um com produto e quantidade, e pode ser
> registrado por um funcionário (o vendedor). Toda entrada ou saída de produto vira uma
> **movimentação de estoque**. O pedido é pago por **Pix, cartão ou boleto**, e cada forma calcula o
> valor de um jeito. Depois de pago, o pedido pode ter a **entrega agendada**.

## Passo 1 · Nomes e verbos

Sublinhe os **substantivos**: os que têm dados próprios viram classes (models). Os **verbos** viram métodos.

| Classe | Por quê | Conceito que vai mostrar |
|---|---|---|
| `Categoria` | agrupa produtos | abstração |
| `Produto` | tem nome, preço, estoque e categoria | associação (`ForeignKey`) |
| `Pessoa` | o que cliente e funcionário têm em comum | herança (classe abstrata) |
| `Cliente`, `Funcionario` | tipos de pessoa | herança e polimorfismo (`__str__`) |
| `Fornecedor` | empresa, não pessoa | herança de views (classe base) |
| `Pedido`, `ItemPedido` | o pedido é dono dos itens | composição |
| `MovimentacaoEstoque` | gravar muda o estoque | polimorfismo no `save()` |
| `Pagamento` | Pix, cartão e boleto calculam diferente | polimorfismo clássico |
| `AgendamentoEntrega` | regras de data | encapsulamento (`clean`, `@property`) |

São **10 models** concretos. `Pessoa` não conta: ela não vira tabela.

## Passo 2 · O diagrama de classes

```mermaid
classDiagram
direction TB
class Pessoa {
  <<abstract>>
  +nome
  +email
  +telefone
}
class Cliente {
  +cpf
}
class Funcionario {
  +cargo
}
class Fornecedor {
  +razao_social
  +cnpj
  +contato
}
class Categoria {
  +nome
  +descricao
}
class Produto {
  +nome
  +preco
  +estoque
}
class Pedido {
  +criado_em
  +status
  +total()
}
class ItemPedido {
  +quantidade
  +preco_unitario
  +subtotal()
}
class MovimentacaoEstoque {
  +tipo
  +quantidade
  +save()
}
class Pagamento {
  +forma
  +parcelas
  +valor
  +save()
}
class AgendamentoEntrega {
  +data
  +turno
  +endereco
  +atrasado
}
Pessoa <|-- Cliente
Pessoa <|-- Funcionario
Cliente "1" <-- "*" Pedido
Funcionario "0..1" <-- "*" Pedido : vendedor
Pedido "1" *-- "1..*" ItemPedido
Pedido "1" *-- "0..1" Pagamento
Pedido "1" *-- "0..1" AgendamentoEntrega
ItemPedido "*" --> "1" Produto
MovimentacaoEstoque "*" --> "1" Produto
Produto "*" --> "1" Categoria
```

O VS Code mostra o diagrama com a extensão **Markdown Preview Mermaid Support** (recomendada no repositório).
O losango cheio (`*--`) é composição; a seta (`-->`) é associação; o triângulo (`<|--`) é herança.

## Passo 3 · Criar o projeto

Num terminal do VS Code (**Terminal > New Terminal**), dentro de uma pasta nova `loja_do_campus`:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install "Django>=5.2,<6.2" crispy-bootstrap5
django-admin startproject setup .
python manage.py startapp loja
```

> Se o PowerShell recusar o `Activate.ps1`, rode uma vez:
> `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` (não precisa de administrador).

## Passo 4 · Configurar o `settings.py`

Em `setup/settings.py`, acrescente os apps, a pasta de templates, a língua e o fuso:

```python
INSTALLED_APPS = [
    # ... os do Django ficam como estão ...
    "crispy_forms",
    "crispy_bootstrap5",
    "loja",
]

TEMPLATES = [{ ..., "DIRS": [BASE_DIR / "templates"], ... }]

LANGUAGE_CODE = "pt-br"
TIME_ZONE = "America/Cuiaba"

CRISPY_ALLOWED_TEMPLATE_PACKS = "bootstrap5"
CRISPY_TEMPLATE_PACK = "bootstrap5"
```

## Passo 5 · A primeira página

`loja/views.py`

```python
from django.views.generic import TemplateView


# ---------------------------------------------------------------- início
class HomeView(TemplateView):
    template_name = "home.html"
```

`loja/urls.py`

```python
from django.urls import path

from . import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
]
```

`setup/urls.py`

```python
from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("", include("loja.urls")),
]
```

Crie a pasta `templates` na raiz do projeto, ao lado do `manage.py`. O `base.html` é o molde de todas as
páginas: cada página **herda** dele com `{% extends %}`.

`templates/base.html`

```django
<!DOCTYPE html>
<html lang="pt-br">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{% block titulo %}Loja do Campus{% endblock %}</title>
    {# Bootstrap pela internet. Sem internet a página funciona, só fica sem o visual. #}
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body>
<nav class="navbar navbar-expand navbar-dark bg-dark mb-4">
    <div class="container">
        <a class="navbar-brand" href="{% url 'home' %}">Loja do Campus</a>
        <ul class="navbar-nav flex-wrap">
            <li class="nav-item"><a class="nav-link" href="/admin/">Admin</a></li>
        </ul>
    </div>
</nav>
<main class="container">
    {% block conteudo %}{% endblock %}
</main>
</body>
</html>
```

`templates/home.html`

```django
{% extends "base.html" %}
{% block conteudo %}
<h1>Loja do Campus</h1>
<p class="lead">Projeto de exemplo de POO II: um CRUD com 10 models, construído etapa por etapa.</p>
<p>Use o menu acima para navegar. Cada etapa acrescenta uma parte nova.</p>
{% endblock %}
```

## Passo 6 · Rodar

```powershell
python manage.py migrate
python manage.py runserver
```

Abra http://127.0.0.1:8000/ : aparece **Loja do Campus**.

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 1 tests ... OK**.

## No seu projeto (o que vale nota)

- [ ] O enunciado do tema do grupo, em um parágrafo.
- [ ] A tabela de nomes e verbos e o **diagrama de classes das 10 entidades**, mostrando onde vão aparecer
  herança, associação e composição.
- [ ] O projeto criado, com a página inicial abrindo.
