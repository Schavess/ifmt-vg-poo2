"""
Testes da Loja do Campus. Rode com:

    python manage.py test

Cada etapa acrescenta os seus testes. Tudo OK = a etapa está pronta.
"""
from datetime import date, timedelta
from decimal import Decimal

from django.core.exceptions import ValidationError
from django.core.management import call_command
from django.db.models import ProtectedError
from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Produto
from .models import Cliente, Funcionario, Pessoa
from .models import Fornecedor
from .models import ItemPedido, Pedido
from .models import MovimentacaoEstoque
from .models import Pagamento
from .pagamentos import Boleto, Cartao, Pix
from .models import AgendamentoEntrega


class Etapa01ProjetoTest(TestCase):
    def test_pagina_inicial_abre(self):
        resposta = self.client.get(reverse("home"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Loja do Campus")


class Etapa02ModelsTest(TestCase):
    def setUp(self):
        self.lanches = Categoria.objects.create(nome="Lanches")
        self.pao = Produto.objects.create(
            nome="Pão de queijo", categoria=self.lanches, preco=Decimal("3.50"), estoque=10
        )

    def test_str_da_categoria_e_do_produto(self):
        self.assertEqual(str(self.lanches), "Lanches")
        self.assertEqual(str(self.pao), "Pão de queijo (R$ 3.50)")

    def test_associacao_pela_categoria(self):
        self.assertEqual(list(self.lanches.produtos.all()), [self.pao])

    def test_nao_apaga_categoria_com_produto(self):
        with self.assertRaises(ProtectedError):
            self.lanches.delete()


class Etapa03CrudTest(TestCase):
    def setUp(self):
        self.lanches = Categoria.objects.create(nome="Lanches")

    def test_listas_abrem(self):
        for rota in ["categoria_lista", "produto_lista", "categoria_novo", "produto_novo"]:
            self.assertEqual(self.client.get(reverse(rota)).status_code, 200, rota)

    def test_cria_produto_pelo_formulario(self):
        dados = {"nome": "Suco", "categoria": self.lanches.pk, "preco": "5.00"}
        resposta = self.client.post(reverse("produto_novo"), dados)
        self.assertRedirects(resposta, reverse("produto_lista"))
        self.assertTrue(Produto.objects.filter(nome="Suco").exists())

    def test_preco_zero_e_recusado(self):
        dados = {"nome": "Grátis", "categoria": self.lanches.pk, "preco": "0"}
        resposta = self.client.post(reverse("produto_novo"), dados)
        self.assertEqual(resposta.status_code, 200)  # voltou para o formulário
        self.assertContains(resposta, "maior que zero")

    def test_busca_por_nome(self):
        Produto.objects.create(nome="Suco", categoria=self.lanches, preco=5)
        Produto.objects.create(nome="Bolo", categoria=self.lanches, preco=7)
        resposta = self.client.get(reverse("produto_lista"), {"q": "suc"})
        self.assertContains(resposta, "Suco")
        self.assertNotContains(resposta, "Bolo")


class Etapa04HerancaTest(TestCase):
    def test_pessoa_e_abstrata(self):
        self.assertTrue(Pessoa._meta.abstract)

    def test_cada_filha_se_apresenta_do_seu_jeito(self):
        cliente = Cliente.objects.create(nome="Ana", cpf="111")
        func = Funcionario.objects.create(nome="Carla", cargo="Atendente")
        self.assertEqual(str(cliente), "Ana (cliente)")
        self.assertEqual(str(func), "Carla - Atendente")

    def test_campos_herdados_de_pessoa(self):
        nomes = [campo.name for campo in Cliente._meta.get_fields()]
        for campo in ["nome", "email", "telefone", "cpf"]:
            self.assertIn(campo, nomes)

    def test_crud_de_cliente(self):
        resposta = self.client.post(reverse("cliente_novo"), {"nome": "Bia", "cpf": "222"})
        self.assertRedirects(resposta, reverse("cliente_lista"))
        self.assertContains(self.client.get(reverse("cliente_lista")), "Bia (cliente)")


class Etapa05ClasseBaseTest(TestCase):
    def test_listas_genericas_abrem(self):
        for rota in ["cliente_lista", "funcionario_lista", "fornecedor_lista"]:
            self.assertEqual(self.client.get(reverse(rota)).status_code, 200, rota)

    def test_fornecedor_usa_a_classe_base(self):
        from .views import CrudMixin, FornecedorNovo
        self.assertTrue(issubclass(FornecedorNovo, CrudMixin))
        resposta = self.client.post(
            reverse("fornecedor_novo"), {"razao_social": "Distribuidora MT", "cnpj": "12.345", "contato": ""}
        )
        self.assertRedirects(resposta, reverse("fornecedor_lista"))
        self.assertEqual(Fornecedor.objects.count(), 1)


class Etapa06ComposicaoTest(TestCase):
    def setUp(self):
        cat = Categoria.objects.create(nome="Lanches")
        self.pao = Produto.objects.create(nome="Pão", categoria=cat, preco=Decimal("3.50"), estoque=10)
        self.suco = Produto.objects.create(nome="Suco", categoria=cat, preco=Decimal("5.00"), estoque=10)
        self.ana = Cliente.objects.create(nome="Ana", cpf="111")

    def test_total_soma_os_itens(self):
        pedido = Pedido.objects.create(cliente=self.ana)
        ItemPedido.objects.create(pedido=pedido, produto=self.pao, quantidade=2)
        ItemPedido.objects.create(pedido=pedido, produto=self.suco, quantidade=1)
        self.assertEqual(pedido.total(), Decimal("12.00"))

    def test_preco_fica_congelado_no_item(self):
        pedido = Pedido.objects.create(cliente=self.ana)
        item = ItemPedido.objects.create(pedido=pedido, produto=self.pao, quantidade=1)
        self.pao.preco = Decimal("9.99")
        self.pao.save()
        item.refresh_from_db()
        self.assertEqual(item.preco_unitario, Decimal("3.50"))

    def test_apagar_pedido_apaga_os_itens(self):
        pedido = Pedido.objects.create(cliente=self.ana)
        ItemPedido.objects.create(pedido=pedido, produto=self.pao, quantidade=1)
        pedido.delete()
        self.assertEqual(ItemPedido.objects.count(), 0)

    def test_cria_pedido_com_itens_pelo_formulario(self):
        dados = {
            "cliente": self.ana.pk, "vendedor": "",
            "itens-TOTAL_FORMS": "3", "itens-INITIAL_FORMS": "0",
            "itens-MIN_NUM_FORMS": "1", "itens-MAX_NUM_FORMS": "1000",
            "itens-0-produto": self.pao.pk, "itens-0-quantidade": "2",
            "itens-1-produto": "", "itens-1-quantidade": "1",  # linha vazia, como o navegador manda
            "itens-2-produto": "", "itens-2-quantidade": "1",
        }
        resposta = self.client.post(reverse("pedido_novo"), dados)
        pedido = Pedido.objects.get()
        self.assertRedirects(resposta, reverse("pedido_detalhe", args=[pedido.pk]))
        self.assertEqual(pedido.total(), Decimal("7.00"))


class Etapa07EstoqueTest(TestCase):
    def setUp(self):
        cat = Categoria.objects.create(nome="Lanches")
        self.pao = Produto.objects.create(nome="Pão", categoria=cat, preco=3, estoque=5)

    def test_entrada_aumenta_o_estoque(self):
        MovimentacaoEstoque.objects.create(produto=self.pao, tipo="E", quantidade=10)
        self.pao.refresh_from_db()
        self.assertEqual(self.pao.estoque, 15)

    def test_saida_diminui_o_estoque(self):
        MovimentacaoEstoque.objects.create(produto=self.pao, tipo="S", quantidade=2)
        self.pao.refresh_from_db()
        self.assertEqual(self.pao.estoque, 3)

    def test_saida_maior_que_o_estoque_e_recusada(self):
        with self.assertRaises(ValidationError):
            MovimentacaoEstoque.objects.create(produto=self.pao, tipo="S", quantidade=99)
        self.pao.refresh_from_db()
        self.assertEqual(self.pao.estoque, 5)  # nada mudou
        self.assertEqual(MovimentacaoEstoque.objects.count(), 0)

    def test_formulario_mostra_o_erro(self):
        resposta = self.client.post(
            reverse("movimentacao_novo"), {"produto": self.pao.pk, "tipo": "S", "quantidade": 99}
        )
        self.assertContains(resposta, "Estoque insuficiente")


class Etapa08PagamentoTest(TestCase):
    def setUp(self):
        cat = Categoria.objects.create(nome="Papelaria")
        caderno = Produto.objects.create(nome="Caderno", categoria=cat, preco=Decimal("100.00"))
        self.pedido = Pedido.objects.create(cliente=Cliente.objects.create(nome="Ana", cpf="1"))
        ItemPedido.objects.create(pedido=self.pedido, produto=caderno, quantidade=1)

    def test_cada_forma_calcula_do_seu_jeito(self):
        cem = Decimal("100.00")
        self.assertEqual(Pix().valor_final(cem), Decimal("95.00"))
        self.assertEqual(Cartao(3).valor_final(cem), Decimal("100.00"))
        self.assertEqual(Cartao(6).valor_final(cem), Decimal("105.00"))
        self.assertEqual(Boleto().valor_final(cem), Decimal("103.50"))

    def test_pagamento_grava_o_valor_e_fecha_o_pedido(self):
        Pagamento.objects.create(pedido=self.pedido, forma=Pagamento.PIX)
        self.pedido.refresh_from_db()
        self.assertEqual(self.pedido.pagamento.valor, Decimal("95.00"))
        self.assertEqual(self.pedido.status, Pedido.PAGO)

    def test_pix_nao_parcela(self):
        resposta = self.client.post(
            reverse("pagamento_novo", args=[self.pedido.pk]), {"forma": "PIX", "parcelas": 3}
        )
        self.assertContains(resposta, "Só o cartão aceita parcelamento")

    def test_paga_pelo_formulario(self):
        resposta = self.client.post(
            reverse("pagamento_novo", args=[self.pedido.pk]), {"forma": "CARTAO", "parcelas": 6}
        )
        self.assertRedirects(resposta, reverse("pedido_detalhe", args=[self.pedido.pk]))
        self.assertEqual(Pagamento.objects.get().valor, Decimal("105.00"))


class Etapa09EntregaTest(TestCase):
    def setUp(self):
        self.pedido = Pedido.objects.create(cliente=Cliente.objects.create(nome="Ana", cpf="1"))

    def proximo_dia_util(self):
        dia = date.today() + timedelta(days=1)
        return dia + timedelta(days=1) if dia.weekday() == 6 else dia

    def test_data_no_passado_e_recusada(self):
        entrega = AgendamentoEntrega(pedido=self.pedido, data=date.today() - timedelta(days=1), endereco="x")
        with self.assertRaises(ValidationError):
            entrega.full_clean()

    def test_domingo_e_recusado(self):
        dia = date.today() + timedelta(days=1)
        while dia.weekday() != 6:
            dia += timedelta(days=1)
        entrega = AgendamentoEntrega(pedido=self.pedido, data=dia, endereco="x")
        with self.assertRaises(ValidationError):
            entrega.full_clean()

    def test_propriedades_calculadas(self):
        entrega = AgendamentoEntrega(pedido=self.pedido, data=date.today() - timedelta(days=2), endereco="x")
        self.assertTrue(entrega.atrasado)
        self.assertEqual(entrega.dias_para_entrega, -2)
        with self.assertRaises(AttributeError):
            entrega.atrasado = False  # @property sem setter: só leitura

    def test_agenda_e_conclui_pela_tela(self):
        dia = self.proximo_dia_util()
        resposta = self.client.post(
            reverse("entrega_novo", args=[self.pedido.pk]),
            {"data": dia.isoformat(), "turno": "M", "endereco": "IFMT VG"},
        )
        self.assertRedirects(resposta, reverse("pedido_detalhe", args=[self.pedido.pk]))
        entrega = AgendamentoEntrega.objects.get()
        self.client.post(reverse("entrega_concluir", args=[entrega.pk]))
        entrega.refresh_from_db()
        self.assertEqual(entrega.entregue_em, date.today())


class Etapa10EntregaFinalTest(TestCase):
    def test_comando_popular_loja(self):
        call_command("popular_loja", verbosity=0)
        call_command("popular_loja", verbosity=0)  # rodar duas vezes não duplica
        self.assertEqual(Produto.objects.count(), 4)
        self.assertEqual(Pedido.objects.count(), 1)
        self.assertEqual(Pedido.objects.get().status, Pedido.PAGO)

    def test_todas_as_paginas_abrem_com_dados(self):
        call_command("popular_loja", verbosity=0)
        pedido = Pedido.objects.get()
        produto = Produto.objects.first()
        rotas = [
            reverse("home"), reverse("categoria_lista"), reverse("produto_lista"),
            reverse("produto_detalhe", args=[produto.pk]), reverse("cliente_lista"),
            reverse("funcionario_lista"), reverse("fornecedor_lista"), reverse("pedido_lista"),
            reverse("pedido_detalhe", args=[pedido.pk]), reverse("movimentacao_lista"),
            reverse("entrega_lista"),
        ]
        for rota in rotas:
            self.assertEqual(self.client.get(rota).status_code, 200, rota)
