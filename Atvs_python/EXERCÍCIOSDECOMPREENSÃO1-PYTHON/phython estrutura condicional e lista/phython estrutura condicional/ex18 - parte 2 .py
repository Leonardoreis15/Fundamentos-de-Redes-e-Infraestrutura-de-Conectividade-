# Escreva um programa que leia um número inteiro maior do que zero e devolva, na tela, a soma 
# de todos os seus algarismos. Por exemplo, ao número 251 corresponderá o valor 8 (2 + 5 + 1). 
# Se o número lido não for maior do que zero, o programa termina com a mensagem “Número 
# inválido”.  
# Crie um algoritmo que calcule a média ponderada das notas de 3 provas. A primeira e a segunda 
# prova têm peso 1 e a terceira tem peso 2. Ao final, mostrar a média do aluno e indicar se o aluno 
# foi aprovado ou reprovado. A nota para aprovação deve ser igual ou superior a 60 pontos.  



nota1 = float(input("Digite a nota da 1ª prova: "))
nota2 = float(input("Digite a nota da 2ª prova: "))
nota3 = float(input("Digite a nota da 3ª prova: "))

peso1 = 1
peso2 = 1
peso3 = 2

somaponderada = (nota1 * peso1) + (nota2 * peso2) + (nota3 * peso3)

somapesos = peso1 + peso2 + peso3

media_final = somaponderada / somapesos

limiteparaaprovacao = 60.0


if media_final >= limiteparaaprovacao:
    status_aluno = "Aprovado" 
else: 
    status_aluno = "Reprovado"  

print(f"\nA média final do aluno é: {media_final} pontos")

print(f"O aluno está: {status_aluno}")