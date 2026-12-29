import unittest
from telefone import Cadastro


class TesteCadastro(unittest.TestCase):
    def setUp(self):
        self.cadastro = Cadastro()
        self.cadastro.adicionar("alice", "111")
        self.cadastro.adicionar("bruno", "222")

    def test_numero_anterior_permanece_ate_confirmacao(self):
        self.cadastro.solicitar("alice", "alice", "333")
        self.assertEqual(self.cadastro.contas["alice"], "111")
        self.cadastro.confirmar("alice", "alice", "123456")
        self.assertEqual(self.cadastro.contas["alice"], "333")

    def test_nao_altera_conta_de_outra_pessoa(self):
        with self.assertRaises(PermissionError):
            self.cadastro.solicitar("alice", "bruno", "333")
        self.assertEqual(self.cadastro.contas["bruno"], "222")

    def test_codigo_invalido_nao_confirma(self):
        self.cadastro.solicitar("alice", "alice", "333")
        with self.assertRaises(ValueError):
            self.cadastro.confirmar("alice", "alice", "000000")
        self.assertEqual(self.cadastro.contas["alice"], "111")


if __name__ == "__main__":
    unittest.main()
