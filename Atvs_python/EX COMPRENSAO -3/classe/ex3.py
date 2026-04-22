class Aluno:
        def __init__(self, nome, RA, nota1, nota2, nota3, nota4):
            self.nome = nome
            self.RA = RA
            self.nota1 = nota1
            self.nota2 = nota2
            self.nota3 = nota3
            self.nota4 = nota4

        
        def mostrar_nome(self):
            print(f"Nome: {self.nome}")

        
        def mostrar_situacao(self):
            media = (self.nota1 + self.nota2 + self.nota3 + self.nota4) / 4
            print(f"Média: {media:.2f}")

            if media >= 7:
                print("Situação: APROVADO")
            elif 5 <= media <= 6.9:
                print("Situação: EXAME")
            else:
                print("Situação: REPROVADO")


aluno1 = Aluno("João Silva", 100, 7, 8, 9, 7)
aluno2 = Aluno("Aline", 200, 6, 6, 6, 6)
aluno3 = Aluno("Marcus", 300, 5, 4, 4, 3)

print(" Aluno 1 ")
aluno1.mostrar_situacao()

print("\n Aluno 2 ")
aluno2.mostrar_situacao()

print("\n Aluno 3 ")
aluno3.mostrar_situacao()