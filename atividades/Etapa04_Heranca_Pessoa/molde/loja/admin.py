from django.contrib import admin

# Os models são registrados aqui a partir da Etapa 2.

from .models import Categoria, Produto
from .models import Cliente, Funcionario


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "descricao"]
    search_fields = ["nome"]


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ["nome", "categoria", "preco", "estoque"]
    list_filter = ["categoria"]
    search_fields = ["nome"]


# TODO 3: registre Cliente (list_display nome, cpf, email) e Funcionario (nome, cargo) no admin
