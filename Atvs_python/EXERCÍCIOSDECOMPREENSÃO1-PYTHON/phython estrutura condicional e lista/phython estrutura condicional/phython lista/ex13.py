# Exercício 13
print("--- Exercício 13 ---")
N = int(input("Digite um número inteiro positivo par N: "))
if N >= 0 and N % 2 == 0:
    for i in range(0, N + 1, 2):
        print(i)
else:
    print("N deve ser um número não negativo e par.")