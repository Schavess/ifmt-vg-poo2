# Listagem de tarefas (cópia da aula do Prof. Victor)

Cópia do projeto que a turma construiu com o Prof. Victor Felix Arinos.
Origem: [github.com/vicarinos/POOII](https://github.com/vicarinos/POOII/tree/main/ListagemdeTarefas), branch `main`, commit `b662bca` (23/10/2026, mensagem "Criar, atualizar, deletar").

Esta pasta é o código da aula. `referencia_app_todos`, ao lado, é a reconstrução usada como molde e não substitui este projeto.

O cache do Python (`__pycache__`) não foi copiado. O `requirements.txt` foi acrescentado aqui: o repositório original não tinha um.

## Ajuste para o servidor subir

Em `ListagemdeTarefas/urls.py`, a rota `complete` estava com o parêntese fechado antes de `name`. Isso é erro de sintaxe e o Django nem chega a carregar as rotas. A linha ficou assim:

```python
path("complete/<int:pk>", TarefaCompleteView.as_view(), name="tarefa_complete"),
```

O restante do código está como no repositório.

## Como rodar

Com o ambiente virtual da **raiz do repositório** ativado (veja o README principal):

```powershell
cd projetos\listagem_tarefas
python manage.py migrate
python manage.py runserver
```

No VS Code: abra o `manage.py` desta pasta e escolha **"Django: runserver (manage.py aberto)"** (F5).

Abra http://127.0.0.1:8000/

O banco `db.sqlite3` veio junto e fica de fora do Git (o `.gitignore` da pasta `04_Codigo` ignora `*.sqlite3`). Há um responsável e uma tarefa de demonstração gravados em 23/10/2026.
