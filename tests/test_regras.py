import unittest
from decimal import Decimal

from estoque.regras import (
    ENTRADA,
    SAIDA,
    estoque_atual,
    margem_unitaria,
    pode_registrar_saida,
    preco_abaixo_do_custo,
)


class PrecoAbaixoDoCustoTest(unittest.TestCase):
    def test_avisa_quando_preco_menor_que_custo(self):
        self.assertTrue(preco_abaixo_do_custo(Decimal("7.50"), Decimal("6.90")))

    def test_nao_avisa_quando_preco_igual_ou_maior(self):
        self.assertFalse(preco_abaixo_do_custo(Decimal("7.50"), Decimal("7.50")))
        self.assertFalse(preco_abaixo_do_custo(Decimal("3.20"), Decimal("4.50")))

    def test_margem_pode_ser_negativa(self):
        self.assertEqual(margem_unitaria(Decimal("7.50"), Decimal("6.90")), Decimal("-0.60"))


class EstoqueTest(unittest.TestCase):
    def test_estoque_e_entradas_menos_saidas(self):
        movs = [(ENTRADA, 10), (SAIDA, 3), (ENTRADA, 5)]
        self.assertEqual(estoque_atual(movs), 12)

    def test_sem_movimentacoes_estoque_zero(self):
        self.assertEqual(estoque_atual([]), 0)

    def test_tipo_invalido_gera_erro(self):
        with self.assertRaises(ValueError):
            estoque_atual([("ajuste", 1)])

    def test_saida_nao_pode_superar_estoque(self):
        self.assertTrue(pode_registrar_saida(10, 3))
        self.assertTrue(pode_registrar_saida(10, 10))
        self.assertFalse(pode_registrar_saida(10, 11))

    def test_saida_exige_quantidade_positiva(self):
        self.assertFalse(pode_registrar_saida(10, 0))
        self.assertFalse(pode_registrar_saida(10, -2))


if __name__ == "__main__":
    unittest.main()
