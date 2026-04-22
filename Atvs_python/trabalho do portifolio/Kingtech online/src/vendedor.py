from pessoa import Pessoa

class Vendedor(Pessoa):
    def __init__(self, id_vendedor, matricula, nome, cpf, email):
        super().__init__(nome, cpf, email)
        self.id_vendedor = id_vendedor
        self.matricula = matricula

    def __str__(self):
        return f"Vendedor: {self.id_vendedor} - {self.nome}"