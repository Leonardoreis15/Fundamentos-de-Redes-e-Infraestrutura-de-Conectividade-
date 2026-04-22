while True:
    try:
        nota1 = int (input("Digite a sua nota: "))          
        nota2 = int (input("Digite a sua nota: "))          
        nota3 = int (input("Digite a sua nota: "))
        
        media = (nota1 + nota2 + nota3) / 3
        
        print(f"media do aluno é {media}")          
        
        break
        
    except ValueError:
        print("Digite apenas números para as notas. ")