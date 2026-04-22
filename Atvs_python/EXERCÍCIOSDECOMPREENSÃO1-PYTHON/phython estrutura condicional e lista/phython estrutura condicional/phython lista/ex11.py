# Exercício 11
print("--- Exercício 11 ---")
soma_pares = 0
pares_contados = 0
numero = 0
while pares_contados < 50:
    if numero % 2 == 0:
        soma_pares = soma_pares + numero
        pares_contados = pares_contados + 1
    numero = numero + 1
print("A soma dos 50 primeiros números pares é:", soma_pares)