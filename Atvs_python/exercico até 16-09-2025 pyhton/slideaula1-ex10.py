# 10 - funcao para simulação de financiamento de carro 

def simular_financiamento(valor_veiculo, valor_entrada, taxa_juros_mensal, num_parcelas):
    principal = valor_veiculo - valor_entrada
    taxa_decimal = taxa_juros_mensal / 100

    if num_parcelas == 0:
        return {"valor_parcela": 0, "valor_total_pago": valor_entrada, "juros_pagos": 0}

    if taxa_decimal == 0:
        valor_parcela = principal / num_parcelas
    else:
        valor_parcela = principal * (taxa_decimal * (1 + taxa_decimal)**num_parcelas) / ((1 + taxa_decimal)**num_parcelas - 1)

    total_pago_financiamento = valor_parcela * num_parcelas
    valor_total_pago = total_pago_financiamento + valor_entrada
    juros_pagos = valor_total_pago - valor_veiculo
    
    resultados = {
        "valor_parcela": valor_parcela,
        "valor_total_pago": valor_total_pago,
        "juros_pagos": juros_pagos
    }
    
    return resultados


print(" Simulador de Financiamento de Veículo ")
veiculo = float(input("Digite o valor total do veículo: R$ "))
entrada = float(input("Digite o valor da entrada: R$ "))
taxa = float(input("Digite a taxa de juros mensal : "))
parcelas = int(input("Digite a quantidade de parcelas: "))

simulacao = simular_financiamento(veiculo, entrada, taxa, parcelas)

print("\n Resultado da Simulação ")
print(f"Valor da Parcela: R$ {simulacao['valor_parcela']}")
print(f"Total de Juros Pagos: R$ {simulacao['juros_pagos']}")
print(f"Valor Total Pago (Entrada + Financiamento): R$ {simulacao['valor_total_pago']}")