



import random

def sorteia_aluno(quantidade_alunos):
    lista_alunos = []
    print("Digite os nomes dos alunos:")
    for i in range(quantidade_alunos):
        nome = input(f"Digite o nome do aluno {i+1}: ")
        lista_alunos.append(nome)
    
    aluno_sorteado = random.choice(lista_alunos)
    
    return f"O primeiro aluno(a) a apresentar será: {aluno_sorteado}"

# Exemplo de uso:
print(sorteia_aluno(3))