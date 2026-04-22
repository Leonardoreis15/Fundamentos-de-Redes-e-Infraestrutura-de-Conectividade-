


valor_venda_mensal = float(input("Digite o valor da venda mensal: R$ "))
comissao = 0.0

if valor_venda_mensal < 0:
    print("O valor da venda não pode ser negativo.")
elif valor_venda_mensal >= 100000.00:
    comissao = 700.00 + (valor_venda_mensal * 0.16)
elif valor_venda_mensal >= 80000.00: 
    comissao = 650.00 + (valor_venda_mensal * 0.14)
elif valor_venda_mensal >= 60000.00: 
    comissao = 600.00 + (valor_venda_mensal * 0.14)
elif valor_venda_mensal >= 40000.00: 
    comissao = 550.00 + (valor_venda_mensal * 0.14)
elif valor_venda_mensal >= 20000.00: 
    comissao = 500.00 + (valor_venda_mensal * 0.14)
else: 
    comissao = 400.00 + (valor_venda_mensal * 0.14)
    
if valor_venda_mensal >= 0: 
    print(f"Para uma venda de R$ {valor_venda_mensal:}, a comissão do vendedor é: R$ {comissao:}")