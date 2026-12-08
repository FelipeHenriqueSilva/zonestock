"""Regras de negócio do MVP, sem dependência de framework.

Ficam isoladas da interface e do banco para poderem ser testadas sozinhas.
A validação das entradas está em estoque/validacoes.py.
"""
from decimal import Decimal

from .validacoes import validar_quantidade, validar_valor_monetario

ENTRADA = "entrada"
SAIDA = "saida"


def margem_unitaria(custo, preco) -> Decimal:
    """Lucro por unidade (preço de venda menos custo de compra)."""
    return validar_valor_monetario(preco, "preço") - validar_valor_monetario(custo, "custo")


def preco_abaixo_do_custo(custo, preco) -> bool:
    """RF04: True quando o preço de venda é menor que o custo."""
    return validar_valor_monetario(preco, "preço") < validar_valor_monetario(custo, "custo")


def estoque_atual(movimentacoes) -> int:
    """Estoque = soma das entradas menos a soma das saídas.

    Cada movimentação é um par (tipo, quantidade).
    """
    total = 0
    for tipo, quantidade in movimentacoes:
        if tipo not in (ENTRADA, SAIDA):
            raise ValueError(f"Tipo de movimentação inválido: {tipo}")
        quantidade = validar_quantidade(quantidade)
        total += quantidade if tipo == ENTRADA else -quantidade
    return total


def pode_registrar_saida(estoque: int, quantidade: int) -> bool:
    """RF03: quantidade deve ser maior que zero e não superar o estoque."""
    if isinstance(quantidade, bool) or not isinstance(quantidade, int):
        raise TypeError("A quantidade deve ser um número inteiro.")
    return 0 < quantidade <= estoque
