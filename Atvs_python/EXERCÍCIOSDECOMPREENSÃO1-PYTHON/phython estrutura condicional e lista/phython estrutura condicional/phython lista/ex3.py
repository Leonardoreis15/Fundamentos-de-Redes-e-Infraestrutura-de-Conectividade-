pares_encontrados = 0
numero = 2
while pares_encontrados < 10:
    if numero % 2 == 0:
        print(numero)
        pares_encontrados = pares_encontrados + 1
    numero = numero + 1
