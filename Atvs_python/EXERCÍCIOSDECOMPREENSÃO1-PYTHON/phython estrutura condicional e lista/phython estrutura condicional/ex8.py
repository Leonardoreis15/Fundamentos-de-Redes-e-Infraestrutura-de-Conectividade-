#8. Leia um número fornecido pelo usuário. Se esse número for positivo, calcule a raiz quadrada do 
#número. Se o número for negativo, mostre uma mensagem dizendo que o número é inválido. 

numero = float(input(" Digite um numero:  "))
raizquadrada= numero**(1/2)
if numero >0 :
    print(f"A raiz quadrada do {numero} é {raizquadrada}")
else:
    print("Número é invalido")