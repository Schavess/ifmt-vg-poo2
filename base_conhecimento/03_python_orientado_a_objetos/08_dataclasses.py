"""
Dataclass: a linguagem escreve __init__, __repr__ e __eq__ pelos campos.

Use depois que __init__ manual já estiver claro. Antes, ela esconde
justo o que a revisão precisa mostrar. Apostila, capítulo 7.

Lista como valor padrão usa field(default_factory=list): uma lista nova
por objeto. Sem isso, os objetos compartilhariam a mesma lista.

Rode: python 08_dataclasses.py
"""

from dataclasses import dataclass, field


@dataclass
class Produto:
    nome: str
    preco: float
    estoque: int = 0
    tags: list[str] = field(default_factory=list)

    def repor(self, quantidade):
        if quantidade <= 0:
            raise ValueError("Reposição precisa ser positiva")
        self.estoque += quantidade


coxinha = Produto("Coxinha", 6.5)
print(coxinha)
print("iguais pelos campos?", coxinha == Produto("Coxinha", 6.5))

outra = Produto("Pastel", 7.0)
coxinha.tags.append("salgado")
print("tags da coxinha:", coxinha.tags)
print("tags do pastel, lista separada:", outra.tags)

coxinha.repor(10)
print("estoque:", coxinha.estoque)
