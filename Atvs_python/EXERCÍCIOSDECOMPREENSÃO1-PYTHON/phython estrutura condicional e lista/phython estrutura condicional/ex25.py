# Escreva o menu de opções abaixo. Leia a opção do usuário e execute a operação escolhida. 
# Escreva uma mensagem de erro se a opção for inválida.  
# Escolha a opção:  
# 1- Soma de 2 números.  
# 2- Diferença entre 2 números (maior pelo menor).  
# 3- Produto entre 2 números.  
# 4- Divisão entre 2 números (o denominador não pode ser zero).

print("Escolha a opção:")
print("1- Soma de 2 números.")
print("2- Diferença entre 2 números (maior pelo menor).")
print("3- Produto entre 2 números.")
print("4- Divisão entre 2 números (o denominador não pode ser zero).")

opcao = input("Digite o número da opção desejada: ")

if opcao == '1':
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 + num2
    print(f"A soma é: {resultado}")
elif opcao == '2':
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    if num1 > num2:
        resultado = num1 - num2
    else:
        resultado = num2 - num1
    print(f"A diferença (maior pelo menor) é: {resultado}")
elif opcao == '3':
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
    resultado = num1 * num2
    print(f"O produto é: {resultado}")
elif opcao == '4':
    num1 = float(input("Digite o numerador: "))
    num2 = float(input("Digite o denominador: "))
    if num2 == 0:
        print("Erro: O denominador não pode ser zero para a divisão.")
    else:
        resultado = num1 / num2
        print(f"A divisão é: {resultado}")
else:
    print("Opção inválida. Por favor, escolha uma opção de 1 a 4.")