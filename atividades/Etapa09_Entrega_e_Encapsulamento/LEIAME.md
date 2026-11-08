# Etapa 09 · Entrega e encapsulamento

| Conceito de OO | Apostila | Tempo sugerido | Etapa anterior |
|---|---|---|---|
| Encapsulamento | Cap. 2 e 11 | 1 aula | [`Etapa08_Pagamentos_Polimorfismo`](../Etapa08_Pagamentos_Polimorfismo) |

**Ao final desta etapa:** a entrega é agendada com regras de data, e a lista mostra o que está atrasado.

## Antes de começar

Continue **no seu projeto** da etapa anterior. Se você se perdeu ou faltou, copie a pasta
[`ponto_de_partida`](ponto_de_partida): é a loja exatamente como termina a etapa anterior.

```powershell
cd ponto_de_partida
python manage.py migrate
python manage.py runserver
```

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

Se você está construindo a loja junto, copie o arquivo [`tests.py`](tests.py) desta pasta para
`loja/tests.py` do seu projeto e rode:

```powershell
python manage.py makemigrations --check   # "No changes detected": migrations em dia
python manage.py test                     # tudo OK = etapa pronta
```

O resultado esperado é **Ran 30 tests ... OK**.

## No seu projeto

- [ ] Pelo menos uma regra em `clean()` e uma `@property` calculada.
- [ ] Uma ação que não é CRUD (concluir, cancelar, aprovar...).
