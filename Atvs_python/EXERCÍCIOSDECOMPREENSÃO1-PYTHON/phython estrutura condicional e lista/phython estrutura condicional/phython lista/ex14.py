# Exercício 14
print("--- Exercício 14 ---")
N = int(input("Digite um número inteiro positivo par N: "))
if N >= 0 and N % 2 == 0:
    for i in range(N, -1, -2):
        print(i)
else:
    print("N deve ser um número não negativo e par.")