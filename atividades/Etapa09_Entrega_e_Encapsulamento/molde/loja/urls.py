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
    # cliente
    path("clientes/", views.ClienteLista.as_view(), name="cliente_lista"),
    path("clientes/novo/", views.ClienteNovo.as_view(), name="cliente_novo"),
    path("clientes/<int:pk>/editar/", views.ClienteEditar.as_view(), name="cliente_editar"),
    path("clientes/<int:pk>/excluir/", views.ClienteExcluir.as_view(), name="cliente_excluir"),
    # funcionário
    path("funcionarios/", views.FuncionarioLista.as_view(), name="funcionario_lista"),
    path("funcionarios/novo/", views.FuncionarioNovo.as_view(), name="funcionario_novo"),
    path("funcionarios/<int:pk>/editar/", views.FuncionarioEditar.as_view(), name="funcionario_editar"),
    path("funcionarios/<int:pk>/excluir/", views.FuncionarioExcluir.as_view(), name="funcionario_excluir"),
    # fornecedor
    path("fornecedores/", views.FornecedorLista.as_view(), name="fornecedor_lista"),
    path("fornecedores/novo/", views.FornecedorNovo.as_view(), name="fornecedor_novo"),
    path("fornecedores/<int:pk>/editar/", views.FornecedorEditar.as_view(), name="fornecedor_editar"),
    path("fornecedores/<int:pk>/excluir/", views.FornecedorExcluir.as_view(), name="fornecedor_excluir"),
    # pedido
    path("pedidos/", views.PedidoLista.as_view(), name="pedido_lista"),
    path("pedidos/novo/", views.PedidoNovo.as_view(), name="pedido_novo"),
    path("pedidos/<int:pk>/", views.PedidoDetalhe.as_view(), name="pedido_detalhe"),
    path("pedidos/<int:pk>/excluir/", views.PedidoExcluir.as_view(), name="pedido_excluir"),
    # estoque
    path("estoque/", views.MovimentacaoLista.as_view(), name="movimentacao_lista"),
    path("estoque/nova/", views.MovimentacaoNova.as_view(), name="movimentacao_novo"),
    # pagamento
    path("pedidos/<int:pk>/pagar/", views.PagamentoNovo.as_view(), name="pagamento_novo"),
    # entrega
    path("entregas/", views.EntregaLista.as_view(), name="entrega_lista"),
    path("pedidos/<int:pk>/entrega/", views.EntregaNova.as_view(), name="entrega_novo"),
    path("entregas/<int:pk>/concluir/", views.EntregaConcluir.as_view(), name="entrega_concluir"),
]
