# Exercício 21
print("--- Exercício 21 ---")
soma_notas = 0
quantidade_notas = 0
while True:
    nota = float(input("Digite uma nota (0.0 a 10.0, valor inválido para terminar): "))
    if 0.0 <= nota <= 10.0:
        soma_notas = soma_notas + nota
        quantidade_notas = quantidade_notas + 1
    else:
        print("Valor inválido. Encerrando entrada de notas.")
        break

if quantidade_notas > 0:
    media = soma_notas / quantidade_notas
    print(f"A média aritmética das notas válidas é: {media:.2f}")
else:
    print("Nenhuma nota válida foi inserida.")