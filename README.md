# POO II (4º INF): código de referência

Consulta da turma de Programação Orientada a Objetos II, no IFMT Campus Várzea Grande. Python e Django. Este repositório não substitui o projeto do grupo.

## O que tem aqui

| Pasta | Para que serve |
|---|---|
| `base_conhecimento` | Scripts comentados, do Python básico ao Django. Cada arquivo roda sozinho, com a biblioteca padrão. |
| `projeto_listagem_tarefas` | Cópia do projeto da aula do Prof. Victor ([vicarinos/POOII](https://github.com/vicarinos/POOII)). É o código que a turma construiu. Sobe com `manage.py runserver`. |
| `referencia_app_todos` | Reconstrução do app de tarefas, para ler e comparar. Não é o código da aula e não tem `manage.py`. |

Os CRUDs do trabalho prático ficam no projeto de cada grupo. Aqui está o molde e a revisão.

## Ambiente

Python 3.12 ou mais. O ambiente virtual não vem no clone: cada pessoa cria o seu.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No VS Code, escolha o interpretador `.venv\Scripts\python.exe`. O `requirements.txt` traz Django e crispy-bootstrap5, usados pelo app `todos`. Os scripts da base de conhecimento não precisam desses pacotes.

`projeto_listagem_tarefas` é o projeto Django da aula e sobe com `python manage.py runserver`. O ambiente virtual fica dentro dessa pasta; o passo a passo está no `LEIAME.md` dela.

`referencia_app_todos` é só o app (models, views, urls, templates e migration). Não há `manage.py` nessa pasta. Serve para comparar com o que a turma já fez.

## Como rodar um script

```powershell
cd base_conhecimento\01_python_basico
python 01_tipos_variaveis.py
```

A ordem de leitura está em `base_conhecimento/LEIAME.md`.
