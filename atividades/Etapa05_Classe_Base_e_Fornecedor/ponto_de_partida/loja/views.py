from django.db.models import ProtectedError
from django.urls import reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import ProdutoForm
from .models import Categoria, Produto
from .models import Cliente, Funcionario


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

    def get_queryset(self):
        # polimorfismo: sobrescrevemos só o pedaço que muda (a busca)
        produtos = super().get_queryset().select_related("categoria")
        busca = self.request.GET.get("q")
        if busca:
            produtos = produtos.filter(nome__icontains=busca)
        return produtos


class ProdutoDetalhe(DetailView):
    model = Produto


class ProdutoNovo(CreateView):
    model = Produto
    form_class = ProdutoForm
    success_url = reverse_lazy("produto_lista")


class ProdutoEditar(UpdateView):
    model = Produto
    form_class = ProdutoForm
    success_url = reverse_lazy("produto_lista")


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


# ---------------------------------------------------------------- cliente
# Repare: é quase o mesmo código da categoria. Na Etapa 5 isso vira uma classe base.
class ClienteLista(ListView):
    model = Cliente


class ClienteNovo(CreateView):
    model = Cliente
    fields = ["nome", "cpf", "email", "telefone"]
    success_url = reverse_lazy("cliente_lista")


class ClienteEditar(UpdateView):
    model = Cliente
    fields = ["nome", "cpf", "email", "telefone"]
    success_url = reverse_lazy("cliente_lista")


class ClienteExcluir(DeleteView):
    model = Cliente
    success_url = reverse_lazy("cliente_lista")


# ---------------------------------------------------------------- funcionário
class FuncionarioLista(ListView):
    model = Funcionario


class FuncionarioNovo(CreateView):
    model = Funcionario
    fields = ["nome", "cargo", "email", "telefone"]
    success_url = reverse_lazy("funcionario_lista")


class FuncionarioEditar(UpdateView):
    model = Funcionario
    fields = ["nome", "cargo", "email", "telefone"]
    success_url = reverse_lazy("funcionario_lista")


class FuncionarioExcluir(DeleteView):
    model = Funcionario
    success_url = reverse_lazy("funcionario_lista")
