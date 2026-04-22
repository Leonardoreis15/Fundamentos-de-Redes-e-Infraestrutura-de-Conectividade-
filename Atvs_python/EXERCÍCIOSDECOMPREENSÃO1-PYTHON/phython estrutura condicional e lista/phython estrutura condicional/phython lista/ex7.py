

soma = 0
for i in range(10):
    numero = float(input(f"Digite o {i+1}º inteiro: "))
    soma = soma + numero
media = soma / 10
print("A média dos inteiros é:", media)
