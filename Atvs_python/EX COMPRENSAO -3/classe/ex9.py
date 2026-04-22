class Carro:
    def __init__(self, marca, modelo, cor, ano, valor, consumo, nivel=0):
        self.marca = marca
        self.modelo = modelo
        self.cor = cor
        self.ano = ano
        self.valor = valor
        self.nivel = nivel
        self.consumo = consumo

    def abastecer(self, litros):
        self.nivel += litros
        print(f"Tanque abastecido com {litros} litros.")

    def andar(self, distancia_km):
        litros_gastos = distancia_km / self.consumo
        self.nivel -= litros_gastos
        print(f"O carro andou {distancia_km} km. Foram gastos {litros_gastos:.2f} litros de combustível.")
    
    def verificar_nivel(self):
        print(f"O nível atual do tanque é de {self.nivel:.2f} litros.")
    
    def calcular_imposto(self):
        ipva = self.valor * 0.035
        print(f"O IPVA do carro é de R${ipva:.2f}.")


meu_carro = Carro("Ford", "Fiesta", "Prata", 2018, 45000.00, 12.5)

meu_carro.verificar_nivel()
meu_carro.abastecer(20)
meu_carro.verificar_nivel()
meu_carro.andar(100)
meu_carro.verificar_nivel()
meu_carro.calcular_imposto()