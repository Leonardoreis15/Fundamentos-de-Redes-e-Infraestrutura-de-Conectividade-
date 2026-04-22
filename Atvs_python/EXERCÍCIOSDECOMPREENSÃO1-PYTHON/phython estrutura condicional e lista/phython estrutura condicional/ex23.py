# Crie uma mini calculadora mostre ao usuário um menu com 4 opções de operações matemáticas 
# (as básicas, por exemplo). O usuário escolhe uma das opções e o seu programa então pede dois 
# valores numéricos e realiza a operação, mostrando o resultado e finalizando o programa


print("Mini Calculadora Simples")
print("1 - Soma (+)")
print("2 - Subtração (-)")
print("3 - Multiplicação (*)")
print("4 - Divisão (/)")

opcao = int(input("Escolha a operação (1/2/3/4): "))


if opcao == 1: 
    print("\n Operação: SOMA ")
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 + num2
    print(f" \n O resultado da operação é: {resultado}")
elif opcao == 2: 
    print("\n Operação: SUBTRAÇÃO ")
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 - num2
    print(f" \n O resultado da operação é: {resultado}")
elif opcao == 3: 
    print("\n  Operação: MULTIPLICAÇÃO ")
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 * num2
    print(f" \n O resultado da operação é: {resultado}")
elif opcao == 4: 
    print("\n Operação: DIVISÃO ")
    num1 = float(input("Digite o dividendo: "))
    num2 = float(input("Digite o divisor: "))
    if num2 == 0:
        print("Erro: Não é possível dividir por zero!")
    else:
        resultado = num1 / num2
        print(f" \n O resultado da operação é: {resultado}")
else: 
    print("Opção inválida! Por favor, escolha um número entre 1 e 4.")




