# Crie um programa que calcule e mostre a área de um trapézio. Sabe-se que:
# A = (basemaior + basemenor)*(altura) /2

base_maior = float(input("Digite o valor da base maior do trapézio: "))
base_menor = float(input("Digite o valor da base menor do trapézio: "))
altura = float(input("Digite o valor da altura do trapézio: "))

area_trapezio = (base_maior + base_menor) * altura / 2

print(f"\nA área do trapézio é: {area_trapezio}")