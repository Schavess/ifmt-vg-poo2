# Atividades: a Loja do Campus em 10 etapas

Um CRUD com **10 models**, construído passo a passo, do **diagrama UML** à **entrega final**. A loja é o exemplo resolvido; a cada etapa, você aplica o mesmo passo no **projeto do seu grupo** (a seção "No seu projeto" de cada `LEIAME.md` é o que vale nota).

| Etapa | O que se constrói | Conceito de OO | Testes |
|---|---|---|---|
| [01](Etapa01_UML_e_Projeto) | Enunciado, diagrama UML e projeto Django | abstração | 1 |
| [02](Etapa02_Categoria_e_Produto) | `Categoria` e `Produto`, migrations e admin | abstração e associação | 4 |
| [03](Etapa03_CRUD_com_Views_de_Classe) | CRUD com views de classe e templates | herança (views do Django) | 8 |
| [04](Etapa04_Heranca_Pessoa) | `Pessoa` abstrata, `Cliente` e `Funcionario` | herança e polimorfismo | 12 |
| [05](Etapa05_Classe_Base_e_Fornecedor) | Classe base da turma e `Fornecedor` | herança de views | 14 |
| [06](Etapa06_Pedido_e_Itens) | `Pedido` e `ItemPedido` com formset | composição | 18 |
| [07](Etapa07_Estoque_e_save) | `MovimentacaoEstoque` com `save()` | polimorfismo e regra de negócio | 22 |
| [08](Etapa08_Pagamentos_Polimorfismo) | `Pagamento`: Pix, cartão e boleto | polimorfismo e classe abstrata | 26 |
| [09](Etapa09_Entrega_e_Encapsulamento) | `AgendamentoEntrega` | encapsulamento | 30 |
| [10](Etapa10_Entrega_Final) | Dados de exemplo, testes e entrega | integração | 32 |

## O que tem em cada etapa

```
EtapaNN_Tema/
├── LEIAME.md          ← leia primeiro: o passo a passo, com o código
├── tests.py           ← os testes da loja até esta etapa
└── ponto_de_partida/  ← a loja como termina a etapa anterior (para quem se perdeu)
```

## Como rodar uma etapa

Com o ambiente virtual da raiz ativado (veja o README principal):

```powershell
cd atividades\Etapa06_Pedido_e_Itens\ponto_de_partida
python manage.py migrate
python manage.py runserver
```

Ou abra o `manage.py` da pasta e escolha **"Django: runserver (manage.py aberto)"** no VS Code.
