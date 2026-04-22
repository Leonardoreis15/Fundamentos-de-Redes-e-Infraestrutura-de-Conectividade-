ganho_por_hora = float(input("Quanto você ganha por hora? R$ "))
horas_trabalhadas_mes = float(input("Número de horas trabalhadas no mês: "))

salario_bruto = ganho_por_hora * horas_trabalhadas_mes
ir = 0.0
inss = salario_bruto * 0.08
sindicato = salario_bruto * 0.05

if salario_bruto > 2500.00:
    ir = salario_bruto * 0.11

salario_liquido = salario_bruto - ir - inss - sindicato

print(f"Salário Bruto: R$ {salario_bruto:.2f}")
print(f"INSS (8%): R$ {inss:.2f}")
print(f"Sindicato (5%): R$ {sindicato:.2f}")
print(f"Imposto de Renda (11%): R$ {ir:.2f}")
print(f"Salário Líquido: R$ {salario_liquido:.2f}")