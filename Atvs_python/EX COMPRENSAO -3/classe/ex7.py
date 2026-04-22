class Triangulo:
    def __init__(self, ladoA, ladoB, ladoC):
        self.ladoA = ladoA
        self.ladoB = ladoB
        self.ladoC = ladoC

    def calcularPerimetro(self):
        return self.ladoA + self.ladoB + self.ladoC

    def getMaiorLado(self):
        return max(self.ladoA, self.ladoB, self.ladoC)


lado1 = float(input("Digite o valor do primeiro lado (A): "))
lado2 = float(input("Digite o valor do segundo lado (B): "))
lado3 = float(input("Digite o valor do terceiro lado (C): "))


meu_triangulo = Triangulo(lado1, lado2, lado3)


print("\n Resultados ")
print(f"O perímetro do triângulo é: {meu_triangulo.calcularPerimetro()}")
print(f"O maior lado do triângulo é: {meu_triangulo.getMaiorLado()}")