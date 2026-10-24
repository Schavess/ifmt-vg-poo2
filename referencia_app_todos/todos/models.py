from django.db import models


class Responsavel(models.Model):
    nome = models.CharField("Nome", max_length=100)

    def __str__(self):
        return self.nome


class Todo(models.Model):
    title = models.CharField("Título", max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)
    deadline = models.DateField("Prazo", null=True, blank=True)
    finished_at = models.DateField("Finalizada em", null=True, blank=True)
    responsavel = models.ForeignKey(Responsavel, on_delete=models.CASCADE,
                                    verbose_name="Responsável")

    def __str__(self):
        return self.title
