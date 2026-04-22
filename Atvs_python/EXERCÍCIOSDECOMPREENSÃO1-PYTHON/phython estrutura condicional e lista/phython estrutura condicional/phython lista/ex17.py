# Exercício 17
print("--- Exercício 17 ---")
quantidade_numeros = int(input("Quantos números você deseja digitar? "))
if quantidade_numeros <= 0:
    print("A quantidade de números deve ser positiva.")
else:
    maior_numero = float('-inf')
    for i in range(quantidade_numeros):
        numero = float(input(f"Digite o {i+1}º número: "))
        if numero > maior_numero:
            maior_numero = numero
    print("O maior número digitado é:", maior_numero)