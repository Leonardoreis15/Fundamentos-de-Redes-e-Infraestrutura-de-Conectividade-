# Exercício 16
print("--- Exercício 16 ---")
n = int(input("Digite um número inteiro positivo n: "))
soma = 0
if n >= 0:
    for i in range(1, n + 1):
        soma = soma + i
    print(f"A soma dos {n} primeiros números naturais é: {soma}")
else:
    print("n deve ser um número não negativo.")