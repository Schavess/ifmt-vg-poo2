"""
Testes da Loja do Campus. Rode com:

    python manage.py test

Cada etapa acrescenta os seus testes. Tudo OK = a etapa está pronta.
"""
from django.test import TestCase
from django.urls import reverse


class Etapa01ProjetoTest(TestCase):
    def test_pagina_inicial_abre(self):
        resposta = self.client.get(reverse("home"))
        self.assertEqual(resposta.status_code, 200)
        self.assertContains(resposta, "Loja do Campus")
