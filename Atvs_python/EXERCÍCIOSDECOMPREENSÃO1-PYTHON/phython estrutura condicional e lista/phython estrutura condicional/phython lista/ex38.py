# Exercício 38
print("--- Exercício 38 ---")
import math

while True:
    valor = float(input("Digite um valor (negativo ou zero para terminar): "))
    if valor <= 0:
        break
    
    quadrado = valor ** 2
    cubo = valor ** 3
    
    if valor >= 0: # Raiz quadrada de números negativos não é real
        raiz_quadrada = math.sqrt(valor)
        print(f"Valor: {valor:.2f}, Quadrado: {quadrado:.2f}, Cubo: {cubo:.2f}, Raiz Quadrada: {raiz_quadrada:.2f}")
    else:
        print(f"Valor: {valor:.2f}, Quadrado: {quadrado:.2f}, Cubo: {cubo:.2f}, Raiz Quadrada: Não Real")