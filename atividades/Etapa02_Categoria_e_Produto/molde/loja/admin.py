from django.contrib import admin

# Os models são registrados aqui a partir da Etapa 2.

from .models import Categoria, Produto


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "descricao"]
    search_fields = ["nome"]


# TODO 5: registre o Produto no admin, do mesmo jeito que a Categoria logo acima
#   (list_display com nome, categoria, preco e estoque; list_filter por categoria)
