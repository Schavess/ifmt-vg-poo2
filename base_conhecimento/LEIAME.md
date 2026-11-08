# Base de conhecimento (POO II)

Códigos comentados para estudo, do Python básico ao Django. Cada arquivo roda sozinho, com a biblioteca padrão do Python 3.12. Não instala pacote e não cria projeto Django.

A ordem segue a apostila da disciplina. Estes arquivos são a versão para abrir no VS Code e executar.

O app de lista de tarefas está em `../projetos/referencia_app_todos`. O CRUD completo da disciplina, a Loja do Campus, está em `../atividades`. Nada aqui substitui o projeto do grupo.

## Como rodar

No terminal, a partir da raiz deste repositório:

```powershell
cd base_conhecimento\01_python_basico
python 01_tipos_variaveis.py
```

## Ordem

| Pasta | O que pratica |
|---|---|
| `01_python_basico` | Tipos, decisões, laços, texto, coleções e funções |
| `02_python_intermediario` | Exceções, arquivos, compreensões, parâmetros, escopo, módulos e decoradores |
| `03_python_orientado_a_objetos` | Os quatro pilares da ementa, no mesmo vocabulário da apostila |
| `04_django` | MVT, models, ORM, herança de model, `save`, formulário, view e composição. Leitura do app `todos`, sem servidor |

Nos arquivos de Django, o comentário `No Django:` é a linha do projeto real. O código que roda é um espelho em Python puro, para o conceito aparecer sem `manage.py`.
