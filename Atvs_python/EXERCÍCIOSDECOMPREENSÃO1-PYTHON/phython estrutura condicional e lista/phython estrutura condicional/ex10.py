# 10. Crie um programa que leia um número e, caso ele seja positivo, calcule e mostre:  
# O número digitado ao quadrado;  
# A raiz quadrada do número digitado; 

numero = float(input(" Digite um numero: "))
quadrado = numero**2
raizquadrada = numero**(1/2)
if numero > 0 :
    print(f"o numero digitado {numero} ao quadrado é {quadrado} ")
    print(f" a raiz quadrada do {numero} é {raizquadrada} ")