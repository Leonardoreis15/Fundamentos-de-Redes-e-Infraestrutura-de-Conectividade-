# Exercício 20
print("--- Exercício 20 ---")
num1 = int(input("Digite o primeiro número: "))
num2 = int(input("Digite o segundo número: "))

if num1 > num2:
    num1, num2 = num2, num1 # Troca os valores se num1 for maior que num2

soma_pares = 0
produto_impares = 1

for i in range(num1, num2 + 1):
    if i % 2 == 0:
        soma_pares = soma_pares + i
    else:
        produto_impares = produto_impares * i

print(f"Soma dos números pares no intervalo: {soma_pares}")
print(f"Multiplicação dos números ímpares no intervalo: {produto_impares}")