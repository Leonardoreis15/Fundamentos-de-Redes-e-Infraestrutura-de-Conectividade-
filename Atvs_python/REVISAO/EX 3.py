class Produto:
    def __init__(self, nome, preco, estoque):
        self.nome = nome
        self.preco = preco
        self.estoque = estoque
    
    def vender(self, qtd):
        if self.estoque >= qtd:
            self.estoque = self.estoque - qtd
            print(str(qtd) + " unidades de " + self.nome + " vendidas. Estoque atual: " + str(self.estoque))
        else:
            print("Estoque insuficiente para a venda de " + self.nome)
    
    def repor(self, qtd):
        self.estoque = self.estoque + qtd
        print(str(qtd) + " unidades de " + self.nome + " repostas. Estoque atual: " + str(self.estoque))

produto1 = Produto("Notebook", 2500, 10)
produto1.vender(3)
produto1.repor(5)
produto1.vender(15)