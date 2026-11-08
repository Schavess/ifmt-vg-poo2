# Etapa 02 · Categoria e Produto

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Abstração e associação | Cap. 9 | 1 aula | [`Etapa01_UML_e_Projeto`](../Etapa01_UML_e_Projeto) |

**Ao final desta etapa:** as duas primeiras tabelas existem e aparecem no admin.

## Antes de começar

Continue **no seu projeto** da etapa anterior. Se você se perdeu ou faltou, copie a pasta
[`ponto_de_partida`](ponto_de_partida): é a loja exatamente como termina a etapa anterior.

```powershell
cd ponto_de_partida
python manage.py migrate
python manage.py runserver
```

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

Se você está construindo a loja junto, copie o arquivo [`tests.py`](tests.py) desta pasta para
`loja/tests.py` do seu projeto e rode:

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
