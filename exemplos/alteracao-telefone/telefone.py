"""Exercício fictício em memória; não usar para autenticação ou produção."""


class Cadastro:
    def __init__(self):
        self.contas = {}
        self.pendentes = {}

    def adicionar(self, conta, telefone):
        self.contas[conta] = telefone

    def solicitar(self, ator, conta, novo_telefone):
        # Neste exercício, o chamador informa o ator; não há login real.
        if ator != conta or conta not in self.contas:
            raise PermissionError("Operação não autorizada")
        if not novo_telefone.strip():
            raise ValueError("Telefone obrigatório")
        self.pendentes[conta] = novo_telefone

    def confirmar(self, ator, conta, codigo):
        if ator != conta or conta not in self.contas:
            raise PermissionError("Operação não autorizada")
        if conta not in self.pendentes or codigo != "123456":
            raise ValueError("Confirmação inválida")
        self.contas[conta] = self.pendentes.pop(conta)
