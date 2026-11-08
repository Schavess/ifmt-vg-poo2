# Etapa 09 · Entrega e encapsulamento

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Encapsulamento | Cap. 2 e 11 | 1 aula | [`Etapa08_Pagamentos_Polimorfismo`](../Etapa08_Pagamentos_Polimorfismo) |

**Ao final desta etapa:** a entrega é agendada com regras de data, e a lista mostra o que está atrasado.

## Mão na massa: complete o molde

A pasta `molde` é a loja pronta até a etapa anterior, mais os arquivos novos desta etapa,
com **lacunas marcadas `# TODO`** para você completar.
Já fez a etapa anterior no seu próprio projeto? Pode continuar nele: procure no `molde` os mesmos
`# TODO` e faça igual no seu.

**Como trabalhar**

1. Abra a **pasta do repositório** no VS Code e ative o `.venv` da raiz (o README explica como criar,
   é uma vez só). Depois entre no molde pelo terminal:

   ```powershell
   cd atividades\Etapa09_Entrega_e_Encapsulamento\molde
   ```

2. Ache as lacunas com **Ctrl+Shift+F**, digitando `TODO` e, em *files to include*, `Etapa09_Entrega_e_Encapsulamento`.
   Faça **na ordem**: TODO 1, depois 2... O comentário diz o que escrever; troque a linha de
   placeholder (`pass`, `return valor`...) pelo seu código.
3. Depois de cada TODO, rode os testes **só desta etapa** e veja quais já passam:

   ```powershell
   python manage.py test loja.tests.Etapa09EntregaTest
   ```

   `FAIL` ou `ERROR` não é bronca: é a lista do que falta. Leia a última linha do erro primeiro.
4. No fim, rode `python manage.py test` (todas as etapas) e abra no navegador com
   `python manage.py migrate` e `python manage.py runserver`.

**As lacunas desta etapa**

| Lacuna | Arquivo | O que fazer | Como saber se deu certo |
|---|---|---|---|
| TODO 1 | `loja/models.py` | Encapsulamento: as regras da data moram no clean(self) | `test_data_no_passado_e_recusada`, `test_domingo_e_recusado` |
| TODO 2 | `loja/models.py` | Crie a propriedade só de leitura atrasado | `test_propriedades_calculadas` |
| TODO 3 | `loja/models.py` | Crie a propriedade dias_para_entrega | `test_propriedades_calculadas` |
| TODO 4 | `loja/views.py` | Concluir a entrega | `test_agenda_e_conclui_pela_tela` |

Terminados os TODO do `models.py`, crie a tabela no banco (sem isso os testes dão *no such table*):

```powershell
python manage.py makemigrations
python manage.py migrate
```

> Travou? Os passos abaixo explicam cada parte com o código comentado. Tente primeiro; leia quando precisar.


## Passo 1 · O model

`loja/models.py`

```python
class AgendamentoEntrega(models.Model):
    """Encapsulamento: as regras da data ficam no clean(), e o que é calculado
    vira @property (lê como atributo, mas ninguém consegue atribuir)."""

    MANHA = "M"
    TARDE = "T"
    TURNOS = [(MANHA, "Manhã"), (TARDE, "Tarde")]

    pedido = models.OneToOneField(Pedido, on_delete=models.CASCADE, related_name="entrega")
    data = models.DateField("Data da entrega")
    turno = models.CharField("Turno", max_length=1, choices=TURNOS, default=MANHA)
    endereco = models.CharField("Endereço", max_length=200)
    entregue_em = models.DateField("Entregue em", null=True, blank=True)

    class Meta:
        ordering = ["data"]
        verbose_name = "agendamento de entrega"
        verbose_name_plural = "agendamentos de entrega"

    def __str__(self):
        return f"Entrega do pedido #{self.pedido_id} em {self.data:%d/%m/%Y}"

    def clean(self):
        if self.data and self.entregue_em is None:
            if self.data < date.today():
                raise ValidationError("A entrega não pode ser marcada no passado.")
            if self.data.weekday() == 6:  # 6 = domingo
                raise ValidationError("Não entregamos aos domingos.")

    @property
    def atrasado(self):
        return self.entregue_em is None and self.data < date.today()

    @property
    def dias_para_entrega(self):
        return (self.data - date.today()).days
```

- As regras da data ficam **dentro** da classe (`clean`): nenhuma tela consegue agendar no passado.
- `@property` transforma um método em "atributo calculado": `entrega.atrasado`, sem parênteses. Como não
  tem *setter*, ninguém consegue fazer `entrega.atrasado = False`.

## Passo 2 · Uma ação que não é CRUD

`loja/views.py`

```python
class EntregaConcluir(View):
    """Ação que não é CRUD, como o "finalizar" do app de tarefas."""

    def post(self, request, pk):
        entrega = get_object_or_404(AgendamentoEntrega, pk=pk)
        entrega.entregue_em = date.today()
        entrega.save(update_fields=["entregue_em"])
        return redirect("entrega_lista")
```

É o mesmo padrão do "finalizar" do app de tarefas: uma `View` com um método só, que muda um campo e
redireciona. Usamos `POST` porque a ação **muda** dados.

## Confira

O `molde` já vem com o `tests.py` desta etapa. Se você está no seu próprio projeto, copie o arquivo
[`tests.py`](tests.py) desta pasta para `loja/tests.py` e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 30 tests ... OK**.

## No seu projeto

- [ ] Pelo menos uma regra em `clean()` e uma `@property` calculada.
- [ ] Uma ação que não é CRUD (concluir, cancelar, aprovar...).
