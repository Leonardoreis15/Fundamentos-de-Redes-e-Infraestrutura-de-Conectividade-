class Aluno_Academia:
    def __init__(self, nome, idade, peso, altura, mensalidade=120.00):
        self.nome = nome
        self.idade = idade
        self.peso = peso
        self.altura = altura
        self.mensalidade = mensalidade

    def calcular_imc(self):
        if self.altura > 0:
            imc = self.peso / (self.altura ** 2)
            return imc
        else:
            return 0

    def obter_valor_mensalidade(self):
        if self.idade < 18:
            valor_com_desconto = self.mensalidade * 0.90
            return valor_com_desconto
        else:
            return self.mensalidade

aluno_adulto = Aluno_Academia("Carlos", 25, 80, 1.80)
aluno_menor = Aluno_Academia("Maria", 16, 55, 1.65)

print("Informações de", aluno_adulto.nome, ":")
print("IMC:", aluno_adulto.calcular_imc())
print("Mensalidade: R$", aluno_adulto.obter_valor_mensalidade())

print("\n")

print("Informações de", aluno_menor.nome, ":")
print("IMC:", aluno_menor.calcular_imc())
print("Mensalidade: R$", aluno_menor.obter_valor_mensalidade())