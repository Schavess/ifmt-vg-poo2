# Etapa 02 · Categoria e Produto

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Abstração e associação | Cap. 9 | 1 aula | [`Etapa01_UML_e_Projeto`](../Etapa01_UML_e_Projeto) |

**Ao final desta etapa:** as duas primeiras tabelas existem e aparecem no admin.

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa02_Categoria_e_Produto\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa02_Categoria_e_Produto`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa02ModelsTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/models.py` | A Categoria se apresenta pelo nome | - |
| TODO 2 | `loja/models.py` | Associação: o produto conhece a sua categoria | `test_associacao_pela_categoria`, `test_nao_apaga_categoria_com_produto` |
| TODO 3 | `loja/models.py` | Crie os campos preco (DecimalField, max_digits=8, decimal_places=2) | - |
| TODO 4 | `loja/models.py` | O produto se apresenta como "Pão de queijo (R$ 3.50)" | `test_str_da_categoria_e_do_produto` |
| TODO 5 | `loja/admin.py` | Registre o Produto no admin, do mesmo jeito que a Categoria logo acima | Produto aparece no `/admin/` |

Terminados os TODO do `models.py`, crie a tabela no banco (sem isso os testes dão *no such table*):

```powershell
python manage.py makemigrations
python manage.py migrate
```

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


## Passo 1 · Os models

Um model é uma **classe** Python que vira **tabela**. Cada atributo `models.XxxField` vira uma coluna.

`loja/models.py`

```python
class Categoria(models.Model):
    """Abstração: de uma categoria, a loja só precisa do nome e da descrição."""

    nome = models.CharField("Nome", max_length=60, unique=True)
    descricao = models.TextField("Descrição", blank=True)

    class Meta:
        ordering = ["nome"]
        verbose_name = "categoria"
        verbose_name_plural = "categorias"

    def __str__(self):
        return self.nome


class Produto(models.Model):
    """Associação: o produto conhece a sua categoria (ForeignKey)."""

    nome = models.CharField("Nome", max_length=100)
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,  # não deixa apagar categoria que ainda tem produto
        related_name="produtos",
        verbose_name="Categoria",
    )
    preco = models.DecimalField("Preço (R$)", max_digits=8, decimal_places=2)
    estoque = models.PositiveIntegerField("Estoque", default=0)

    class Meta:
        ordering = ["nome"]
        verbose_name = "produto"
        verbose_name_plural = "produtos"

    def __str__(self):
        return f"{self.nome} (R$ {self.preco})"
```

- `ForeignKey` é a **associação**: o produto *conhece* a sua categoria.
- `on_delete=models.PROTECT`: o banco **recusa** apagar uma categoria que ainda tem produtos.
- `related_name="produtos"` permite andar no sentido contrário: `categoria.produtos.all()`.
- `__str__` é como o objeto se apresenta (no admin, nas listas, nos formulários).

## Passo 2 · As migrations

```powershell
python manage.py makemigrations
python manage.py migrate
```

O `makemigrations` escreve em `loja/migrations/` **o que mudou** nas classes; o `migrate` aplica no banco.

## Passo 3 · O admin

`loja/admin.py`

```python
from django.contrib import admin

# Os models são registrados aqui a partir da Etapa 2.

from .models import Categoria, Produto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "descricao"]
    search_fields = ["nome"]


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ["nome", "categoria", "preco", "estoque"]
    list_filter = ["categoria"]
    search_fields = ["nome"]
```

```powershell
python manage.py createsuperuser
python manage.py runserver
```

Entre em http://127.0.0.1:8000/admin/, cadastre duas categorias e alguns produtos. Tente apagar uma
categoria que tem produto: o Django mostra que ela está protegida.

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 4 tests ... OK**.

## No seu projeto

- [ ] As duas primeiras entidades do tema, com uma `ForeignKey` entre elas.
- [ ] `__str__` em todas, `verbose_name` em português e um `on_delete` escolhido de propósito
  (`PROTECT`, `CASCADE` ou `SET_NULL`), com um comentário dizendo por quê.
- [ ] Registradas no admin, com `list_display`.
