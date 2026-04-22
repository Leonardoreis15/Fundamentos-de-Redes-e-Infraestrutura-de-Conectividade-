class Pessoa:
    def __init__(self, nome, idade, profissao):
        self.nome = nome
        self.idade = idade
        self.profissao = profissao
    
    def apresentar(self):
        print("Olá, meu nome é " + self.nome + ", tenho " + str(self.idade) + " anos e sou " + self.profissao + " ")

pessoa1 = Pessoa("João", 30, "Engenheiro")
pessoa2 = Pessoa("Maria", 25, "Designer")

pessoa1.apresentar()
pessoa2.apresentar()