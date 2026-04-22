# Exercício 18
print("--- Exercício 18 ---")
numero = int(input("Digite um número inteiro entre 100 e 9999: "))
if 100 <= numero <= 9999:
    # Para simplicidade e aderência ao requisito de "termos mais simples"
    # Convertemos para string para iterar pelos algarismos
    num_str = str(numero)
    for algarismo in num_str:
        print(algarismo)
else:
    print("Número fora do intervalo especificado.")