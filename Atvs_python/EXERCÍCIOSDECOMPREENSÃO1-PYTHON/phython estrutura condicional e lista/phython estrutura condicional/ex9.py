#9. Leia um número real. Se o número for positivo imprima a raiz quadrada. Caso contrário imprima 
#o número ao quadrado. 

numero = float(input(" digite um numero: "))
raizquadrada = numero**(1/2)
if numero > 0 :
    print(f"Raiz quadrada do {numero} é {raizquadrada} ")
else:
    quadrado = numero**2
    print(f"o numero {numero} ao quadrado é {quadrado}")