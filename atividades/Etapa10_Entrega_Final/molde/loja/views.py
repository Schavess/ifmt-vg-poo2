from datetime import date

from django.db.models import ProtectedError
from django.shortcuts import get_object_or_404, redirect
from django.urls import reverse, reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, DetailView, ListView, TemplateView, UpdateView

from .forms import ProdutoForm
from .models import Categoria, Produto
from .models import Cliente, Fornecedor, Funcionario
from .forms import ItemPedidoFormSet
from .models import Pedido
from .models import MovimentacaoEstoque
from .models import Pagamento
from .models import AgendamentoEntrega


# ---------------------------------------------------------------- início
class HomeView(TemplateView):
    template_name = "home.html"

    # TODO 1: o painel da página inicial: sobrescreva get_context_data(self, **kwargs),
    #   chame a mãe com super() e acrescente contexto["numeros"], uma lista de pares
    #   ("Produtos", Produto.objects.count()), ... Devolva o contexto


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

    def get_success_url(self):
        return reverse(f"{self.nome_modelo()}_lista")

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        nome = self.nome_modelo()
        contexto["titulo"] = self.model._meta.verbose_name_plural.capitalize()
        contexto["nome_singular"] = self.model._meta.verbose_name
        contexto["rota_lista"] = f"{nome}_lista"
        contexto["rota_novo"] = f"{nome}_novo"
        contexto["rota_editar"] = f"{nome}_editar"
        contexto["rota_excluir"] = f"{nome}_excluir"
        return contexto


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


class FornecedorLista(ListaGenerica):
    model = Fornecedor


class FornecedorNovo(CriarGenerico):
    model = Fornecedor


class FornecedorEditar(EditarGenerico):
    model = Fornecedor


class FornecedorExcluir(ExcluirGenerico):
    model = Fornecedor


# ---------------------------------------------------------------- pedido (composição)
class PedidoLista(ListView):
    model = Pedido

    def get_queryset(self):
        return super().get_queryset().select_related("cliente")


class PedidoDetalhe(DetailView):
    model = Pedido

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        pedido = self.object
        contexto["pagamento"] = Pagamento.objects.filter(pedido=pedido).first()
        contexto["entrega"] = AgendamentoEntrega.objects.filter(pedido=pedido).first()
        return contexto


class PedidoNovo(CreateView):
    """Um formulário para o pedido + um formset para os itens, salvos juntos."""

    model = Pedido
    fields = ["cliente", "vendedor"]

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["itens"] = ItemPedidoFormSet(self.request.POST or None)
        return contexto

    def form_valid(self, form):
        itens = ItemPedidoFormSet(self.request.POST)
        if not itens.is_valid():
            return self.form_invalid(form)  # mostra o formulário de novo, com os erros
        self.object = form.save()  # primeiro o todo...
        itens.instance = self.object  # ...depois as partes, presas a ele
        itens.save()
        return redirect("pedido_detalhe", pk=self.object.pk)


class PedidoExcluir(DeleteView):
    model = Pedido
    success_url = reverse_lazy("pedido_lista")


# ---------------------------------------------------------------- estoque
class MovimentacaoLista(ListView):
    model = MovimentacaoEstoque

    def get_queryset(self):
        return super().get_queryset().select_related("produto")


class MovimentacaoNova(CreateView):
    model = MovimentacaoEstoque
    fields = ["produto", "tipo", "quantidade", "observacao"]
    success_url = reverse_lazy("movimentacao_lista")


# ---------------------------------------------------------------- pagamento
class PagamentoNovo(CreateView):
    model = Pagamento
    fields = ["forma", "parcelas"]

    def dispatch(self, request, *args, **kwargs):
        self.pedido = get_object_or_404(Pedido, pk=kwargs["pk"])
        if Pagamento.objects.filter(pedido=self.pedido).exists():
            return redirect("pedido_detalhe", pk=self.pedido.pk)  # já foi pago
        return super().dispatch(request, *args, **kwargs)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.instance.pedido = self.pedido  # o pagamento já nasce preso ao pedido
        return form

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["pedido"] = self.pedido
        return contexto

    def get_success_url(self):
        return reverse("pedido_detalhe", kwargs={"pk": self.pedido.pk})


# ---------------------------------------------------------------- entrega
class EntregaLista(ListView):
    model = AgendamentoEntrega

    def get_queryset(self):
        return super().get_queryset().select_related("pedido__cliente")


class EntregaNova(CreateView):
    model = AgendamentoEntrega
    fields = ["data", "turno", "endereco"]

    def dispatch(self, request, *args, **kwargs):
        self.pedido = get_object_or_404(Pedido, pk=kwargs["pk"])
        if AgendamentoEntrega.objects.filter(pedido=self.pedido).exists():
            return redirect("pedido_detalhe", pk=self.pedido.pk)  # já tem entrega
        return super().dispatch(request, *args, **kwargs)

    def get_form(self, form_class=None):
        form = super().get_form(form_class)
        form.instance.pedido = self.pedido
        form.fields["data"].widget.input_type = "date"  # calendário do navegador
        return form

    def get_context_data(self, **kwargs):
        contexto = super().get_context_data(**kwargs)
        contexto["pedido"] = self.pedido
        return contexto

    def get_success_url(self):
        return reverse("pedido_detalhe", kwargs={"pk": self.pedido.pk})


class EntregaConcluir(View):
    """Ação que não é CRUD, como o "finalizar" do app de tarefas."""

    def post(self, request, pk):
        entrega = get_object_or_404(AgendamentoEntrega, pk=pk)
        entrega.entregue_em = date.today()
        entrega.save(update_fields=["entregue_em"])
        return redirect("entrega_lista")
