"""
Operadores e decisões.

Comparar não é atribuir. if escolhe um bloco pela indentação, não por chaves.
Estação Code: tópico "basico".

Rode: python 02_operadores_e_decisoes.py
"""

nota = 7
frequencia = 80

# = guarda. == pergunta se são iguais. is pergunta se são o mesmo objeto.
# Para números e textos, use ==. Reserve is para None: media is None.
print("nota == 7:", nota == 7)
print("nota = 7 seria atribuição, e não cabe dentro do if como pergunta.")

# Aritmética. // é divisão inteira. % é o resto. ** é potência.
print("7 / 2 =", 7 / 2)
print("7 // 2 =", 7 // 2)
print("7 % 2 =", 7 % 2)
print("2 ** 3 =", 2 ** 3)

# and, or e not combinam condições. As duas precisam ser verdadeiras no and.
aprovado = nota >= 6 and frequencia >= 75
print("aprovado:", aprovado)

if nota >= 9:
    conceito = "A"
elif nota >= 7:
    conceito = "B"
elif nota >= 6:
    conceito = "C"
else:
    conceito = "D"
print("conceito:", conceito)

# O bloco é o recuo. Um espaço a menos tira a linha do if.
if not aprovado:
    print("Recuperação.")
else:
    print("Segue para a próxima etapa.")

# Python 3.10 também tem match/case. Para esta turma, if/elif cobre as decisões
# da disciplina. match aparece quando houver vários valores fixos para comparar.
