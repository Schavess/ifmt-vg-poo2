"""
O que é o Django e como uma requisição atravessa o MVT.

Não sobe servidor e não cria projeto. A turma já fez isso em agosto.
O código de referência está em 04_Codigo/projetos/referencia_app_todos.

Apostila, capítulos 9 e 10. Estação Code: tópico "web".

Rode: python 01_o_que_e_django_mvt.py
"""

# Projeto: configurações e a lista de endereços geral (setup/settings.py, setup/urls.py).
# App: um pedaço do sistema, com model, view e template. Na turma, o app se chama todos.
#
# MVT, no vocabulário do Django:
#   Model    guarda dados e regras (todos/models.py)
#   View     recebe a requisição e decide a resposta (todos/views.py)
#   Template desenha o HTML (todos/templates/...)
# A URL (todos/urls.py) liga o endereço à view. Não é uma quarta letra, mas sem ela
# o navegador não acha a view.

requisicao = {
    "metodo": "GET",
    "caminho": "/tarefas/",
}

rotas = {
    "/tarefas/": "TodoListView",
}

print("1. O navegador pede", requisicao["metodo"], requisicao["caminho"])
print("2. urls.py encontra a view:", rotas[requisicao["caminho"]])
print("3. A view pede os registros ao model Todo (ORM, no servidor).")
print("4. O template todo_list.html monta o HTML.")
print("5. A resposta volta ao navegador. O QuerySet não é a página.")

print()
print("Comandos que a turma já usou (venv ativo, na pasta do projeto existente):")
print("  python -m venv .venv")
print("  .venv\\Scripts\\Activate.ps1")
print("  pip install django crispy-bootstrap5")
print("  python manage.py runserver")
print("Não abra outro projeto para estudar este arquivo. Leia o app todos.")
