"""
Tipos, variáveis e valores.

A apostila começa na revisão de classes. Este arquivo é o degrau anterior:
o que um nome guarda na memória. Estação Code: tópico "basico".

Rode: python 01_tipos_variaveis.py
"""

# Um nome aponta para um valor. O tipo vem do valor, não de uma declaração.
nome = "Ana"
idade = 17
altura = 1.68
aprovado = True
media = None  # None significa "ainda não há valor", não zero e não texto vazio.

print("nome:", nome, "| tipo:", type(nome).__name__)
print("idade:", idade, "| tipo:", type(idade).__name__)
print("altura:", altura, "| tipo:", type(altura).__name__)
print("aprovado:", aprovado, "| tipo:", type(aprovado).__name__)
print("media:", media, "| tipo:", type(media).__name__)

# Atribuição troca o valor daquele nome. O valor antigo se perde.
media = 8.5
print("media depois da atribuição:", media)

# Converter é criar outro valor. O original não muda de tipo sozinho.
texto_idade = str(idade)
idade_lida = int("17")
altura_lida = float("1.68")
print("texto_idade:", texto_idade, "| idade_lida:", idade_lida, "| altura_lida:", altura_lida)

# int("17.5") quebra: "17.5" não é um inteiro escrito sem ponto.
# float("17.5") funciona, e int(17.5) corta a parte decimal (fica 17, não arredonda).
print("int(17.9) corta, não arredonda:", int(17.9))

# f-string monta texto. O que está entre chaves é calculado.
print(f"{nome} tem {idade} anos e {altura:.2f} m.")

# Input de verdade para o terminal do aluno:
#     nome = input("Seu nome: ")
# Este arquivo não chama input() para terminar sozinho quando você só quiser ler a saída.
print("Entrada simulada. No laboratório, troque pela linha input() comentada acima.")
