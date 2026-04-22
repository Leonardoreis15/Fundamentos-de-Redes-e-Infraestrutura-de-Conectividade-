# Crie uma função que efetue o cálculo do salário e como 
# retorno teremos o valor a ser pago conforme o número de horas trabalhadas. 
# Considere a carga horária de 40h por semana como salário base, 
# caso ultrapasse o limite de 40h, o funcionário deve receber 50% a mais por hora excedente.




def calcular_salario(horas_trabalhadas, valor_hora):
  
    if horas_trabalhadas <= 40:
        salario_total = horas_trabalhadas * valor_hora
        return salario_total
    else:
        horas_extras = horas_trabalhadas - 40 # preciso que retire as 40 anterior e comece do a somar 1 horas por isso subtrair
        pagamento_normal = 40 * valor_hora # a partir da primeira hora extra
        valor_hora_extra = valor_hora * 1.5 # valor adicional da porcentagem 50% há mais 
        pagamento_extra = horas_extras * valor_hora_extra  
        salario_total = pagamento_normal + pagamento_extra
        
        return salario_total
    




H_trabalhando = float(input("Digite o quantas horas foram trabalhadas: "))
V_hora = float(input("Digite o valor pago pela hora trabalhada: "))

resultado = calcular_salario(H_trabalhando , V_hora)


print (f" O valor final do seu salario é: {resultado}")





