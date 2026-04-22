# 11. Crie uma função que efetue o cálculo do salário e como retorno teremos o valor a ser pago 
# conforme o número de horas trabalhadas. Considere a carga horária de 40h por semana como 
# salário base, caso ultrapasse o limite de 40h, o funcionário deve receber 50% a mais por hora 
# excedente




def calcula_salario(horas_trabalhadas, salario_base_semanal):
    horas_base = 40
    if horas_trabalhadas <= horas_base:
        return salario_base_semanal
    else:
        salario_por_hora = salario_base_semanal / horas_base
        horas_excedentes = horas_trabalhadas - horas_base
        salario_extra = horas_excedentes * (salario_por_hora * 1.5)
        return salario_base_semanal + salario_extra

# Exemplo de uso:
print(calcula_salario(45, 1000))