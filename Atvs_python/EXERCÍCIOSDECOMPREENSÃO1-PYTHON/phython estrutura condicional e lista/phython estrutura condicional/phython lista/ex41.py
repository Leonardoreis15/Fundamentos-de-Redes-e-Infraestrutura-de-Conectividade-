# Exercício 41
print("--- Exercício 41 ---")
soma_dos_quadrados = 0
soma_dos_numeros = 0

for i in range(1, 101):
    soma_dos_quadrados = soma_dos_quadrados + (i ** 2)
    soma_dos_numeros = soma_dos_numeros + i

quadrado_da_soma = soma_dos_numeros ** 2
diferenca = quadrado_da_soma - soma_dos_quadrados

print(f"Soma dos quadrados dos primeiros 100 números naturais: {soma_dos_quadrados}")
print(f"Quadrado da soma dos primeiros 100 números naturais: {quadrado_da_soma}")
print(f"Diferença: {diferenca}")