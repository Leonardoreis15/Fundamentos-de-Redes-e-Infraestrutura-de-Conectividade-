class Livro:
    def __init__(self, nome, qtdPaginas, autor, preco):
        self.nome = nome
        self.qtdPaginas = qtdPaginas
        self.autor = autor
        self.preco = preco

    def getPreco(self):
        return self.preco
    
    def setPreco(self, novoPreco):
        self.preco = novoPreco

meu_livro = Livro("A Lenda de Korra", 500, "Bryan Konietzko", 80)
print("Preço inicial:", meu_livro.getPreco())

meu_livro.setPreco(90)
print("Novo preço:", meu_livro.getPreco())