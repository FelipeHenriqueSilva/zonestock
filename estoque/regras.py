"""Regras de negócio do MVP, sem dependência de framework.

Ficam isoladas da interface e do banco para poderem ser testadas sozinhas.
"""
from decimal import Decimal

ENTRADA = "entrada"
SAIDA = "saida"


def margem_unitaria(custo: Decimal, preco: Decimal) -> Decimal:
    """Lucro por unidade (preço de venda menos custo de compra)."""
    return Decimal(preco) - Decimal(custo)


def preco_abaixo_do_custo(custo: Decimal, preco: Decimal) -> bool:
    """RF04: True quando o preço de venda é menor que o custo."""
    return Decimal(preco) < Decimal(custo)


def estoque_atual(movimentacoes) -> int:
    """Estoque = soma das entradas menos a soma das saídas.

    Cada movimentação é um par (tipo, quantidade).
    """
    total = 0
    for tipo, quantidade in movimentacoes:
        if tipo == ENTRADA:
            total += quantidade
        elif tipo == SAIDA:
            total -= quantidade
        else:
            raise ValueError(f"Tipo de movimentação inválido: {tipo}")
    return total


def pode_registrar_saida(estoque: int, quantidade: int) -> bool:
    """RF03: quantidade deve ser maior que zero e não superar o estoque."""
    return 0 < quantidade <= estoque
