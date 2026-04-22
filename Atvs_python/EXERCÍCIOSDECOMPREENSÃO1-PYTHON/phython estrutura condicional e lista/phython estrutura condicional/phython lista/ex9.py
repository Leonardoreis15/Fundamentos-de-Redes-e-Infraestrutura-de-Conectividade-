print("--- Exercício 9 ---")
maior = float('-inf') # Inicializa com um valor muito pequeno
menor = float('inf')  # Inicializa com um valor muito grande

for i in range(10):
    numero = float(input(f"Digite o {i+1}º número: "))
    if numero > maior:
        maior = numero
    if numero < menor:
        menor = numero
print("O menor valor lido é:", menor)
print("O maior valor lido é:", maior)
