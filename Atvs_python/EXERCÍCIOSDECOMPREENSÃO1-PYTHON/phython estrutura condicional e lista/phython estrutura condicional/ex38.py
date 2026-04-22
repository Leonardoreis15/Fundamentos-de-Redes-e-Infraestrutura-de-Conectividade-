a = float(input("Digite o coeficiente 'a': "))
b = float(input("Digite o coeficiente 'b': "))
c = float(input("Digite o coeficiente 'c': "))

if a == 0:
    print("Não é equação de segundo grau.")
else:
    delta = (b**2) - (4 * a * c)

    if delta < 0:
        print("Não existe raiz real.")
    elif delta == 0:
        raiz_unica = -b / (2 * a)
        print(f"Raiz única: {raiz_unica:.2f}")
    else: # delta > 0
        raiz1 = (-b + math.sqrt(delta)) / (2 * a)
        raiz2 = (-b - math.sqrt(delta)) / (2 * a)
        print(f"Duas raízes reais:")
        print(f"Raiz 1: {raiz1:.2f}")
        print(f"Raiz 2: {raiz2:.2f}")