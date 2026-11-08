"""
Comando para encher o banco com dados de exemplo:

    python manage.py popular_loja

Um comando do Django também é uma classe que herda de BaseCommand
e sobrescreve handle(): herança e polimorfismo de novo.
"""
from datetime import date, timedelta
from decimal import Decimal

from django.core.management.base import BaseCommand

from loja.models import (
    AgendamentoEntrega, Categoria, Cliente, Fornecedor, Funcionario,
    ItemPedido, MovimentacaoEstoque, Pagamento, Pedido, Produto,
)


class Command(BaseCommand):
    help = "Cria dados de exemplo para a Loja do Campus (pode rodar mais de uma vez)."

    def handle(self, *args, **options):
        lanches, _ = Categoria.objects.get_or_create(nome="Lanches")
        papelaria, _ = Categoria.objects.get_or_create(nome="Papelaria")

        produtos = []
        for nome, categoria, preco in [
            ("Pão de queijo", lanches, "3.50"),
            ("Suco de caju", lanches, "5.00"),
            ("Caderno 10 matérias", papelaria, "24.90"),
            ("Caneta azul", papelaria, "2.50"),
        ]:
            produto, criado = Produto.objects.get_or_create(
                nome=nome, defaults={"categoria": categoria, "preco": Decimal(preco)}
            )
            if criado:
                MovimentacaoEstoque.objects.create(
                    produto=produto, tipo=MovimentacaoEstoque.ENTRADA, quantidade=50,
                    observacao="estoque inicial",
                )
            produtos.append(produto)

        ana, _ = Cliente.objects.get_or_create(cpf="111.111.111-11", defaults={"nome": "Ana Souza"})
        Cliente.objects.get_or_create(cpf="222.222.222-22", defaults={"nome": "Bruno Lima"})
        vendedor, _ = Funcionario.objects.get_or_create(nome="Carla Dias", defaults={"cargo": "Atendente"})
        Fornecedor.objects.get_or_create(
            cnpj="12.345.678/0001-90", defaults={"razao_social": "Distribuidora Pantanal Ltda."}
        )

        # TODO 2: se ainda não há pedido, crie um de exemplo: Pedido da Ana com o vendedor,
        #   dois ItemPedido (4 pães de queijo e 1 caderno), um Pagamento por PIX
        #   e um AgendamentoEntrega para o próximo dia útil

        self.stdout.write(self.style.SUCCESS("Loja populada: abra http://127.0.0.1:8000/"))
