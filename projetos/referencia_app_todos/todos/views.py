from datetime import date

from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse_lazy
from django.views import View
from django.views.generic import CreateView, DeleteView, ListView, UpdateView

from .models import Todo


def todo_list_funcao(request):                 # versão por função (FBV)
    todos = Todo.objects.all()
    return render(request, "todos/todo_list.html", {"todo_list": todos})


class TodoListView(ListView):                  # versão por classe (CBV)
    model = Todo


class TodoCreateView(CreateView):
    model = Todo
    fields = ["title", "deadline", "responsavel"]
    success_url = reverse_lazy("todo_list")


class TodoUpdateView(UpdateView):
    model = Todo
    fields = ["title", "deadline", "responsavel"]
    success_url = reverse_lazy("todo_list")


class TodoDeleteView(DeleteView):
    model = Todo
    success_url = reverse_lazy("todo_list")


class TodoCompleteView(View):                  # ação que não é CRUD
    def get(self, request, pk):
        todo = get_object_or_404(Todo, pk=pk)
        todo.finished_at = date.today()
        todo.save()
        return redirect("todo_list")
