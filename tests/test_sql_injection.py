import unittest

from examples.sql_injection.lab import buscar_seguro, buscar_vulneravel, criar_banco


class SqlInjectionLabTest(unittest.TestCase):
    def setUp(self) -> None:
        self.conexao = criar_banco()

    def tearDown(self) -> None:
        self.conexao.close()

    def test_consulta_vulneravel_expoe_registros(self) -> None:
        resultado = buscar_vulneravel(self.conexao, "' OR '1'='1")
        self.assertEqual(len(resultado), 3)

    def test_consulta_parametrizada_bloqueia_injecao(self) -> None:
        resultado = buscar_seguro(self.conexao, "' OR '1'='1")
        self.assertEqual(resultado, [])

    def test_consulta_parametrizada_encontra_usuario_legitimo(self) -> None:
        resultado = buscar_seguro(self.conexao, "ana")
        self.assertEqual(len(resultado), 1)
        self.assertEqual(resultado[0][1], "ana")

    def test_consulta_parametrizada_nao_encontra_usuario_inexistente(self) -> None:
        self.assertEqual(buscar_seguro(self.conexao, "ninguem"), [])


if __name__ == "__main__":
    unittest.main()
