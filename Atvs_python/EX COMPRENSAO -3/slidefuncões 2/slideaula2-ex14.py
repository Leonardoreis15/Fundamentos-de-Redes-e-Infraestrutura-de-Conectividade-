# 14 – Crie uma função que receba como argumento a potência elétrica
# de determinado aparelho e o tempo ligado e retorne o consumo em KWh
# em seguida chame outra função para calcular a conta de energia, 
# levando em consideração o  consumo e o valor do KWh como argumentos.
# falto defini o kwh por isso decidir colocar um kwh padrão professor 


def calcular_consumo_kwh(potencia_watts, tempo_horas):
    consumo = (potencia_watts * tempo_horas) / 1000
    return consumo

def calcular_conta_energia(consumo_em_kwh, valor_do_kwh):
    valor_da_conta = consumo_em_kwh * valor_do_kwh
    return valor_da_conta

PRECO_KWH_PADRAO = 0.75 

potencia_aparelho = float(input("Digite a potência do aparelho : "))
tempo_ligado = float(input("Digite o tempo que o aparelho ficou ligado: "))

consumo_total = calcular_consumo_kwh(potencia_aparelho, tempo_ligado)
valor_final_da_conta = calcular_conta_energia(consumo_total, PRECO_KWH_PADRAO)

print(f"Consumo: {consumo_total} kWh.")
print(f"Valor da conta: R$ {valor_final_da_conta}")