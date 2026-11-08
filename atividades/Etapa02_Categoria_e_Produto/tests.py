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
