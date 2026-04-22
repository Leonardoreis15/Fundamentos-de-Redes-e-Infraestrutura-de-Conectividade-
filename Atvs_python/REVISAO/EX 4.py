class Carro:
    def __init__(self, marca, cor, placa):
        self.marca = marca
        self.cor = cor
        self.placa = placa
        self.velocidade_atual = 0
        self.marcha_atual = 'N'
        self.freio_de_mao_puxado = True
        self.chave_virada = False

    def ligar(self):
        self.chave_virada = True
        print(f"O carro {self.marca} ligou.")

    def acelerar_ate(self, velocidade):
        if self.chave_virada and not self.freio_de_mao_puxado:
            self.velocidade_atual = velocidade
            print(f"O carro {self.marca} acelerou para {self.velocidade_atual} km/h.")
        else:
            print("Não é possível acelerar. O carro está desligado ou com o freio de mão puxado.")

    def mudar_marcha(self, marcha):
        self.marcha_atual = marcha
        print(f"A marcha do carro {self.marca} foi mudada para {self.marcha_atual}.")

    def parar(self):
        self.velocidade_atual = 0
        self.freio_de_mao_puxado = True
        print(f"O carro {self.marca} parou.")

# Criando 10 instâncias de Carro
carro1 = Carro("Ford", "Preto", "ABC-1234")
carro2 = Carro("Chevrolet", "Branco", "DEF-5678")
carro3 = Carro("Fiat", "Vermelho", "GHI-9012")
carro4 = Carro("Volkswagen", "Cinza", "JKL-3456")
carro5 = Carro("Hyundai", "Azul", "MNO-7890")
carro6 = Carro("Renault", "Laranja", "PQR-1234")
carro7 = Carro("Toyota", "Prata", "STU-5678")
carro8 = Carro("Honda", "Preto", "VWX-9012")
carro9 = Carro("Jeep", "Verde", "YZA-3456")
carro10 = Carro("Nissan", "Azul", "BCD-7890")

# Exemplo de uso de um dos carros
print("-" * 20)
carro1.ligar()
carro1.mudar_marcha('1')
carro1.acelerar_ate(50)
carro1.parar()