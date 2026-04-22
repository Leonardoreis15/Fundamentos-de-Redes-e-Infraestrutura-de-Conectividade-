class Triangulo:
    def __init__(self, LadoA, LadoB, LadoC):
        self.LadoA = LadoA
        self.LadoB = LadoB
        self.LadoC = LadoC

    def calcularPerimetro(self):
        return self.LadoA + self.LadoB + self.LadoC
    
    def getMaiorLado(self):
        return max(self.LadoA, self.LadoB, self.LadoC)

    def calcularArea(self):
        s = self.calcularPerimetro() / 2
        area = (s * (s - self.LadoA) * (s - self.LadoB) * (s - self.LadoC)) ** 0.5
        return area

ladoA = float(input("Digite o valor do lado A: "))
ladoB = float(input("Digite o valor do lado B: "))
ladoC = float(input("Digite o valor do lado C: "))

meu_triangulo = Triangulo(ladoA, ladoB, ladoC)

print("Perímetro: " + str(meu_triangulo.calcularPerimetro()))
print("Maior lado: " + str(meu_triangulo.getMaiorLado()))
print("Área: " + str(meu_triangulo.calcularArea()))