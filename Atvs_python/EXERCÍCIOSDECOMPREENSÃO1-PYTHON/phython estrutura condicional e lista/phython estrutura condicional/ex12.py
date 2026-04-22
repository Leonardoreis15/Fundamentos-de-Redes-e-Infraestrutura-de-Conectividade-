# Crie um programa que receba dois números e mostre o maior, assim como a diferença existente 
# entre ambos. Se por acaso, os dois números forem iguais, imprima a mensagem: Números iguais.  


num1 = int (input("1 - Digite um numero: "))
num2= int (input("2 - Digite um numero: "))

if num1 == num2 :
    print("Número  iguais.")
elif num1 > num2:
    diferenca = num1 - num2
    print(f"o numero digitado {num1} e maior que o {num2}")
    print(f"a diferença entre o {num1} para o {num2} é = {diferenca}")
else:
    num2 > num1
    diferenca = num2 - num1
    print(f"o numero digitado {num2} e maior que o {num1}")
    print(f"a diferença entre o {num2} para o {num1} é = {diferenca}")