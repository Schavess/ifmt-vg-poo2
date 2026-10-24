"""
ORM: falar com a tabela usando objetos.

Apostila, capítulo 11.2. Estação Code: tópico "orm".
As linhas comentadas são o código Django. A lista abaixo só imita o efeito
para este arquivo rodar sem banco.

Rode: python 04_orm_queryset.py
"""


class Tarefa:
    def __init__(self, titulo, concluida=False):
        self.titulo = titulo
        self.concluida = concluida

    def __repr__(self):
        return f"Tarefa({self.titulo!r}, concluida={self.concluida})"


class Consulta:
    """Um QuerySet de mentira: filtra uma lista e devolve outra consulta."""

    def __init__(self, itens):
        self._itens = list(itens)

    def all(self):
        # No Django: Tarefa.objects.all()
        return Consulta(self._itens)

    def filter(self, concluida):
        # No Django: Tarefa.objects.filter(concluida=False)
        return Consulta(item for item in self._itens if item.concluida is concluida)

    def get(self, titulo):
        # No Django: Tarefa.objects.get(pk=1)
        # get exige um resultado. Zero ou vários é erro.
        achados = [item for item in self._itens if item.titulo == titulo]
        if len(achados) != 1:
            raise LookupError("get precisa encontrar exatamente um registro")
        return achados[0]


banco = [
    Tarefa("Revisar logs", concluida=False),
    Tarefa("Testar API", concluida=True),
]
objects = Consulta(banco)

pendentes = objects.filter(concluida=False)
print("pendentes:", pendentes._itens)

tarefa = objects.get("Revisar logs")
tarefa.concluida = True  # ainda só na memória
print("antes do save, o objeto mudou:", tarefa)
# No Django: tarefa.save() grava a linha. str(tarefa) não grava.
print("save, no projeto real, é o passo que o banco enxerga.")
