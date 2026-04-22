# 16 Crie uma função que receba como argumento a potência elétrica de determinado aparelho e o 
# tempo ligado e retorne o consumo em KWh em seguida chame outra função para calcular a 
# conta de energia, levando em consideração o consumo e o valor do KWh como argumentos. 

def calcular_consumo_kwh(potencia_w, tempo_h):
    consumo_kwh = (potencia_w * tempo_h) / 1000
    return consumo_kwh

def calcular_conta_energia(consumo_kwh, valor_kwh):
    valor_total = consumo_kwh * valor_kwh
    return valor_total

# Exemplo de uso:
consumo = calcular_consumo_kwh(1500, 2)
print(f"Consumo: {consumo} KWh")

valor_da_conta = calcular_conta_energia(consumo, 0.85)
print(f"Valor da conta: R$ {valor_da_conta:.2f}")