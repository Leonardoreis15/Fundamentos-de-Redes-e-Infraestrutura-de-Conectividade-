class Funcionario:
    def __init__(self, nome, sobrenome, horas_trabalhadas, valor_hora):
        self.nome = nome
        self.sobrenome = sobrenome
        self.horas_trabalhadas = horas_trabalhadas
        self.valor_hora = valor_hora

    
    def nomecompleto(self):
        print(f"Nome completo: {self.nome} {self.sobrenome}")
        

    
    def calcularsalario (self):
        salario = self.horas_trabalhadas * self.valor_hora
        print(f"Salario mensal:R$ {salario}")

    
    def incrementarhoras(self,horas_adicionais):
        self.horas_trabalhadas = self.horas_trabalhadas + horas_adicionais
        print(f"Horas de trabalho : {self.horas_trabalhadas}")


funcionario1 = Funcionario("João ", " Silva", 160, 25.00)

funcionario1.nomecompleto()
funcionario1.incrementarhoras(20)
funcionario1.calcularsalario()



