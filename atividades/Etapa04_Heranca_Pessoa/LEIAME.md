# Etapa 04 · Herança: Pessoa, Cliente e Funcionário

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Herança e polimorfismo | Cap. 4, 5 e 10 | 1 aula | [`Etapa03_CRUD_com_Views_de_Classe`](../Etapa03_CRUD_com_Views_de_Classe) |

**Ao final desta etapa:** clientes e funcionários compartilham os campos de `Pessoa`.

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa04_Heranca_Pessoa\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa04_Heranca_Pessoa`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa04HerancaTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/models.py` | Herança: Cliente já ganha nome, email e telefone de Pessoa | `test_campos_herdados_de_pessoa`, `test_crud_de_cliente` |
| TODO 2 | `loja/models.py` | O mesmo para Funcionario | `test_cada_filha_se_apresenta_do_seu_jeito` |
| TODO 3 | `loja/admin.py` | Registre Cliente (list_display nome, cpf, email) e Funcionario (nome, cargo) no admin | Cliente e Funcionário aparecem no `/admin/` |

Terminados os TODO do `models.py`, crie a tabela no banco (sem isso os testes dão *no such table*):

```powershell
python manage.py makemigrations
python manage.py migrate
```

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


## Passo 1 · A classe abstrata

`loja/models.py`

```python
class Pessoa(models.Model):
    """Herança de model: Pessoa NÃO vira tabela (abstract = True).
    Os campos descem para Cliente e Funcionario."""

    nome = models.CharField("Nome", max_length=100)
    email = models.EmailField("E-mail", blank=True)
    telefone = models.CharField("Telefone", max_length=20, blank=True)

    class Meta:
        abstract = True
        ordering = ["nome"]

    def __str__(self):
        return self.nome


class Cliente(Pessoa):
    cpf = models.CharField("CPF", max_length=14, unique=True)

    class Meta(Pessoa.Meta):
        verbose_name = "cliente"
        verbose_name_plural = "clientes"

    def __str__(self):  # polimorfismo: cada filha se apresenta do seu jeito
        return f"{self.nome} (cliente)"


class Funcionario(Pessoa):
    cargo = models.CharField("Cargo", max_length=50)

    class Meta(Pessoa.Meta):
        verbose_name = "funcionário"
        verbose_name_plural = "funcionários"

    def __str__(self):
        return f"{self.nome} - {self.cargo}"
```

- `abstract = True`: `Pessoa` **não vira tabela**. As colunas `nome`, `email` e `telefone` descem para
  `cliente` e `funcionario`.
- `class Meta(Pessoa.Meta)` herda também a ordenação.
- Cada filha **sobrescreve** `__str__`: a mesma mensagem (`str(objeto)`) responde de jeitos diferentes.

```powershell
python manage.py makemigrations
python manage.py migrate
```

Repare na migration: há tabela de `cliente` e de `funcionario`, mas não de `pessoa`.

## Passo 2 · O CRUD (do jeito repetitivo)

`loja/views.py`

```python
class ClienteLista(ListView):
    model = Cliente


class ClienteNovo(CreateView):
    model = Cliente
    fields = ["nome", "cpf", "email", "telefone"]
    success_url = reverse_lazy("cliente_lista")


class ClienteEditar(UpdateView):
    model = Cliente
    fields = ["nome", "cpf", "email", "telefone"]
    success_url = reverse_lazy("cliente_lista")


class ClienteExcluir(DeleteView):
    model = Cliente
    success_url = reverse_lazy("cliente_lista")
```

Faça o mesmo para `Funcionario`, as URLs e os três templates de cada um.

> **Repare no incômodo:** é a terceira vez que você escreve quase o mesmo código (categoria, cliente,
> funcionário). Guarde essa sensação: a Etapa 5 resolve isso com herança.

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 12 tests ... OK**.

## No seu projeto

- [ ] Uma classe abstrata com o que duas (ou mais) entidades do tema têm em comum.
- [ ] `__str__` diferente em cada filha.
- [ ] Explicar, num comentário, por que a mãe é abstrata e não uma tabela.
