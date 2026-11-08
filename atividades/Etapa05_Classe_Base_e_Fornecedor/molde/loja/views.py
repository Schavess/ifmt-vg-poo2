from django.db.models import ProtectedError
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import ProdutoForm
from .models import Categoria, Produto
from .models import Cliente, Fornecedor, Funcionario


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


# ---------------------------------------------------------------- classe base da turma
class CrudMixin:
    """Tudo o que se repetia nos CRUDs mora aqui, uma vez só.

    Herança múltipla: ClienteLista(CrudMixin, ListView) herda do mixin E da view
    do Django. O mixin vem primeiro para os métodos dele terem prioridade.
    """

    fields = "__all__"

    def nome_modelo(self):
        return self.model._meta.model_name  # ex.: "cliente"

    # TODO 3: depois de salvar, volte para a lista do model. Crie get_success_url(self)
    #   devolvendo reverse(f"{self.nome_modelo()}_lista")

    # TODO 4: os templates genéricos precisam saber o título e o nome das rotas.
    #   Sobrescreva get_context_data(self, **kwargs): chame a mãe com super(),
    #   acrescente titulo, nome_singular, rota_lista, rota_novo, rota_editar e rota_excluir
    #   (ex.: contexto["rota_lista"] = f"{nome}_lista") e devolva o contexto


class ListaGenerica(CrudMixin, ListView):
    template_name = "loja/generico_lista.html"


class CriarGenerico(CrudMixin, CreateView):
    template_name = "loja/generico_form.html"


class EditarGenerico(CrudMixin, UpdateView):
    template_name = "loja/generico_form.html"


class ExcluirGenerico(CrudMixin, DeleteView):
    template_name = "loja/generico_confirmar_exclusao.html"

    def form_valid(self, form):
        try:
            return super().form_valid(form)
        except ProtectedError:
            return self.render_to_response(self.get_context_data(
                erro="Este registro está ligado a outros (por exemplo, a pedidos) e não pode ser apagado."
            ))


# Cada CRUD agora tem uma linha por view: só diz QUAL model usar.
class ClienteLista(ListaGenerica):
    model = Cliente


class ClienteNovo(CriarGenerico):
    model = Cliente


class ClienteEditar(EditarGenerico):
    model = Cliente


class ClienteExcluir(ExcluirGenerico):
    model = Cliente


class FuncionarioLista(ListaGenerica):
    model = Funcionario


class FuncionarioNovo(CriarGenerico):
    model = Funcionario


class FuncionarioEditar(EditarGenerico):
    model = Funcionario


class FuncionarioExcluir(ExcluirGenerico):
    model = Funcionario


# TODO 5: as 4 views do fornecedor: cada uma só diz qual model usa (model = Fornecedor).
#   Veja as do cliente logo acima
class FornecedorLista(ListaGenerica):
    pass


class FornecedorNovo(CriarGenerico):
    pass


class FornecedorEditar(EditarGenerico):
    pass


class FornecedorExcluir(ExcluirGenerico):
    pass
