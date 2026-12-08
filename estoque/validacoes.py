"""Validação de entradas das regras de negócio (RF01, RF03).

Módulo sem dependência de framework ou banco de dados: a interface e o
servidor chamam estas funções antes de aplicar qualquer regra.
"""
from decimal import Decimal, InvalidOperation


def validar_valor_monetario(valor, campo: str = "valor") -> Decimal:
    """Converte para Decimal e exige um valor finito maior que zero.

    Aceita vírgula decimal ("6,90"). Rejeita bool, texto, NaN e infinito.
    """
    if isinstance(valor, bool):
        raise TypeError(f"O campo {campo} deve ser um número.")
    if isinstance(valor, str):
        valor = valor.strip().replace(",", ".")
    try:
        numero = Decimal(str(valor))
    except InvalidOperation:
        raise ValueError(f"O campo {campo} deve ser um número válido.") from None
    if not numero.is_finite():
        raise ValueError(f"O campo {campo} deve ser um número válido.")
    if numero <= 0:
        raise ValueError(f"O campo {campo} precisa ser maior que zero.")
    return numero


def validar_quantidade(quantidade) -> int:
    """Exige um número inteiro maior que zero (rejeita bool e decimais)."""
    if isinstance(quantidade, bool) or not isinstance(quantidade, int):
        raise TypeError("A quantidade deve ser um número inteiro.")
    if quantidade <= 0:
        raise ValueError("A quantidade precisa ser maior que zero.")
    return quantidade
