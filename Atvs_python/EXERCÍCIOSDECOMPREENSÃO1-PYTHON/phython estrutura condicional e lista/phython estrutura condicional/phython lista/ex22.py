# Exercício 22
print("--- Exercício 22 ---")
numero = int(input("Digite um número inteiro: "))
soma_divisores = 0
if numero > 0:
    for i in range(1, numero): # Itera de 1 até o número-1
        if numero % i == 0:
            soma_divisores = soma_divisores + i
    print(f"A soma dos divisores de {numero} (exceto ele próprio) é: {soma_divisores}")
else:
    print("Por favor, digite um número inteiro positivo.")