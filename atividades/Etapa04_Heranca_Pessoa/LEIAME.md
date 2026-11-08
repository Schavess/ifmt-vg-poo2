# Etapa 04 · Herança: Pessoa, Cliente e Funcionário

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Herança e polimorfismo | Cap. 4, 5 e 10 | 1 aula | [`Etapa03_CRUD_com_Views_de_Classe`](../Etapa03_CRUD_com_Views_de_Classe) |

**Ao final desta etapa:** clientes e funcionários compartilham os campos de `Pessoa`.

## Antes de começar

Continue **no seu projeto** da etapa anterior. Se você se perdeu ou faltou, copie a pasta
[`ponto_de_partida`](ponto_de_partida): é a loja exatamente como termina a etapa anterior.

```powershell
cd ponto_de_partida
python manage.py migrate
python manage.py runserver
```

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

Se você está construindo a loja junto, copie o arquivo [`tests.py`](tests.py) desta pasta para
`loja/tests.py` do seu projeto e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 12 tests ... OK**.

## No seu projeto

- [ ] Uma classe abstrata com o que duas (ou mais) entidades do tema têm em comum.
- [ ] `__str__` diferente em cada filha.
- [ ] Explicar, num comentário, por que a mãe é abstrata e não uma tabela.
