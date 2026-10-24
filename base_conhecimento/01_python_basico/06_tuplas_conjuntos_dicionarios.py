"""
Tupla, conjunto e dicionário.

Lista: ordem e pode mudar.
Tupla: ordem e não muda.
Conjunto: sem ordem útil e sem repetição.
Dicionário: pares chave → valor.

Rode: python 06_tuplas_conjuntos_dicionarios.py
"""

# A vírgula cria a tupla. Os parênteses só organizam a leitura.
coordenada = (15.6, -56.1)
print("latitude:", coordenada[0])
# coordenada[0] = 0  quebra: tupla não aceita troca de item.

# Desempacotar entrega cada posição a um nome.
lat, lon = coordenada
print("desempacotado:", lat, lon)

# Conjunto descarta repetido. Bom para "quem já apareceu".
linguagens = {"Python", "Java", "Python"}
print("conjunto:", linguagens)
linguagens.add("SQL")
print("Python está no conjunto:", "Python" in linguagens)

# Dicionário busca pela chave, não pela posição.
aluno = {
    "nome": "Ana",
    "turma": "4INF",
    "notas": [8, 9, 7],
}
print("nome:", aluno["nome"])
print("chave ausente com get:", aluno.get("email", "sem e-mail"))

aluno["email"] = "ana@exemplo.local"
print("chaves:", list(aluno.keys()))

for chave, valor in aluno.items():
    print(f"  {chave} = {valor}")

# Chave precisa ser imutável: texto, número ou tupla. Lista não serve de chave.
# aluno[["a"]] = 1  quebra.

# Dois registros não compartilham o dicionário se cada um for criado à parte.
outro = {"nome": "Bruno", "turma": "4INF"}
print("outro aluno:", outro["nome"])
