while True:
    try:
        idade = int (input("Digite a sua idade: "))          
        if idade >= 0:
            break
        else:
            print ("Por favor, digite uma idade positiva.")
    except ValueError:
        print(" Por favor, insira uma idade válida.")