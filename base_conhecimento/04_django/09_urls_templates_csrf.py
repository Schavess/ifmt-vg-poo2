"""
URL, template e CSRF.

A rota liga caminho, view e nome. O template desenha. O csrf_token entra
em todo formulário que altera dados (POST).

GET lê. Não use GET para apagar: um link já seria suficiente para excluir.
Apagar pede confirmação e POST.

Autenticação diz quem é. Autorização diz se aquela pessoa pode aquela ação
naquele registro. Uma não substitui a outra. Esconder o botão não protege a URL.

Apostila, capítulos 9.4 e 14.3. Estação Code: "seguranca".
Código real das rotas: projetos/referencia_app_todos/todos/urls.py

Rode: python 09_urls_templates_csrf.py
"""

rotas = [
    ("", "TodoListView.as_view", "todo_list"),
    ("create/", "TodoCreateView.as_view", "todo_create"),
    ("update/<int:pk>/", "TodoUpdateView.as_view", "todo_update"),
    ("delete/<int:pk>/", "TodoDeleteView.as_view", "todo_delete"),
    ("complete/<int:pk>/", "TodoCompleteView.as_view", "todo_complete"),
]

print("rotas do app todos:")
for caminho, view, nome in rotas:
    mostrado = caminho or "/"
    print(f"  {mostrado:24} {view:28} name={nome}")

formulario = """
<form method="post">
  {% csrf_token %}
  <button type="submit">Excluir</button>
</form>
"""
print("trecho de template:")
print(formulario)
print("O token não autoriza editar a tarefa de outra pessoa.")
print("complete/<int:pk>/ é ação extra, não é um quinto CRUD. O pk escolhe o objeto.")
