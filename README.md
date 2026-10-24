# POO II (4º INF): código de referência

Consulta da turma de Programação Orientada a Objetos II, no IFMT Campus Várzea Grande. Python e Django. Este repositório não substitui o projeto do grupo.

## O que tem aqui

| Pasta | Para que serve |
|---|---|
| `base_conhecimento` | Scripts comentados, do Python básico ao Django. Cada arquivo roda sozinho, com a biblioteca padrão. |
| `referencia_app_todos` | App `todos` (lista de tarefas) para ler e comparar com o projeto do grupo. |

Os CRUDs do trabalho prático ficam no projeto de cada grupo. Aqui está o molde e a revisão.

## Ambiente

Python 3.12 ou mais. O ambiente virtual não vem no clone: cada pessoa cria o seu.

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

No VS Code, escolha o interpretador `.venv\Scripts\python.exe`. O `requirements.txt` traz Django e crispy-bootstrap5, usados pelo app `todos`. Os scripts da base de conhecimento não precisam desses pacotes.

`referencia_app_todos` é o app (models, views, urls, templates e migration). Não há `manage.py` nesta pasta, então o clone não sobe um servidor. Sirva para comparar com o projeto que o grupo já tem.

## Como rodar um script

```powershell
cd base_conhecimento\01_python_basico
python 01_tipos_variaveis.py
```

A ordem de leitura está em `base_conhecimento/LEIAME.md`.
