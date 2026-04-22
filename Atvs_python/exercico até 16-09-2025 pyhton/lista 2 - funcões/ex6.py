# 6 - Crie uma função de um programa de teste para o cálculo do volume de uma esfera. Sendo que 
# o raio é passado por parâmetro? V = 4/3 ∗ π ∗ R3  


def volume_esfera_alternativo(raio):
    PI = 3.141592653589793
    volume = (4/3) * PI * (raio ** 3)
    return volume


raio_esfera = 5
print(f"O volume da esfera com raio {raio_esfera} é: {volume_esfera_alternativo(raio_esfera)}")