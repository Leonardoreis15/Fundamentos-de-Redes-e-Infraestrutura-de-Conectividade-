# Exercício 34
print("--- Exercício 34 ---")
numero = int(input("Digite um número inteiro maior que 1: "))
if numero <= 1:
    print("O número deve ser maior que 1.")
else:
    e_primo = True
    for i in range(2, int(numero**0.5) + 1): # Otimização: verificar divisores até a raiz quadrada
        if numero % i == 0:
            e_primo = False
            break
    
    if e_primo:
        print(f"O número {numero} é primo.")
    else:
        print(f"O número {numero} não é primo.")