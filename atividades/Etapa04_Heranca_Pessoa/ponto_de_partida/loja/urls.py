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
