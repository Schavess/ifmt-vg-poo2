"""
Migration muda a estrutura. save muda uma linha.

Apostila, capítulo 11.1. Estação Code: tópico "migrations".

makemigrations lê os models e gera um arquivo de plano.
migrate aplica os planos que ainda não foram no banco.
Editar o título de uma tarefa não gera migration.

Rode: python 03_migrations.py
"""

# Estrutura: quais colunas existem. Conteúdo: as linhas.
estrutura = {"todo": ["title", "responsavel"]}
linhas = []
migracoes_pendentes = []


def alterar_model_acrescentando_prazo():
    """Equivale a criar o campo deadline no model e ainda não ter migrado."""
    migracoes_pendentes.append("0002_todo_deadline")
    print("model mudou na memória do código. O banco ainda não.")


def makemigrations():
    print("makemigrations gerou:", list(migracoes_pendentes))


def migrate():
    while migracoes_pendentes:
        plano = migracoes_pendentes.pop(0)
        estrutura["todo"].append("deadline")
        print("migrate aplicou", plano)


def salvar_titulo(novo_titulo):
    linhas.append({"title": novo_titulo, "responsavel": "Ana", "deadline": None})
    print("save gravou uma linha. Estrutura não mudou:", estrutura["todo"])


alterar_model_acrescentando_prazo()
print("estrutura antes do migrate:", estrutura["todo"])
makemigrations()
migrate()
print("estrutura depois:", estrutura["todo"])
salvar_titulo("Revisar logs")
print("linhas:", linhas)
