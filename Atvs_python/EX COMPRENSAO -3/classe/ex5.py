class Círculo:
    def __init__(self, raio):
        self.raio = raio


    
    def imprimir_raio(self):
        print(f"{self.raio}")

    
    def calcular_area(self):
        PI = 3.14159
        area = PI * (self.raio ** 2)
        return area

    def calcular_circunferencia(self):
        PI = 3.14159
        circunferencia = 2 * PI * self.raio
        return circunferencia


meu_circulo = Círculo (5)

print(f"A área do círculo é: {meu_circulo.calcular_area()}")
print(f"A circunferência do círculo é: {meu_circulo.calcular_circunferencia():}")


