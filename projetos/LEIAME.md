# Projetos da aula

| Pasta | O que é | Tem `manage.py`? |
|---|---|---|
| [`listagem_tarefas`](listagem_tarefas) | Cópia do projeto construído em aula com o Prof. Victor ([vicarinos/POOII](https://github.com/vicarinos/POOII)): lista de tarefas com criar, editar, apagar e concluir | Sim |
| [`referencia_app_todos`](referencia_app_todos) | Reconstrução do app de tarefas (`Todo` e `Responsavel`), para ler e comparar | Não: é só o app |

Os dois mostram o mesmo CRUD que a Etapa 3 da loja: views de classe (`ListView`, `CreateView`, `UpdateView`, `DeleteView`) e uma ação que não é CRUD ("concluir").

Para subir a listagem de tarefas, com o `.venv` da raiz ativado:

```powershell
cd projetos\listagem_tarefas
python manage.py migrate
python manage.py runserver
```
