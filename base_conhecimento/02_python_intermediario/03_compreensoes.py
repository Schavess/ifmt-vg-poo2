"""
Compreensões: montar lista, conjunto ou dicionário numa expressão.

É um for condensado. Se a condição ficar longa, volte ao for comum:
a turma lê melhor.

Rode: python 03_compreensoes.py
"""

notas = [4, 8, 6, 10, 5]

# Para cada nota, guarde o dobro.
dobros = [nota * 2 for nota in notas]
print("dobros:", dobros)

# O if no fim filtra. Só entram as notas suficientes.
suficientes = [nota for nota in notas if nota >= 6]
print("suficientes:", suficientes)

nomes = ["ana", "bruno"]
rotulos = {nome: nome.capitalize() for nome in nomes}
print("dicionário:", rotulos)

# Conjunto tira repetição na própria construção.
restos = {nota % 2 for nota in notas}
print("restos distintos:", restos)

# Expressão geradora não monta a lista inteira de uma vez.
# Aqui a soma percorre os valores. Útil quando a sequência é grande.
soma = sum(nota for nota in notas)
print("soma:", soma)
