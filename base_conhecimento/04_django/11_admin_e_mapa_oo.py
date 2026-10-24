"""
Admin e o mapa: onde cada conceito da ementa aparece no Django.

O admin é um CRUD pronto, por herança de admin.ModelAdmin.
Serve para ver o model gravando antes de montar as telas do grupo.
No projeto real, depois de createsuperuser, o painel fica em /admin/.

Apostila, capítulos 12 e 16.

Rode: python 11_admin_e_mapa_oo.py
"""


class ModelAdmin:
    list_display = []
    list_filter = []
    search_fields = []


class ProdutoAdmin(ModelAdmin):
    # No Django, em cima da classe: @admin.register(Produto)
    list_display = ["nome", "preco", "estoque", "categoria"]
    list_filter = ["categoria"]
    search_fields = ["nome"]


print("ProdutoAdmin herda de ModelAdmin:", issubclass(ProdutoAdmin, ModelAdmin))
print("colunas da lista:", ProdutoAdmin.list_display)

mapa = [
    ("Abstração", "o model escolhe campos e esconde o SQL"),
    ("Encapsulamento", "clean() e property; a view não valida espalhado"),
    ("Herança", "models.Model, Meta.abstract, ListView, ModelAdmin, mixin"),
    ("Polimorfismo", "__str__, save, get_queryset, form_valid"),
    ("Composição", "ForeignKey; pedido tem itens; frete trocável no domínio"),
    ("Associação", "Todo aponta para Responsavel e os dois existem à parte"),
]

print()
print("Mapa para nomear no código que o grupo já tem:")
for conceito, onde in mapa:
    print(f"  {conceito}: {onde}")
