"""
Laços: repetir enquanto uma condição vale, ou percorrer uma sequência.

Rode: python 03_lacos.py
"""

# range(inicio, fim, passo) vai até o fim sem incluí-lo.
# range(3) produz 0, 1, 2.
print("range(1, 4):")
for numero in range(1, 4):
    print(" ", numero)

nomes = ["Ana", "Bruno", "Caio"]
print("percorrendo a lista:")
for nome in nomes:
    print(" ", nome)

# enumerate entrega a posição e o item. A posição começa em 0.
print("com posição:")
for posicao, nome in enumerate(nomes, start=1):
    print(f"  {posicao}. {nome}")

# while repete enquanto a condição for verdadeira. Algo dentro precisa mudar,
# senão o laço não acaba.
tentativas = 3
while tentativas > 0:
    print(" tentativas restantes:", tentativas)
    tentativas -= 1

# continue pula o resto desta volta. break abandona o laço.
# Pares são ignorados. No 5 o laço para, então o 5 não chega a ser impresso.
print("ímpares antes do 5:")
for numero in range(1, 8):
    if numero % 2 == 0:
        continue
    if numero == 5:
        break
    print(" ", numero)

# O else do for roda quando o laço termina sem break. É pouco usado;
# o caso comum é "procurei e não achei".
procurado = "Diana"
for nome in nomes:
    if nome == procurado:
        print("encontrou", nome)
        break
else:
    print(procurado, "não está na lista")
