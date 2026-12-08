import unittest
from decimal import Decimal

from estoque.regras import estoque_atual, pode_registrar_saida, preco_abaixo_do_custo
from estoque.validacoes import validar_quantidade, validar_valor_monetario


class ValorMonetarioTest(unittest.TestCase):
    def test_aceita_virgula_decimal(self):
        self.assertEqual(validar_valor_monetario("6,90", "preço"), Decimal("6.90"))

    def test_aceita_decimal_e_inteiro(self):
        self.assertEqual(validar_valor_monetario(Decimal("7.50")), Decimal("7.50"))
        self.assertEqual(validar_valor_monetario(5), Decimal("5"))

    def test_rejeita_texto(self):
        with self.assertRaises(ValueError):
            validar_valor_monetario("abc")

    def test_rejeita_zero_e_negativo(self):
        for valor in ("0", "-3,50", 0):
            with self.assertRaises(ValueError):
                validar_valor_monetario(valor)

    def test_rejeita_nan_e_infinito(self):
        for valor in ("NaN", "Infinity", float("inf")):
            with self.assertRaises(ValueError):
                validar_valor_monetario(valor)

    def test_rejeita_booleano(self):
        with self.assertRaises(TypeError):
            validar_valor_monetario(True)


class QuantidadeTest(unittest.TestCase):
    def test_aceita_inteiro_positivo(self):
        self.assertEqual(validar_quantidade(3), 3)

    def test_rejeita_zero_e_negativo(self):
        for q in (0, -2):
            with self.assertRaises(ValueError):
                validar_quantidade(q)

    def test_rejeita_decimal_texto_e_booleano(self):
        for q in (3.5, "3", True):
            with self.assertRaises(TypeError):
                validar_quantidade(q)

    def test_mensagem_de_erro_e_clara(self):
        with self.assertRaisesRegex(ValueError, "maior que zero"):
            validar_quantidade(0)


class RegrasUsamValidacaoTest(unittest.TestCase):
    def test_preco_abaixo_do_custo_aceita_texto_com_virgula(self):
        self.assertTrue(preco_abaixo_do_custo("7,50", "6,90"))

    def test_preco_invalido_gera_erro_em_vez_de_aviso(self):
        with self.assertRaises(ValueError):
            preco_abaixo_do_custo("7,50", "abc")

    def test_estoque_rejeita_quantidade_invalida(self):
        with self.assertRaises(ValueError):
            estoque_atual([("entrada", 0)])

    def test_saida_rejeita_quantidade_nao_inteira(self):
        with self.assertRaises(TypeError):
            pode_registrar_saida(10, 2.5)


if __name__ == "__main__":
    unittest.main()
