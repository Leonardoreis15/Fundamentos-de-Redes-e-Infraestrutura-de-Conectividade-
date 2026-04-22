# Escreva um programa que leia um número inteiro maior do que zero e devolva, na tela, a soma 
# de todos os seus algarismos. Por exemplo, ao número 251 corresponderá o valor 8 (2 + 5 + 1). 
# Se o número lido não for maior do que zero, o programa termina com a mensagem “Número 
# inválido”.  
# Crie um algoritmo que calcule a média ponderada das notas de 3 provas. A primeira e a segunda 
# prova têm peso 1 e a terceira tem peso 2. Ao final, mostrar a média do aluno e indicar se o aluno 
# foi aprovado ou reprovado. A nota para aprovação deve ser igual ou superior a 60 pontos.  


num = int(input("Digite um número inteiro: "))
if num <= 0:
    print("Número inválido")
else:
    som_algarismo = 0 
    if num < 10:
        som_algarismo = num 

    elif num < 100: 
        unidade = num % 10     
        dezena = num // 10     
        som_algarismo = unidade + dezena 

    elif num < 1000: 
        unidade = num % 10   
        resto_divisao = num // 10 
        dezena = resto_divisao % 10  
        centena = num // 100    
        som_algarismo = unidade + dezena + centena 
    
    if som_algarismo != "N/A":
        print(f"A soma dos algarismos de {num} é: {som_algarismo}")

# Como o exercicio é REVISÃO 1 – ESTRUTURAS CONDICIONAIS 
# Acabei fazendo o exercicio em estrutrua condicional. Mas pode ser feito com estrutura do enquanto para criar um loop