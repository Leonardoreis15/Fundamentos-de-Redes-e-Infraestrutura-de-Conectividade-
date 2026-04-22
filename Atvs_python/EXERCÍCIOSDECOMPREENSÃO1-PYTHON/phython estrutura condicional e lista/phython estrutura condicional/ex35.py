custo_fabrica = float(input("Digite o custo de fábrica do carro: R$ "))

percentual_distribuidor = 0.0
percentual_impostos = 0.0

if custo_fabrica <= 12000.00:
    percentual_distribuidor = 0.05
    percentual_impostos = 0.0 
elif custo_fabrica <= 25000.00:
    percentual_distribuidor = 0.10
    percentual_impostos = 0.15
else: 
    percentual_distribuidor = 0.15
    percentual_impostos = 0.20

comissao_distribuidor = custo_fabrica * percentual_distribuidor
valor_impostos = custo_fabrica * percentual_impostos
custo_consumidor = custo_fabrica + comissao_distribuidor + valor_impostos

print(f"Custo ao consumidor: R$ {custo_consumidor}")