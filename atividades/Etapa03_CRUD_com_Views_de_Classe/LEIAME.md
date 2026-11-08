# Etapa 03 · CRUD com views de classe

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Herança (das views do Django) | Cap. 12 e 13 | 2 aulas | [`Etapa02_Categoria_e_Produto`](../Etapa02_Categoria_e_Produto) |

**Ao final desta etapa:** categorias e produtos têm telas de listar, ver, criar, editar e excluir.

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa03_CRUD_com_Views_de_Classe\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa03_CRUD_com_Views_de_Classe`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa03CrudTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/views.py` | Busca: sobrescreva get_queryset(self) | `test_busca_por_nome` |
| TODO 2 | `loja/views.py` | Diga ao CreateView qual formulário usar (form_class = ProdutoForm) | `test_listas_abrem`, `test_cria_produto_pelo_formulario` |
| TODO 3 | `loja/views.py` | O mesmo do TODO 2, agora no UpdateView (editar) | editar um produto no navegador |
| TODO 4 | `loja/forms.py` | Validação de um campo só | `test_preco_zero_e_recusado` |

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


## Passo 1 · Cinco classes, um CRUD

As views genéricas do Django (`ListView`, `CreateView`...) já sabem buscar, validar, salvar e redirecionar.
Você **herda** delas e configura só o que muda.

`loja/views.py`

```python
class CategoriaLista(ListView):
    model = Categoria


class CategoriaNova(CreateView):
    model = Categoria
    fields = ["nome", "descricao"]
    success_url = reverse_lazy("categoria_lista")


class CategoriaEditar(UpdateView):
    model = Categoria
    fields = ["nome", "descricao"]
    success_url = reverse_lazy("categoria_lista")


class CategoriaExcluir(DeleteView):
    model = Categoria
    success_url = reverse_lazy("categoria_lista")

    def form_valid(self, form):
        # on_delete=PROTECT: o banco recusa apagar categoria que tem produto
        try:
            return super().form_valid(form)
        except ProtectedError:
            return self.render_to_response(self.get_context_data(
                erro="Esta categoria ainda tem produtos. Mude os produtos de categoria antes."
            ))
```

O `form_valid` do `CategoriaExcluir` é **sobrescrita** (polimorfismo): fazemos o mesmo que a mãe
(`super()`), mas tratamos o erro do `PROTECT`.

## Passo 2 · Um formulário com validação

`loja/forms.py`

```python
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
```

`clean_preco` é chamado sozinho pelo Django quando o formulário é validado.

## Passo 3 · Produto: busca com `get_queryset`

`loja/views.py`

```python
class ProdutoLista(ListView):
    model = Produto

    def get_queryset(self):
        # polimorfismo: sobrescrevemos só o pedaço que muda (a busca)
        produtos = super().get_queryset().select_related("categoria")
        busca = self.request.GET.get("q")
        if busca:
            produtos = produtos.filter(nome__icontains=busca)
        return produtos
```

## Passo 4 · URLs

`loja/urls.py`

```python
from django.urls import path

from . import views

urlpatterns = [
    path("", views.HomeView.as_view(), name="home"),
    # categoria
    path("categorias/", views.CategoriaLista.as_view(), name="categoria_lista"),
    path("categorias/nova/", views.CategoriaNova.as_view(), name="categoria_novo"),
    path("categorias/<int:pk>/editar/", views.CategoriaEditar.as_view(), name="categoria_editar"),
    path("categorias/<int:pk>/excluir/", views.CategoriaExcluir.as_view(), name="categoria_excluir"),
    # produto
    path("produtos/", views.ProdutoLista.as_view(), name="produto_lista"),
    path("produtos/novo/", views.ProdutoNovo.as_view(), name="produto_novo"),
    path("produtos/<int:pk>/", views.ProdutoDetalhe.as_view(), name="produto_detalhe"),
    path("produtos/<int:pk>/editar/", views.ProdutoEditar.as_view(), name="produto_editar"),
    path("produtos/<int:pk>/excluir/", views.ProdutoExcluir.as_view(), name="produto_excluir"),
]
```

## Passo 5 · Templates

As views genéricas procuram nomes padronizados em `loja/templates/loja/`:
`<model>_list.html`, `<model>_detail.html`, `<model>_form.html` (criar **e** editar) e
`<model>_confirm_delete.html`.

`loja/templates/loja/produto_list.html`

```django
{% extends "base.html" %}
{% block conteudo %}
<h1>Produtos</h1>
<form class="d-flex gap-2 mb-3" method="get">
    <input class="form-control" name="q" value="{{ request.GET.q }}" placeholder="Buscar pelo nome">
    <button class="btn btn-outline-secondary">Buscar</button>
    <a class="btn btn-primary text-nowrap" href="{% url 'produto_novo' %}">Novo produto</a>
</form>
<table class="table">
    <tr><th>Nome</th><th>Categoria</th><th>Preço</th><th>Estoque</th><th></th></tr>
    {% for produto in object_list %}
    <tr>
        <td><a href="{% url 'produto_detalhe' produto.pk %}">{{ produto.nome }}</a></td>
        <td>{{ produto.categoria }}</td>
        <td>R$ {{ produto.preco }}</td>
        <td>{{ produto.estoque }}</td>
        <td>
            <a href="{% url 'produto_editar' produto.pk %}">editar</a> ·
            <a href="{% url 'produto_excluir' produto.pk %}">excluir</a>
        </td>
    </tr>
    {% empty %}
    <tr><td colspan="5">Nenhum produto encontrado.</td></tr>
    {% endfor %}
</table>
{% endblock %}
```

`loja/templates/loja/produto_form.html`

```django
{% extends "base.html" %}
{% load crispy_forms_tags %}
{% block conteudo %}
<h1>{% if object %}Editar{% else %}Novo{% endif %} produto</h1>
<form method="post">
    {% csrf_token %}
    {{ form|crispy }}
    <button type="submit" class="btn btn-primary">Salvar</button>
    <a href="{% url 'produto_lista' %}" class="btn btn-link">Voltar</a>
</form>
{% endblock %}
```

O `{% csrf_token %}` é obrigatório em todo formulário `POST`; sem ele, o Django responde **403**.
Os demais templates já vêm prontos no `molde` da Etapa 4.

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 8 tests ... OK**.

## No seu projeto

- [ ] CRUD completo (lista, criar, editar, excluir) das duas entidades da Etapa 2, com views de classe.
- [ ] Pelo menos uma validação `clean_<campo>` com mensagem em português.
- [ ] Um método sobrescrito (`get_queryset` ou `form_valid`) usando `super()`.
