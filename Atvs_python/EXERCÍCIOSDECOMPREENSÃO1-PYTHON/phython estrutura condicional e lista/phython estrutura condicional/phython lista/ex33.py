# Exercício 33
print("--- Exercício 33 ---")
medias_alunos = []
alunos_aprovados = 0

for i in range(10): # Para 10 alunos
    print(f"\nAluno {i+1}:")
    soma_notas_aluno = 0
    for j in range(4): # 4 notas por aluno
        nota = float(input(f"Digite a {j+1}ª nota: "))
        soma_notas_aluno = soma_notas_aluno + nota
    
    media_aluno = soma_notas_aluno / 4
    medias_alunos.append(media_aluno)
    print(f"Média do Aluno {i+1}: {media_aluno:.2f}")

    if media_aluno >= 7.0:
        alunos_aprovados = alunos_aprovados + 1

print("\nNúmero de alunos com média maior ou igual a 7.0:", alunos_aprovados)