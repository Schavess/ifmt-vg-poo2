"""
Testes da Loja do Campus. Rode com:

    python manage.py test

Cada etapa acrescenta os seus testes. Tudo OK = a etapa está pronta.
"""
from decimal import Decimal

from django.db.models import ProtectedError
from django.test import TestCase
from django.urls import reverse

from .models import Categoria, Produto
from .models import Cliente, Funcionario, Pessoa
from .models import Fornecedor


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
        dados["estoque"] = 3
        resposta = self.client.post(reverse("produto_novo"), dados)
        self.assertRedirects(resposta, reverse("produto_lista"))
        self.assertTrue(Produto.objects.filter(nome="Suco").exists())

    def test_preco_zero_e_recusado(self):
        dados = {"nome": "Grátis", "categoria": self.lanches.pk, "preco": "0"}
        dados["estoque"] = 1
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
