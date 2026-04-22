# Exercício 27
print("--- Exercício 27 ---")
maior = float('-inf')
menor = float('inf')
primeiro_numero_valido = False

while True:
    numero = float(input("Digite um número inteiro (negativo para terminar): "))
    if numero < 0:
        break
    
    if not primeiro_numero_valido:
        maior = numero
        menor = numero
        primeiro_numero_valido = True
    else:
        if numero > maior:
            maior = numero
        if numero < menor:
            menor = numero

if primeiro_numero_valido:
    print(f"O maior número lido é: {maior}")
    print(f"O menor número lido é: {menor}")
else:
    print("Nenhum número positivo foi digitado.")