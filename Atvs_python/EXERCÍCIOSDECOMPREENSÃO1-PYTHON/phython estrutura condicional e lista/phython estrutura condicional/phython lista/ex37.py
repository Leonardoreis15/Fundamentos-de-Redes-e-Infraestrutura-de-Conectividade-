# Exercício 37
print("--- Exercício 37 ---")
import math # Para arredondamento se necessário, embora o problema não peça

while True:
    r1 = float(input("Digite o valor do Resistor R1 (0 para sair): "))
    if r1 == 0:
        break
    
    r2 = float(input("Digite o valor do Resistor R2 (0 para sair): "))
    if r2 == 0:
        break
    
    if r1 + r2 == 0: # Evitar divisão por zero se ambos forem zero (embora R1=0 já sairia)
        print("Soma de resistores zero, cálculo impossível.")
    else:
        resistencia_equivalente = (r1 * r2) / (r1 + r2)
        print(f"A resistência equivalente em paralelo é: {resistencia_equivalente:.2f}")