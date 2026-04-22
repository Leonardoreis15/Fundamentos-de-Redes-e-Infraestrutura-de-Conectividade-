# Exercício 26
print("--- Exercício 26 ---")
S = 0.0
denominador = 1
for numerador in range(1, 100, 2): # Numeradores: 1, 3, ..., 99
    S = S + (numerador / denominador)
    denominador = denominador + 1
print(f"O valor de S é: {S:.2f}") # Arredondando para 2 casas decimais

