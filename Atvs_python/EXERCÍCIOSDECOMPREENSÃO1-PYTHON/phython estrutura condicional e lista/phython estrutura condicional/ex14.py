# Crie um programa que leia 2 notas de um aluno, verifique se as notas são válidas e exiba na tela 
# a média destas notas. Uma nota valida deve ser, obrigatoriamente, um valor entre 0.0 e 10.0, 
# onde caso a nota não possua um valor válido, este fato deve será informado ao usuário e o 
# programa termina.

n1 = float (input(" escreva a primeira nota: "))

if n1 < 0.0 or n1 > 10.0 : 
        print("Nota inválida!")
else:
    num2 = float (input(" escreva a segunda nota: "))
    
    if num2 < 0.0 or num2 > 10.0 : 
            print("Nota inválida!")   
    else:
        media = (n1+num2)/2
        print(f" A média das notas é : {media}")
        




     

