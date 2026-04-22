# Exercício 15
print("--- Exercício 15 ---")
N = int(input("Digite um número inteiro positivo ímpar N: "))
if N >= 1 and N % 2 != 0:
    for i in range(1, N + 1, 2):
        print(i)
else:
    print("N deve ser um número positivo e ímpar.")