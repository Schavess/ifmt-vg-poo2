# Etapa 05 · Classe base da turma e Fornecedor

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Herança de views e herança múltipla | Cap. 12 | 1 aula | [`Etapa04_Heranca_Pessoa`](../Etapa04_Heranca_Pessoa) |

**Ao final desta etapa:** Cliente, Funcionário e Fornecedor usam a mesma classe base; cada view tem uma linha.

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa05_Classe_Base_e_Fornecedor\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa05_Classe_Base_e_Fornecedor`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa05ClasseBaseTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/models.py` | Crie os campos razao_social (CharField 120), cnpj (CharField 18, unique) | - |
| TODO 2 | `loja/admin.py` | Registre o Fornecedor no admin (list_display razao_social, cnpj, contato) | Fornecedor aparece no `/admin/` |
| TODO 3 | `loja/views.py` | Depois de salvar, volte para a lista do model | `test_fornecedor_usa_a_classe_base` |
| TODO 4 | `loja/views.py` | Os templates genéricos precisam saber o título e o nome das rotas | `test_listas_genericas_abrem` |
| TODO 5 | `loja/views.py` | As 4 views do fornecedor | `test_fornecedor_usa_a_classe_base` |

Terminados os TODO do `models.py`, crie a tabela no banco (sem isso os testes dão *no such table*):

```powershell
python manage.py makemigrations
python manage.py migrate
```

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


## Passo 1 · O mixin

`loja/views.py`

```python
class CrudMixin:
    """Tudo o que se repetia nos CRUDs mora aqui, uma vez só.

    Herança múltipla: ClienteLista(CrudMixin, ListView) herda do mixin E da view
    do Django. O mixin vem primeiro para os métodos dele terem prioridade.
    """

    fields = "__all__"

    def nome_modelo(self):
        return self.model._meta.model_name  # ex.: "cliente"

    def get_success_url(self):
        return reverse(f"{self.nome_modelo()}_lista")

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        nome = self.nome_modelo()
        contexto["titulo"] = self.model._meta.verbose_name_plural.capitalize()
        contexto["nome_singular"] = self.model._meta.verbose_name
        contexto["rota_lista"] = f"{nome}_lista"
        contexto["rota_novo"] = f"{nome}_novo"
        contexto["rota_editar"] = f"{nome}_editar"
        contexto["rota_excluir"] = f"{nome}_excluir"
        return contexto
```

## Passo 2 · As views genéricas da turma

`loja/views.py`

```python
class ListaGenerica(CrudMixin, ListView):
    template_name = "loja/generico_lista.html"


class CriarGenerico(CrudMixin, CreateView):
    template_name = "loja/generico_form.html"


class EditarGenerico(CrudMixin, UpdateView):
    template_name = "loja/generico_form.html"


class ExcluirGenerico(CrudMixin, DeleteView):
    template_name = "loja/generico_confirmar_exclusao.html"

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except ProtectedError:
            return self.render_to_response(self.get_context_data(
                erro="Este registro está ligado a outros (por exemplo, a pedidos) e não pode ser apagado."
            ))
```

`ListaGenerica(CrudMixin, ListView)` herda de **duas** classes (herança múltipla). A ordem importa: o
Python procura o método primeiro no `CrudMixin`, depois no `ListView`.

## Passo 3 · Cada CRUD vira uma linha por view

`loja/views.py`

```python
class ClienteLista(ListaGenerica):
    model = Cliente


class ClienteNovo(CriarGenerico):
    model = Cliente


class FornecedorLista(ListaGenerica):
    model = Fornecedor


class FornecedorNovo(CriarGenerico):
    model = Fornecedor
```

Apague os seis templates de cliente e funcionário: agora três templates genéricos servem a todos.

`loja/templates/loja/generico_lista.html`

```django
{% extends "base.html" %}
{% block conteudo %}
{# Um template para todas as listas: os nomes vêm do CrudMixin #}
<h1>{{ titulo }}</h1>
<a class="btn btn-primary mb-3" href="{% url rota_novo %}">Cadastrar {{ nome_singular }}</a>
<ul class="list-group">
    {% for objeto in object_list %}
    <li class="list-group-item d-flex justify-content-between">
        {{ objeto }}
        <span>
            <a href="{% url rota_editar objeto.pk %}">editar</a> ·
            <a href="{% url rota_excluir objeto.pk %}">excluir</a>
        </span>
    </li>
    {% empty %}
    <li class="list-group-item">Nada cadastrado ainda.</li>
    {% endfor %}
</ul>
{% endblock %}
```

## Passo 4 · O model novo

`loja/models.py`

```python
class Fornecedor(models.Model):
    """Fornecedor é empresa, não pessoa: por isso não herda de Pessoa."""

    razao_social = models.CharField("Razão social", max_length=120)
    cnpj = models.CharField("CNPJ", max_length=18, unique=True)
    contato = models.CharField("Contato", max_length=100, blank=True)

    class Meta:
        ordering = ["razao_social"]
        verbose_name = "fornecedor"
        verbose_name_plural = "fornecedores"

    def __str__(self):
        return self.razao_social
```

Fornecedor é empresa: **não** herda de `Pessoa`. Herança é para "é um tipo de", e fornecedor não é pessoa.

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 14 tests ... OK**.

## No seu projeto

- [ ] Uma classe base (mixin) do grupo, usada por pelo menos três CRUDs.
- [ ] Um model novo que entra só com quatro linhas de view.
