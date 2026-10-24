"""
Funções: um nome para um trecho reutilizável.

return devolve um valor para quem chamou. print só mostra na tela.
Uma função sem return devolve None.

Estação Code: tópico "basico".

Rode: python 07_funcoes.py
"""


def media(valores):
    """Devolve a média aritmética. Lista vazia não tem média."""
    if not valores:
        raise ValueError("A lista de valores está vazia.")
    return sum(valores) / len(valores)


def conceito(nota):
    if nota >= 6:
        return "suficiente"
    return "insuficiente"


def apenas_mostra():
    print("esta função mostra um texto e não devolve nada útil")


notas = [8, 7, 9]
resultado = media(notas)
print("média:", resultado)
print("conceito:", conceito(resultado))

retorno = apenas_mostra()
print("retorno de uma função sem return:", retorno)

# Parâmetro é o nome na definição. Argumento é o valor na chamada.
# media(notas): valores é o parâmetro, notas é o argumento.

# Valor padrão fica na definição. Quem chama pode omitir.
def saudacao(nome, curso="Informática"):
    return f"Olá, {nome}, do curso de {curso}."


print(saudacao("Ana"))
print(saudacao("Bruno", "Eletrônica"))

# Nomear o argumento na chamada deixa a ordem livre e a leitura clara.
print(saudacao(curso="Informática para Internet", nome="Caio"))
