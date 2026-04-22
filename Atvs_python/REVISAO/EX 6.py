class Funcionario:
    def __init__(self, nome, salario):
        self.nome = nome
        self.salario = salario
    
    def aumentarSalario(self, porcentualDeAumento):
        self.salario = self.salario * (1 + porcentualDeAumento / 100)

harry = Funcionario("Harry", 25000)
print("Salário inicial de Harry:", harry.salario)

harry.aumentarSalario(10)
print("Salário de Harry após aumento:", harry.salario)