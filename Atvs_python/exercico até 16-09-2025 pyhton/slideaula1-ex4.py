# 4 – Escreva um programa, com uma função que necessite de um argumento. 
# A função retornar o valor de caractere ‘P’, se seu argumento for positivo, e ‘N’, se seu argumento for negativo.



def contnum(num_inteiro): 
    if num_inteiro > 0 :
        return 'P'
    else :
        num_inteiro < 0 
        return 'N'
    

num_digitado = int(input("Digite um número inteiro: "))

resultado = contnum(num_digitado)

print(f"O número digitado é {num_digitado} classificado como {resultado}.") 