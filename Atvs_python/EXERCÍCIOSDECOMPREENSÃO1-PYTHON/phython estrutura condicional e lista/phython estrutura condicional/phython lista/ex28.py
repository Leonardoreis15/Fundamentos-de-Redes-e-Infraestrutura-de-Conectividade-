# Exercício 28
print("--- Exercício 28 ---")
salario_2019 = 4000.00
salario_atual = salario_2019
percentual_aumento = 0.015 # 1.5%

print(f"Salário em 2019: R$ {salario_2019:.2f}")

for ano in range(2020, 2026): # Calcula até 2025 para ter o salário atual em 2025
    if ano == 2020:
        salario_atual = salario_2019 * (1 + percentual_aumento)
    else:
        percentual_aumento = percentual_aumento * 2
        salario_atual = salario_atual * (1 + percentual_aumento)
    print(f"Salário em {ano}: R$ {salario_atual:.2f}")

print(f"Salário atual do funcionário (considerando até 2025): R$ {salario_atual:.2f}")