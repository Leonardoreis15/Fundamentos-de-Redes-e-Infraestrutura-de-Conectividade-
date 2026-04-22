import os 

class Aluno:
    def __init__(self, nome, ra, email, curso, turma):
        self.nome = nome
        self.ra = ra
        self.email = email
        self.curso = curso
        self.turma = turma

    
    def formatar_para_arquivo(self):
        return f"{self.nome};{self.ra};{self.email};{self.curso};{self.turma}\n"



def cadastrar_aluno():
    print(" Cadatra Aluno ")
    nome = input("Nome: ")
    ra = input("RA (Matrícula): ")
    email = input("Email: ")
    curso = input("Curso: ")
    turma = input("Turma: ")

    novo_aluno = Aluno(nome, ra, email, curso, turma)

    
    with open("alunos.txt", "a", encoding="utf-8") as arquivo:
        arquivo.write(novo_aluno.formatar_para_arquivo())

    print(f"Aluno {nome} cadastrado!")

def listar_alunos():
    print(" Alunos Cadastrados ")
    try:
        with open("alunos.txt", "r", encoding="utf-8") as arquivo:
            for linha in arquivo:
                print(linha.strip()) 
    except FileNotFoundError:
        print("O arquivo 'alunos.txt' não encontrado.")

def remover_aluno():
    print("-- Dispensar Aluno --")
    ra_para_remover = input("Digite o RA (matrícula) do aluno a dispensar: ")

    arquivo_original = "alunos.txt"
    arquivo_temporario = "temp_alunos.txt"

    aluno_removido = False

    try:
        with open(arquivo_original, "r", encoding="utf-8") as f_original, \
             open(arquivo_temporario, "w", encoding="utf-8") as f_temp:

            for linha in f_original:
                
                ra_na_linha = linha.split(";")[0] 

                if ra_na_linha == ra_para_remover:
                    aluno_removido = True
                else:
                    f_temp.write(linha) 

        
        os.remove(arquivo_original)
        os.rename(arquivo_temporario, arquivo_original)

        if aluno_removido:
            print("Aluno dispensado (removido) com sucesso.")
        else:
            print("RA não encontrado no elenco.")

    except FileNotFoundError:
        print("O time ainda não tem jogadores (arquivo 'alunos.txt' não encontrado).")


while True:
    print("\n  Gerenciador da turma de Alunos ")
    print("1. Cadastrar ")
    print("2. Listar alunos cadastrados")
    print("3. Remover ")
    print("4. Sair do Jogo")
    opcao = input("Escolha sua jogada: ")

    if opcao == '1':
        cadastrar_aluno()
    elif opcao == '2':
        listar_alunos()
    elif opcao == '3':
        remover_aluno()
    elif opcao == '4':
        print("Fechando o sistema...")
        break
    else:
        print("Jogada inválida! Tente 1, 2, 3 ou 4.")