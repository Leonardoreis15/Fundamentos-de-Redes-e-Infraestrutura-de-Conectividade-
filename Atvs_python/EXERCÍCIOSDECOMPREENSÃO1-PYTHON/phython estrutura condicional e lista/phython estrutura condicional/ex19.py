# A nota final de um estudante e calculada a partir de três notas atribuídas entre o intervalo de 0 
# até 10, respectivamente, a um trabalho de laboratório, a uma avaliação semestral e a um exame 
# final. A média das três notas mencionadas anteriormente obedece aos pesos: Trabalho de 
# Laboratório: 2; Avaliação Semestral: 3; Exame Final: 5. De acordo com o resultado, mostre na 
# tela se o aluno está reprovado (média entre 0 e 2,9), de recuperação (entre 3 e 5,9) ou se foi 
# aprovado. Faça todas as verificações necessárias. 


pesol = 2
pesosemestral = 3
examefinal = 5


nota1 = float(input("Digite a nota do trabalho de laboratório (0-10): "))
if nota1 < 0.0 or nota1 > 10.0:
    print("Nota inválida!")
else: 
    nota2 = float(input("Digite a nota da Avaliação semestral (0-10): "))
    if nota2 < 0.0 or nota2 > 10.0:
        print("Nota inválida!")
    else: 
        nota3 = float(input("Digite a nota do Exame final (0-10): "))
        if nota3 < 0.0 or nota3 > 10.0: 
            print("Nota inválida!")
        else: 
            somaponderada = (nota1 * pesol) + (nota2 * pesosemestral) + (nota3 * examefinal)
            total_pesos = pesol + pesosemestral + examefinal
            media_final = somaponderada / total_pesos

            
            status_aluno = "" 
            if media_final >= 6.0: 
                status_aluno = "Aprovado"
            elif media_final >= 3.0: 
                status_aluno = "Recuperação"
            else: 
                status_aluno = "Reprovado"
                
            print(f"Status do Aluno: {status_aluno}")