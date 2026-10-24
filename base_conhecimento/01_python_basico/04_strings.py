"""
Texto: str é uma sequência imutável de caracteres.

Métodos devolvem um texto novo. O original continua igual, a menos que
você guarde o resultado em um nome.

Rode: python 04_strings.py
"""

titulo = "  revisar logs da api  "

# Índice começa em 0. Fatia [inicio:fim] não inclui o fim.
print("primeiro caractere:", titulo[0])
print("fatia [2:9]:", repr(titulo[2:9]))
print("tamanho:", len(titulo))

limpo = titulo.strip().capitalize()
print("original:", repr(titulo))
print("depois de strip e capitalize:", repr(limpo))

# in pergunta se um pedaço existe. Maiúsculas e minúsculas diferem.
print("'api' in limpo:", "api" in limpo)
print("'API' in limpo:", "API" in limpo)
print("minúsculas:", limpo.lower())

partes = limpo.split()
print("split:", partes)
print("join:", " | ".join(partes))

# f-string e format. Para dinheiro de verdade, a apostila usa centavos
# inteiros ou Decimal. Aqui o exemplo é só de apresentação.
preco = 6.5
print(f"Coxinha: R$ {preco:.2f}")

# Texto e número não se somam. Some números, ou junte textos com str().
# "Nota " + 8 quebra. "Nota " + str(8) funciona.
print("Nota " + str(8))

# Aspas simples ou duplas são equivalentes. Use aspas triplas para várias linhas.
recado = """Linha 1
Linha 2"""
print(recado)
