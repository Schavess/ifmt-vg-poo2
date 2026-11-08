"""
Model: classe que descreve uma tabela. Campo: atributo de classe.

Espelho dos models reais em projetos/referencia_app_todos/todos/models.py
(Todo e Responsavel). Apostila, capítulos 9.1 e 11.

No Django a primeira linha do arquivo é:
    from django.db import models
e as classes herdam de models.Model. Aqui elas herdam de object para o
arquivo rodar sem o framework. O comentário "No Django:" é a linha verdadeira.

Rode: python 02_models_campos_foreignkey.py
"""


class Responsavel:
    # No Django:
    # nome = models.CharField("Nome", max_length=100)
    def __init__(self, nome):
        if not nome or len(nome) > 100:
            raise ValueError("Nome obrigatório, com no máximo 100 caracteres.")
        self.nome = nome

    def __str__(self):
        return self.nome


class Todo:
    # No Django:
    # title = models.CharField("Título", max_length=100)
    # created_at = models.DateTimeField(auto_now_add=True)
    # deadline = models.DateField("Prazo", null=True, blank=True)
    # finished_at = models.DateField("Finalizada em", null=True, blank=True)
    # responsavel = models.ForeignKey(
    #     Responsavel, on_delete=models.CASCADE, verbose_name="Responsável"
    # )
    #
    # ForeignKey é associação: a tarefa aponta para um responsável.
    # CASCADE, neste model, apaga as tarefas se o responsável for apagado.
    # PROTECT faria o contrário: impediria apagar o responsável ainda usado.
    def __init__(self, title, responsavel, deadline=None):
        if not title or len(title) > 100:
            raise ValueError("Título obrigatório, com no máximo 100 caracteres.")
        self.title = title
        self.responsavel = responsavel
        self.deadline = deadline
        self.finished_at = None

    def __str__(self):
        return self.title


ana = Responsavel("Ana")
tarefa = Todo("Revisar logs", responsavel=ana, deadline=None)
print(tarefa, "->", tarefa.responsavel)
print("null=True no prazo: o Python usa None. No banco, a coluna aceita NULL.")
print("__str__ é o texto que o admin e o select do formulário mostram.")
