print("--- Exercício 8 ---")
soma = 0
contador_positivos = 0
while contador_positivos < 10:
    numero = float(input(f"Digite um número positivo ({contador_positivos+1}/10): "))
    if numero > 0:
        soma = soma + numero
        contador_positivos = contador_positivos + 1
    else:
        print("Número não positivo ignorado.")
if contador_positivos > 0:
    media = soma / contador_positivos
    print("A média dos números positivos é:", media)
else:
    print("Nenhum número positivo foi digitado.")