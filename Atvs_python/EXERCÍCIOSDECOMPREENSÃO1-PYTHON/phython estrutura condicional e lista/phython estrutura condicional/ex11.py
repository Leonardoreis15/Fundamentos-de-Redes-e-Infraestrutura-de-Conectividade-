#11. Crie um programa que receba um número inteiro e verifique se este número é par ou ímpar. 

numero=int(input("Digite um numero inteiro: "))
if numero % 2 == 0 :
    print(f"o numero {numero}  que foi digitado é par")
else:
    print(f"o numero {numero} que foi digitado é ímpar")
