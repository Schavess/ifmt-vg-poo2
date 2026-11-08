"""
View por função e view por classe.

A função faz os passos à mão. A classe herda de ListView, CreateView,
UpdateView ou DeleteView e configura o que muda.

Código real: projetos/referencia_app_todos/todos/views.py
Apostila, capítulos 9.2 e 14. Estação Code: tópicos "crud" e "cbv".

Este arquivo não importa o Django. Mostra a diferença de forma.

Rode: python 08_views_funcao_e_classe.py
"""


class View:
    """Mãe genérica. No Django, django.views.View."""

    @classmethod
    def as_view(cls):
        # A URL precisa de uma função. as_view devolve essa função.
        def vista(request, **kwargs):
            objeto = cls()
            objeto.request = request
            return objeto.get(request, **kwargs)

        return vista

    def get(self, request, **kwargs):
        raise NotImplementedError


class ListView(View):
    model = None

    def get_queryset(self):
        # No Django: Todo.objects.all(), ou um filtro.
        return list(self.model.banco)

    def get(self, request, **kwargs):
        return {"template": "todo_list.html", "todo_list": self.get_queryset()}


class Todo:
    banco = ["Revisar logs", "Testar API"]


def todo_list_funcao(request):
    # Versão por função, a mesma ideia da todo_list_funcao do app todos.
    todos = list(Todo.banco)
    return {"template": "todo_list.html", "todo_list": todos}


class TodoListView(ListView):
    # Herança: a filha ganha get, get_queryset e o contrato de View.
    model = Todo


class TodoListFiltrada(TodoListView):
    def get_queryset(self):
        # Polimorfismo: mesma listagem, outro conjunto.
        consulta = super().get_queryset()
        return [item for item in consulta if "API" in item]


print("função:", todo_list_funcao({"metodo": "GET"}))
print("classe:", TodoListView.as_view()({"metodo": "GET"}))
print("sobrescrita:", TodoListFiltrada.as_view()({"metodo": "GET"}))
print("Na URL real: path('', views.TodoListView.as_view(), name='todo_list')")
