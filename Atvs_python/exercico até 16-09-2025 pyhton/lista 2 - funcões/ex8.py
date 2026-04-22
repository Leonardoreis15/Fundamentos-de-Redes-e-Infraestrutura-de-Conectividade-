#8 Crie uma função que receba a altura e o raio de um cilindro circular e retorne o volume do 
# cilindro. O volume de um cilindro circular e calculado por meio da seguinte fórmula:   
# V = π * raio2 * altura, onde π = 3.141592.  


def volume_cilindro(altura, raio):
    pi = 3.141592
    volume = pi * (raio ** 2) * altura
    return volume

# Exemplo de uso:
print(volume_cilindro(10, 5))