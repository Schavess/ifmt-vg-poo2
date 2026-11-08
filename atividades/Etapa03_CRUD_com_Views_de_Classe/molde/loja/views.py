from django.db.models import ProtectedError
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import ProdutoForm
from .models import Categoria, Produto


# ---------------------------------------------------------------- início
class HomeView(TemplateView):
    template_name = "home.html"


# ---------------------------------------------------------------- categoria
# Cinco classes curtas fazem um CRUD inteiro: o trabalho está nas classes mães.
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


# ---------------------------------------------------------------- produto
class ProdutoLista(ListView):
    model = Produto

    # TODO 1: busca: sobrescreva get_queryset(self). Pegue a lista da mãe com super(),
    #   leia o texto digitado com self.request.GET.get("q") e, se houver,
    #   filtre com .filter(nome__icontains=busca)


class ProdutoDetalhe(DetailView):
    model = Produto


class ProdutoNovo(CreateView):
    model = Produto
    # TODO 2: diga ao CreateView qual formulário usar (form_class = ProdutoForm)
    #   e para onde ir depois de salvar (success_url = reverse_lazy("produto_lista"))


class ProdutoEditar(UpdateView):
    model = Produto
    # TODO 3: o mesmo do TODO 2, agora no UpdateView (editar)


class ProdutoExcluir(DeleteView):
    model = Produto
    success_url = reverse_lazy("produto_lista")

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except ProtectedError:
            return self.render_to_response(self.get_context_data(
                erro="Este produto já aparece em pedidos ou movimentações e não pode ser apagado."
            ))
