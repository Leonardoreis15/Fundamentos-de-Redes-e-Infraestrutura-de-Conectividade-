salario_atual = float(input("Digite o salário atual do funcionário: R$ "))
tempo_servico = float(input("Digite o tempo de serviço na empresa (anos): "))

percentual_reajuste = 0.0
valor_bonus = 0.0


if salario_atual < 0 or tempo_servico < 0:
    print("Salário e tempo de serviço não podem ser negativos.")
else:
    
    if salario_atual <= 500.00:
        percentual_reajuste = 0.25 
    elif salario_atual <= 1000.00:
        percentual_reajuste = 0.20 
    elif salario_atual <= 1500.00:
        percentual_reajuste = 0.15 
    elif salario_atual <= 2000.00:
        percentual_reajuste = 0.10 
    else: 
        percentual_reajuste = 0.0 

    
    if tempo_servico < 1:
        valor_bonus = 0.0 
    elif tempo_servico <= 3:
        valor_bonus = 100.00
    elif tempo_servico <= 6:
        valor_bonus = 200.00
    elif tempo_servico <= 10:
        valor_bonus = 300.00
    else: 
        valor_bonus = 500.00
    
    
    salario_reajustado = salario_atual * (1 + percentual_reajuste)
    salario_final = salario_reajustado + valor_bonus

    if percentual_reajuste == 0.0 and valor_bonus == 0.0:
        print("O funcionário não tem direito a nenhum aumento ou bônus.")
    else:
        print(f"Salário atual: R$ {salario_atual}")
        print(f"Tempo de serviço: {tempo_servico} anos")
        print(f"Percentual de reajuste: {percentual_reajuste*100}%")
        print(f"Bônus por tempo de serviço: R$ {valor_bonus}")
        print(f"Salário final reajustado: R$ {salario_final}")