print("--- Exercício 10 ---")
N = int(input("Digite um número inteiro N: "))
if N > 0:
    impares_contados = 0
    num_atual = 1
    while impares_contados < N:
        print(num_atual)
        impares_contados = impares_contados + 1
        num_atual = num_atual + 2
else:
    print("N deve ser um número positivo.")