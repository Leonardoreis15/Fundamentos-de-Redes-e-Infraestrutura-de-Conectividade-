# Em uma empresa paga-se R$ 40,50 a hora e recolhe-se para o imposto de renda 11% dos salários 
# acima de R$ 2500,00. Dado o número de horas trabalhadas por um funcionário, informar o valor 
# do seu salário líquido.  

val_hora = 40.50
imposto = 0.11 
valormaximo = 2500.00 

hrstrabalhada = float(input("Digite o numero de horas trabalhadas: "))
salario_bruto = hrstrabalhada * val_hora

if salario_bruto < valormaximo :
    valor_imposto = 0.0
    print(f"Salário Líquido Final: R$ {salario_bruto} ")
    

elif salario_bruto > valormaximo :
    valor_imposto = salario_bruto * imposto
    sala_liquido = salario_bruto - valor_imposto
    print(f"Salário Líquido Final: R$ {sala_liquido }")
    
