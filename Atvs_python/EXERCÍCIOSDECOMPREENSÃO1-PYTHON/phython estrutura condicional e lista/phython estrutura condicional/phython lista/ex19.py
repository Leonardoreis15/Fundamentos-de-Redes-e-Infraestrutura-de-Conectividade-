# Exercício 19
print("--- Exercício 19 ---")
total_lidos = 0
pares_lidos = 0
while True:
    numero = int(input("Digite um número inteiro (0 para terminar): "))
    if numero == 0:
        break
    
    total_lidos = total_lidos + 1
    if numero % 2 == 0:
        pares_lidos = pares_lidos + 1

    if numero % 2 == 0:
        print(f"O número {numero} é par.")
    else:
        print(f"O número {numero} é ímpar.")

print(f"Total de números lidos: {total_lidos}")
print(f"Total de valores pares: {pares_lidos}")