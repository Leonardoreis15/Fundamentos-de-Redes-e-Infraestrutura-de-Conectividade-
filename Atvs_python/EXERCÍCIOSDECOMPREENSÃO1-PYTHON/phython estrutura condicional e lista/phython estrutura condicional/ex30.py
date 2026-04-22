#Escreva um programa que, dada a idade de um nadador, classifique-o em uma das seguintes 
#categorias:  
# categoria | idade  
#Infantil A  | 5 a 7  
#Infantil B | 8 a 10  
#Juvenil A |  11 a 13  
#Juvenil B |  14 a 17  
#Sênior  | maiores de 18 anos


idade_nadador = int(input("Digite a idade do nadador: "))

# Classifica o nadador com base na idade
if idade_nadador < 5:
    print("Idade muito baixa para classificação de nadador.")
elif idade_nadador >= 5 and idade_nadador <= 7:
    print("Categoria: Infantil A")
elif idade_nadador >= 8 and idade_nadador <= 10:
    print("Categoria: Infantil B")
elif idade_nadador >= 11 and idade_nadador <= 13:
    print("Categoria: Juvenil A")
elif idade_nadador >= 14 and idade_nadador <= 17:
    print("Categoria: Juvenil B")
else: # idade_nadador >= 18
    print("Categoria: Sênior")
