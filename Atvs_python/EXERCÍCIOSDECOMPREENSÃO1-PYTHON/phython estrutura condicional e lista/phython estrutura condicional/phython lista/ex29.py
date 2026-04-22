# Exercício 29
print("--- Exercício 29 ---")
numeros_digitados = []
soma = 0
for i in range(5):
    numero = float(input(f"Digite o {i+1}º número: "))
    numeros_digitados.append(numero)
    soma = soma + numero

print("Somatório dos números:", soma)
print("Números digitados:")
for num in numeros_digitados:
    print(num)