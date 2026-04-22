try:
    total_conta = float(input("Digite o valor total da conta: R$ "))
    n_pessoas = int(input("Digite o número de pessoas para dividir: "))

    valor_por_pessoa = total_conta / n_pessoas

    
    print(f"O valor por pessoa é: R$ {valor_por_pessoa:.2f}")

except ValueError:
    
    print("Número de pessoas inválido para divisão da conta.")
except ZeroDivisionError:
    
    print("Número de pessoas inválido para divisão da conta.")