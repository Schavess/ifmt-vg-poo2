from django.contrib import admin

# Os models são registrados aqui a partir da Etapa 2.

from .models import Categoria, Produto
from .models import Cliente, Funcionario
from .models import Fornecedor
from .models import ItemPedido, Pedido
from .models import MovimentacaoEstoque
from .models import Pagamento
from .models import AgendamentoEntrega


@admin.register(Categoria)
class CategoriaAdmin(admin.ModelAdmin):
    list_display = ["nome", "descricao"]
    search_fields = ["nome"]


@admin.register(Produto)
class ProdutoAdmin(admin.ModelAdmin):
    list_display = ["nome", "categoria", "preco", "estoque"]
    list_filter = ["categoria"]
    search_fields = ["nome"]


@admin.register(Cliente)
class ClienteAdmin(admin.ModelAdmin):
    list_display = ["nome", "cpf", "email"]
    search_fields = ["nome", "cpf"]


@admin.register(Funcionario)
class FuncionarioAdmin(admin.ModelAdmin):
    list_display = ["nome", "cargo"]


@admin.register(Fornecedor)
class FornecedorAdmin(admin.ModelAdmin):
    list_display = ["razao_social", "cnpj", "contato"]


class ItemPedidoInline(admin.TabularInline):  # composição também no admin
    model = ItemPedido
    extra = 1


@admin.register(Pedido)
class PedidoAdmin(admin.ModelAdmin):
    list_display = ["id", "cliente", "status", "criado_em"]
    list_filter = ["status"]
    inlines = [ItemPedidoInline]


@admin.register(MovimentacaoEstoque)
class MovimentacaoEstoqueAdmin(admin.ModelAdmin):
    list_display = ["produto", "tipo", "quantidade", "data"]
    list_filter = ["tipo"]


@admin.register(Pagamento)
class PagamentoAdmin(admin.ModelAdmin):
    list_display = ["pedido", "forma", "parcelas", "valor", "pago_em"]


@admin.register(AgendamentoEntrega)
class AgendamentoEntregaAdmin(admin.ModelAdmin):
    list_display = ["pedido", "data", "turno", "entregue_em"]
