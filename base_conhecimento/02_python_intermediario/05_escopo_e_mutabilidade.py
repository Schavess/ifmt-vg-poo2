"""
Escopo e mutabilidade.

Nome local nasce dentro da função e não vaza. Atribuição a um nome
global, de dentro da função, exige global (evite; devolva o valor com return).

Objeto mutável pode mudar por um método mesmo sem reatribuir o nome.

Rode: python 05_escopo_e_mutabilidade.py
"""

contador = 0


def soma_local(contador):
    # Este contador é outro nome, local. O de fora continua 0.
    contador += 1
    return contador


print("retorno:", soma_local(contador))
print("global intacto:", contador)


def acrescentar(itens):
    # A lista é a mesma. append muda o objeto. Não houve nova atribuição ao nome.
    itens.append("novo")


tarefas = ["abrir chamado"]
acrescentar(tarefas)
print("lista mutável mudou:", tarefas)


def troca_numero(valor):
    # int é imutável. valor += 1 cria outro int local. O de fora não vê.
    valor += 1


numero = 10
troca_numero(numero)
print("int imutável não mudou:", numero)

# LEGB: local, depois escopo envolvente (closure), depois global, depois builtins.
def criar_saudacao(prefixo):
    def saudar(nome):
        return f"{prefixo}, {nome}"

    return saudar


ola = criar_saudacao("Olá")
print(ola("Ana"))
