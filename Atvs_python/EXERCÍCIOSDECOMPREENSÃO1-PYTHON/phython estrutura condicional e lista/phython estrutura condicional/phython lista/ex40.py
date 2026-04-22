# Exercício 40
print("--- Exercício 40 ---")
while True:
    print("\n--- Menu da Calculadora ---")
    print("1 - Adição")
    print("2 - Subtração")
    print("3 - Multiplicação")
    print("4 - Divisão")
    print("5 - Sair")

    opcao = input("Escolha uma opção (1-5): ")

    if opcao == '5':
        print("Saindo da calculadora. Até mais!")
        break
    
    if opcao in ('1', '2', '3', '4'):
        num1 = float(input("Digite o primeiro número: "))
        num2 = float(input("Digite o segundo número: "))

        if opcao == '1':
            resultado = num1 + num2
            print(f"Resultado da adição: {resultado}")
        elif opcao == '2':
            resultado = num1 - num2
            print(f"Resultado da subtração: {resultado}")
        elif opcao == '3':
            resultado = num1 * num2
            print(f"Resultado da multiplicação: {resultado}")
        elif opcao == '4':
            if num2 != 0:
                resultado = num1 / num2
                print(f"Resultado da divisão: {resultado}")
            else:
                print("Erro: Divisão por zero não é permitida.")
    else:
        print("Opção inválida. Por favor, escolha um número de 1 a 5.")