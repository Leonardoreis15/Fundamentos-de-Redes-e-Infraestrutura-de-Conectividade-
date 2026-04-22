#- Crie uma função que necessite de três argumentos, e que imprima o produto desses três argumentos.

def produto (num1,num2,num3):
    res = num1*num2*num3
    return res

numero1 = float (input("Digite o primeiro numero: "))
numero2 = float (input("Digite o segundo numero: "))
numero3 = float (input("Digite o terceiro numero: "))

valorfinal = produto(numero1,numero2,numero3)

print(f"o produto dos tres números é : {valorfinal}")

        