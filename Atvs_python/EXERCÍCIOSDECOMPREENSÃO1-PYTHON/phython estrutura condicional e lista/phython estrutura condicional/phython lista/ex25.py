# Exercício 25
print("--- Exercício 25 ---")
base = float(input("Digite o valor da base (x): "))
expoente = int(input("Digite o valor do expoente (y): "))

resultado = 1.0

if expoente < 0:
    print("Para este problema, o expoente deve ser não negativo.")
elif expoente == 0:
    resultado = 1.0
else:
    for _ in range(expoente): # Loop 'y' vezes
        resultado = resultado * base

print(f"{base} elevado a {expoente} é: {resultado}")