<div align="center">

# 🐍 POO II · Programação Orientada a Objetos II

**IFMT Campus Várzea Grande · Técnico em Informática para Internet Integrado ao Médio · 4º semestre · 2026/2**

![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django-5.2%20a%206.1-092E20?logo=django&logoColor=white)
![VS Code](https://img.shields.io/badge/IDE-VS%20Code-007ACC?logo=visualstudiocode&logoColor=white)

Abstração, herança, composição e polimorfismo: primeiro em Python puro,<br>
depois num **CRUD Django com 10 models**, construído em **10 etapas**, do UML à entrega.

📘 [**Apostila do Aluno (PDF)**](apostila/Apostila_POO_II_Python_Django_Aluno.pdf) · 🧱 [**As 10 etapas**](atividades) · 🗂️ [**Projetos da aula**](projetos)

</div>

---

## 🚀 Comece por aqui

1. **Baixe o repositório.** No GitHub: botão verde **Code > Download ZIP** e extraia em **Documentos**. Quem usa Git: `git clone https://github.com/Schavess/ifmt-vg-poo2.git`.
2. **Abra a pasta no VS Code:** **File > Open Folder**. Aceite as **extensões recomendadas** que o VS Code oferecer.
3. **Crie o ambiente virtual uma vez só**, no terminal do VS Code (**Terminal > New Terminal**):

   ```powershell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   pip install -r requirements.txt
   ```

4. **Abra a apostila** e siga as etapas em [`atividades`](atividades).

> 💡 Se o PowerShell recusar o `Activate.ps1`, rode uma vez `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`. Não precisa de administrador.

---

## 🗂️ O que tem aqui

| Pasta | O que é | Para quê |
|---|---|---|
| 📘 [`apostila`](apostila) | A apostila (PDF e Word), os exemplos e as práticas com lacunas `# TODO` dos capítulos 1 a 7 | Estudar os pilares com código que roda |
| 🧱 [`atividades`](atividades) | A Loja do Campus em 10 etapas: molde com lacunas `# TODO`, explicação e testes | Construir o CRUD e aplicar cada passo no projeto do grupo |
| 🗂️ [`projetos`](projetos) | A listagem de tarefas feita em aula com o Prof. Victor e o app `todos` de referência | Consultar o que a turma já construiu |
| 🔎 [`base_conhecimento`](base_conhecimento) | Scripts curtos, do Python básico ao Django | Consulta rápida |
| ⚙️ `.vscode` | Configuração pronta do VS Code: Python do `.venv`, extensões e execução com F5 | Não precisa mexer |

---

## 📘 A apostila

| Unidade | Capítulos | Assunto |
|---|---|---|
| **1 · Os pilares em Python** | 1 a 7 | Classes, encapsulamento, abstração, herança, polimorfismo, composição, exceções |
| **2 · O Django como vitrine de OO** | 8 a 16 | MVT, models, herança de models, formulários, views por classe, templates, composição, `save()`, testes |
| **3 · Do UML à entrega** | 17 e 18 | Do diagrama às 10 entidades e o checklist de entrega |

Cada capítulo traz **De onde viemos → A ideia → No código → Armadilhas → Na loja → Exercícios**, com a saída esperada para você conferir sozinho.

---

## 🧱 As 10 etapas: do UML à entrega

```mermaid
flowchart LR
    E1["1 · UML e projeto"] --> E2["2 · Categoria e Produto"]
    E2 --> E3["3 · CRUD com views de classe"]
    E3 --> E4["4 · Herança: Pessoa"]
    E4 --> E5["5 · Classe base"]
    E5 --> E6["6 · Pedido e itens"]
    E6 --> E7["7 · Estoque e save()"]
    E7 --> E8["8 · Pagamentos"]
    E8 --> E9["9 · Entrega"]
    E9 --> E10(["10 · Entrega final"])
```

| Etapa | Conceito de OO | Etapa | Conceito de OO |
|---|---|---|---|
| [01](atividades/Etapa01_UML_e_Projeto) | abstração | [06](atividades/Etapa06_Pedido_e_Itens) | composição |
| [02](atividades/Etapa02_Categoria_e_Produto) | abstração e associação | [07](atividades/Etapa07_Estoque_e_save) | polimorfismo e regra de negócio |
| [03](atividades/Etapa03_CRUD_com_Views_de_Classe) | herança (views do Django) | [08](atividades/Etapa08_Pagamentos_Polimorfismo) | polimorfismo e classe abstrata |
| [04](atividades/Etapa04_Heranca_Pessoa) | herança e polimorfismo | [09](atividades/Etapa09_Entrega_e_Encapsulamento) | encapsulamento |
| [05](atividades/Etapa05_Classe_Base_e_Fornecedor) | herança de views | [10](atividades/Etapa10_Entrega_Final) | integração e entrega |

**Como fazer cada etapa:** leia o `LEIAME.md` da etapa, abra o `molde` e complete as lacunas `# TODO` na ordem, conferindo com `python manage.py test` depois de cada uma e aplique o mesmo passo **no projeto do seu grupo** (seção "No seu projeto": é o que vale nota).

```
atividades/EtapaNN_Tema/
├── LEIAME.md   ← leia primeiro: o que fazer, a tabela de lacunas e a explicação de cada parte
├── molde/      ← a loja até a etapa anterior + as lacunas # TODO desta etapa (é aqui que você trabalha)
└── tests.py    ← os testes da loja até esta etapa (já estão dentro do molde)
```

> 🔄 **Saiu etapa nova?** Baixe o ZIP de novo ou rode `git pull`. O seu projeto fica na sua própria pasta e não é afetado.

---

## ▶️ Como rodar no VS Code

Com o `.venv` ativo, use o menu **Executar e depurar** (`Ctrl+Shift+D`) ou **F5**:

| Para | Abra | Escolha a configuração |
|---|---|---|
| Um exemplo de Python | o arquivo `.py` | **Python: arquivo atual** |
| Subir um projeto Django | o `manage.py` do projeto | **Django: runserver (manage.py aberto)** |
| Criar as tabelas | o `manage.py` do projeto | **Django: migrate (manage.py aberto)** |
| Rodar os testes | o `manage.py` do projeto | **Django: testes (manage.py aberto)** |

Pelo terminal dá no mesmo:

```powershell
cd atividades\Etapa10_Entrega_Final\molde
python manage.py migrate
python manage.py runserver
```

E abra http://127.0.0.1:8000/.

---

## ❓ Dúvidas comuns

<details>
<summary><b><code>No module named 'django'</code></b></summary>

O ambiente virtual não está ativo, ou o VS Code está usando outro Python. No terminal: `.\.venv\Scripts\Activate.ps1`. No VS Code: `Ctrl+Shift+P` > **Python: Select Interpreter** > escolha o `.venv`.
</details>

<details>
<summary><b>Escolhi "Django: runserver" e deu erro de arquivo</b></summary>

Essa configuração roda o arquivo **aberto** no editor. Abra o `manage.py` do projeto que você quer subir e tente de novo.
</details>

<details>
<summary><b><code>no such table</code> ou <code>no such column</code></b></summary>

Faltou criar ou atualizar as tabelas: `python manage.py makemigrations` e `python manage.py migrate`, na pasta do `manage.py`.
</details>

<details>
<summary><b><code>That port is already in use</code></b></summary>

Já existe um `runserver` aberto em outro terminal. Feche-o (`Ctrl+C`) ou rode `python manage.py runserver 8001`.
</details>

<details>
<summary><b>As páginas aparecem sem cor e sem estilo</b></summary>

O Bootstrap vem da internet. Sem conexão, o sistema funciona normalmente; só o visual fica simples.
</details>

<details>
<summary><b>O <code>pip install</code> falha no laboratório</b></summary>

Ele precisa de internet uma vez. Instale numa pasta sua (Documentos), nunca em `C:\Arquivos de Programas`, e não precisa de administrador.
</details>

---

<div align="center">

**Prof. Arthur** · IFMT Campus Várzea Grande · 2026/2<br>
<sub>Material herdado da turma: código da aula do Prof. Victor Felix Arinos, em <code>projetos/listagem_tarefas</code>. As soluções dos exercícios não são publicadas neste repositório.</sub>

</div>
