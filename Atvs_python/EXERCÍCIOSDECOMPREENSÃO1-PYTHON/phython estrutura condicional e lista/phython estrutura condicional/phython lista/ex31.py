# Exercício 31
print("--- Exercício 31 ---")
lista_geral = []
lista_par = []
lista_impar = []

for i in range(20):
    numero = int(input(f"Digite o {i+1}º número inteiro: "))
    lista_geral.append(numero)
    if numero % 2 == 0:
        lista_par.append(numero)
    else:
        lista_impar.append(numero)

print("Lista geral:", lista_geral)
print("Lista de pares:", lista_par)
print("Lista de ímpares:", lista_impar)