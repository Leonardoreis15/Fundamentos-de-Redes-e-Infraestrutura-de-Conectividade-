class Livro:
    def __init__(self, nome, autor, editora, paginas):
        self.nome = nome
        self.autor = autor
        self.editora = editora
        self.paginas = paginas
    
    def alterar_editora(self, nova_editora):
        self.editora = nova_editora
        print(f"Editora alterada para: {self.editora}")    
        

    def listar_qtde_paginas(self):
        print(f"Total de páginas: {self.paginas}")


meu_livro = Livro("O Senhor dos Anéis", "J.R.R. Tolkien", "Editora Martins Fontes", 1200)

meu_livro.alterar_editora("Nova Editora")
meu_livro.listar_qtde_paginas()