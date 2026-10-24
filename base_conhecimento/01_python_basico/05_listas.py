"""
Listas: sequência mutável e ordenada.

É a coleção do dia a dia. O índice começa em 0. O último índice válido
é len(lista) - 1.

Rode: python 05_listas.py
"""

tarefas = ["Revisar logs", "Testar API"]
print("início:", tarefas)

tarefas.append("Escrever README")
tarefas.insert(0, "Abrir o chamado")
print("depois de incluir:", tarefas)

# pop() tira e devolve. remove() tira pelo valor, a primeira ocorrência.
ultima = tarefas.pop()
print("saiu:", ultima)
print("ficou:", tarefas)

print("posição de Testar API:", tarefas.index("Testar API"))
print("quantas vezes aparece:", tarefas.count("Testar API"))

# Fatia devolve outra lista. A original não é cortada.
print("duas primeiras:", tarefas[:2])

# Ordenar muda a lista. sorted() devolve uma nova e deixa a original quieta.
notas = [7, 10, 6, 8]
print("sorted:", sorted(notas))
print("notas ainda:", notas)
notas.sort()
print("depois de sort:", notas)

# Lista dentro de lista. O primeiro [0] escolhe a linha, o segundo a coluna.
grade = [["Ana", 8], ["Bruno", 7]]
print("nota do Bruno:", grade[1][1])

# Cuidado ao copiar. Sem cópia, os dois nomes apontam para a mesma lista.
original = [1, 2]
alias = original
copia = original.copy()
alias.append(3)
print("original mudou junto com alias:", original)
print("copia independente:", copia)
