"""
Exceções: avisar que uma operação não pôde seguir, sem corromper o resto.

try marca o trecho arriscado. except trata um tipo de erro.
A hierarquia (criar a própria exceção) está em 03_python_orientado_a_objetos.

Rode: python 01_excecoes.py
"""


def sacar(saldo, valor):
    if valor <= 0:
        raise ValueError("O valor do saque precisa ser positivo.")
    if valor > saldo:
        raise ValueError("Saldo insuficiente.")
    return saldo - valor


saldo = 100.0

try:
    saldo = sacar(saldo, 30)
    print("saldo depois do saque:", saldo)
    saldo = sacar(saldo, 500)
except ValueError as erro:
    # O saldo só muda se sacar devolver. O saque inválido não passou da checagem.
    print("não sacou:", erro)

print("saldo conservado:", saldo)

# except específico vem antes do genérico. Exception pega quase tudo e esconde
# erro de programação se for usado cedo demais. Prefira o tipo certo.
try:
    numero = int("oito")
except ValueError:
    print("texto que não é número inteiro")

# else roda se não houve exceção. finally roda sempre, com ou sem erro.
# finally serve para fechar arquivo ou conexão, mesmo quando algo quebra.
try:
    resultado = 10 / 2
except ZeroDivisionError:
    print("divisão por zero")
else:
    print("divisão ok:", resultado)
finally:
    print("finally sempre executa")
