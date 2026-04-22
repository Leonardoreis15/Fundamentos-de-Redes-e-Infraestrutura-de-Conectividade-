# desafio 1



def calcular_distancia_euclidiana(x1, y1, x2, y2):
    distancia = ((x2 - x1)**2 + (y2 - y1)**2)**0.5
    return distancia


ponto_a = (1, 3)
ponto_b = (5, 7)

# Chamando a função e exibindo o resultado
distancia_ab = calcular_distancia_euclidiana(ponto_a[0], ponto_a[1], ponto_b[0], ponto_b[1])
print(f"A distância entre os pontos A e B é: {distancia_ab:.2f}")