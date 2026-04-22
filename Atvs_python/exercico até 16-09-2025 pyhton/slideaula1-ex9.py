# 9 – Adicione na função calcularTempo() do sistema para estacionamento o valor dos 
# impostos pago pelo cliente. Considere o PIS: 0,33% , COFINS: 0,20% e ICMS: 17% no valor
# e imprima o recibo do cliente de acordo com a saída abaixo:




def calculartempo(custo): 
    pis = custo * 0.0033
    cofins = custo * 0.0020
    icms = custo * 0.17
    imposto = pis + cofins + icms
    valor_total = custo * imposto
    print("\n Recibo do Estacionamento ")
    print(f"Valor do Serviço R$ {custo}")
    print(f"PIS R$ {pis}")
    print(f"COFINS R$ {cofins}")
    print(f"ICMS R$ {icms}")
    print(f"IMPOSTOS R$ {imposto}")
    print(f"TOTAL R$ {valor_total}")
    
    

custo_estacionado = float(input("Valor do estacionamento: "))

calculartempo(custo_estacionado)








