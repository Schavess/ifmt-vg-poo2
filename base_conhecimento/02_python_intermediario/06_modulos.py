"""
Módulos: arquivo com nomes que outro arquivo importa.

A biblioteca padrão já traz módulos. Um arquivo seu vira módulo
quando alguém faz import nele. O nome do módulo é o nome do arquivo,
sem .py.

if __name__ == "__main__" separa "rodar este arquivo" de "fui importado".

Rode: python 06_modulos.py
"""

import math
from datetime import date
from pathlib import Path

print("raiz de 16:", math.sqrt(16))
print("hoje:", date.today())
print("pasta deste arquivo:", Path(__file__).parent.name)

# No projeto da turma, um app Django é um pacote (pasta com vários módulos):
# todos/models.py, todos/views.py, todos/urls.py.
# A view importa o model com: from .models import Todo
# O ponto significa "deste mesmo pacote".


def area_circulo(raio):
    return math.pi * raio ** 2


if __name__ == "__main__":
    print("área:", round(area_circulo(2), 2))
    print("Este bloco só roda quando o arquivo é o programa principal.")
