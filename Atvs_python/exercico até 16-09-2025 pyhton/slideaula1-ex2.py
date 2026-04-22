# Crie uma função para calcular a exponenciação, 
# que necessite dois argumentos e apresente como resultado a potência. 
# Sendo base elevado ao expoente.
#


def produto (num1,num2):
    res = num1**num2
    return res

numero1 = float (input("Digite a base: "))
numero2 = float (input("Digite o numero do expoente: "))

valorfinal = produto(numero1,numero2)

print(f"O resultado da potência : {valorfinal} ") 