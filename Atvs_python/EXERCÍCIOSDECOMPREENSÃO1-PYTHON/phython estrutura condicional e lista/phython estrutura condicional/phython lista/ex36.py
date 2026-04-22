# Exercício 36
print("--- Exercício 36 ---")
valor_inicial = int(input("Digite o valor inicial do intervalo: "))
valor_final = int(input("Digite o valor final do intervalo: "))

if valor_inicial > valor_final:
    print("Intervalo de valores inválido.")
else:
    soma_impares = 0
    for i in range(valor_inicial, valor_final + 1):
        if i % 2 != 0:
            soma_impares = soma_impares + i
    print(f"Soma dos ímpares neste intervalo: {soma_impares}")